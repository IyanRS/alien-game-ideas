"""Can an atom's coherence be predicted from its text alone? A rehearsal for atoms from outside games.

Atoms taken from Wikipedia, films or books would have no games, so the coherence model has no co-occurrence
for them. The plan is a bridge: embed every atom's text, and give a new atom the coherence of the game atoms
it resembles. This tests that plan on atoms where the answer is known.

  1. Split the story atoms (premise, conflict, theme, protagonist, place, mood, ambience) into 5 folds.
  2. For each fold, fit the coherence model on pre-2023 games *as if those atoms did not exist*, then predict
     their pair scores with every visible atom from embeddings only.
  3. Compare with the scores the model learns when it does see them:
     - pair level: rank correlation with the full model's pair scores, on cells the full model trusts
       (expected co-occurrence >= 5), split into story-to-form (genre, mechanic) and story-to-story pairs
     - set level: 2023+ games' real 5-facet sets against the same set with its hidden atom swapped for another
       hidden atom of the same facet. AUC 0.5 = the bridge can't tell them apart.

Predictors:
  facet mean   every hidden atom gets the average row of the visible atoms in its facet (no text used)
  knn          similarity-weighted average of the rows of the k most similar visible atoms in the facet
  ridge        linear map from embedding to row, fit on the visible atoms of the facet
  llm          (with --llm) a language model picks the visible atoms of the facet that a game built on the hidden
               atom would play like; their rows are averaged. Same idea as knn, but neighbours by play, not wording
  llm+knn      the average of the two
  llm-form     (with --llm) the model picks the genres and mechanics a game built on the hidden atom would use;
               the hidden atom gets the rows of the 5 visible siblings that go best with those picks
  llm+llm-form the average of llm and llm-form
  full         the model that saw the atoms (upper bound)

Embeddings come from a local OpenAI-compatible server (LM Studio by default); chat answers from the same server,
or from the Claude API for a model named claude-*. Both are cached.

    python bridge.py
    python bridge.py --text name        # embed atom names only, without their definitions
    python bridge.py --drop-near 5      # also hide each atom's 5 closest siblings (closer to an outside atom)
    python bridge.py --llm qwen3.5-9b   # add the language-model bridge (one call per hidden atom, cached)
    python bridge.py --llm claude-haiku-5-5  # the same through the Claude API (`ant auth login` first)
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import re
import threading
from pathlib import Path

import numpy as np
import pandas as pd
import requests

from alien import LLM_DIR, Coherence, get_corpus
from paths import EVAL
from validate import auc, faceted_set_of

STORY = ["premise", "conflict", "theme", "protagonist", "place", "mood", "ambience"]
FORM = ["genre", "mechanic"]
SET_FACETS = ["genre", "mechanic", "premise", "mood", "ambience"]
EMB_CACHE = LLM_DIR / "atom_embeddings.json"
PICK_CACHE = LLM_DIR / "bridge_picks.json"


# --------------------------------------------------------------------------- embeddings

def atom_descriptions(corpus, mode="definition"):
    """'<name>[: <definition>]' per atom (Steam tags have no definition)."""
    vocab = json.loads((LLM_DIR / "vocab.json").read_text(encoding="utf-8"))
    defs = {(f, a["name"]): a.get("definition", "") for f, atoms in vocab.items() for a in atoms}
    out = []
    for name, facet in zip(corpus.vocab, corpus.facet_of):
        base = name.rsplit(" (", 1)[0] if name.endswith(f"({facet})") else name
        d = defs.get((facet, base), "") if mode == "definition" else ""
        out.append(base + (f": {d}" if d else ""))
    return out


def atom_texts(corpus, mode):
    """'clustering: <facet> in video games: <name>[. <definition>]' per atom."""
    return [f"clustering: {f} in video games: " + d.replace(": ", ". ", 1)
            for f, d in zip(corpus.facet_of, atom_descriptions(corpus, mode))]


def embed(texts, url, model, batch=64):
    cache = json.loads(EMB_CACHE.read_text()) if EMB_CACHE.exists() else {}
    key = lambda t: hashlib.sha1(f"{model}|{t}".encode()).hexdigest()
    todo = [t for t in dict.fromkeys(texts) if key(t) not in cache]
    for i in range(0, len(todo), batch):
        part = todo[i:i + batch]
        r = requests.post(url, json={"model": model, "input": part}, timeout=300)
        r.raise_for_status()
        for t, d in zip(part, sorted(r.json()["data"], key=lambda d: d["index"])):
            cache[key(t)] = d["embedding"]
    if todo:
        EMB_CACHE.write_text(json.dumps(cache))
    E = np.array([cache[key(t)] for t in texts], dtype=np.float32)
    return E / np.linalg.norm(E, axis=1, keepdims=True)


# --------------------------------------------------------------------------- language-model neighbours

PICK_PROMPT = """You help a game designer. A new {facet} for a video game:

  {target}

Existing {facet}s, numbered:
{options}

Pick up to {n} existing {facet}s whose games would most resemble a game built on the new one in how they PLAY:
what the player does, its pacing, which genres and mechanics suit it, who it is for. Ignore ones that only share
words, setting or surface mood. Best first. Answer with JSON only: {{"picks": [numbers]}}"""

FORM_PROMPT = """You help a game designer. A new {facet} for a video game:

  {target}

Video game genres and mechanics, numbered:
{options}

Pick up to {n} genres or mechanics that a game built on the new {facet} would most naturally use: the ones that
would turn it into play. Prefer specific ones that fit this {facet} over ones that would fit almost anything.
Best first. Answer with JSON only: {{"picks": [numbers]}}"""

_pick_lock = threading.Lock()


class Picker:
    """Asks a chat model which options fit a new atom. Answers are cached on disk.

    A model whose name starts with "claude-" goes to the Claude API through the anthropic SDK (credentials from
    `ant auth login` or ANTHROPIC_API_KEY); any other name goes to the local OpenAI-compatible server at url."""

    def __init__(self, url, model, n=5, workers=4, effort="medium"):
        self.url, self.model, self.n, self.workers, self.effort = url, model, n, workers, effort
        self.cache = json.loads(PICK_CACHE.read_text(encoding="utf-8")) if PICK_CACHE.exists() else {}
        self.calls = 0
        self.usage = {"input": 0, "output": 0}
        self.claude = model.startswith("claude-")
        self._client = None             # connected on the first uncached question, so cached reruns need no credentials
        if self.claude:
            self.workers = max(workers, 8)

    @property
    def client(self):
        import anthropic
        with _pick_lock:
            if self._client is None:
                try:
                    client = anthropic.Anthropic()
                    client.models.retrieve(self.model)      # fails fast on missing credentials or a wrong model id
                except (anthropic.AuthenticationError, TypeError):
                    raise SystemExit("No Claude API credentials. Run `ant auth login` or set ANTHROPIC_API_KEY.")
                self._client = client
        return self._client

    def _schema(self):
        return {"type": "object", "required": ["picks"], "additionalProperties": False,
                "properties": {"picks": {"type": "array", "items": {"type": "integer"}}}}

    def _ask_claude(self, prompt):
        """-> the JSON text, or None if the request was declined (not cached, so a rerun asks again)."""
        import anthropic
        req = dict(model=self.model, max_tokens=16000,
                   output_config={"effort": self.effort, "format": {"type": "json_schema", "schema": self._schema()}},
                   messages=[{"role": "user", "content": prompt}])
        try:
            if "haiku" in self.model:      # Haiku has no server-side fallback; a refusal just leaves no picks
                resp = self.client.messages.create(**req)
            else:   # if the model declines on a safety classifier, let the API rerun the request on a suitable model
                resp = self.client.beta.messages.create(**req, betas=["server-side-fallback-2026-07-01"],
                                                        fallbacks="default")
        except anthropic.APIStatusError as e:
            raise RuntimeError(f"{e.status_code} from the Claude API: {e.message}") from e
        with _pick_lock:
            self.usage["input"] += resp.usage.input_tokens
            self.usage["output"] += resp.usage.output_tokens
        if resp.stop_reason == "refusal":
            return None
        return "".join(b.text for b in resp.content if b.type == "text")

    def _ask_local(self, prompt):
        for attempt in range(3):      # LM Studio occasionally answers 400 to a request it accepts on retry
            r = requests.post(self.url, timeout=600, json={
                "model": self.model, "temperature": 0, "max_tokens": 200, "reasoning_effort": "none",
                "messages": [{"role": "user", "content": prompt}],
                "response_format": {"type": "json_schema", "json_schema": {"name": "picks", "strict": True, "schema": {
                    **self._schema(), "properties": {"picks": {"type": "array", "items": {"type": "integer"},
                                                               "maxItems": self.n}}}}},
            })
            if r.status_code == 200:
                break
        if r.status_code != 200:
            raise RuntimeError(f"{r.status_code} from {self.url}: {r.text[:500]}")
        return r.json()["choices"][0]["message"].get("content") or ""

    def pick(self, facet, target, options, template=PICK_PROMPT):
        """-> indices into options."""
        prompt = template.format(facet=facet, target=target, n=self.n,
                                 options="\n".join(f"{i}. {o}" for i, o in enumerate(options, 1)))
        key = hashlib.sha1(f"{self.model}|{prompt}".encode()).hexdigest()
        if key not in self.cache:
            text = self._ask_claude(prompt) if self.claude else self._ask_local(prompt)
            if text is None:
                return []
            with _pick_lock:
                self.cache[key] = text
                self.calls += 1
        nums = [int(x) for x in re.findall(r"\d+", self.cache[key])]
        picks = list(dict.fromkeys(i - 1 for i in nums if 1 <= i <= len(options)))[:self.n]
        return picks

    def pick_many(self, jobs):
        with ThreadPoolExecutor(self.workers) as ex:
            return list(ex.map(lambda j: self.pick(*j[:3], **({"template": j[3]} if len(j) > 3 else {})), jobs))

    def save(self):
        with _pick_lock:
            PICK_CACHE.write_text(json.dumps(self.cache, indent=0, ensure_ascii=False), encoding="utf-8")


# --------------------------------------------------------------------------- predictors

def predict_rows(name, E, hid, vis_same, P_vis_rows, k=10, tau=0.05, alpha=1.0):
    """Predicted rows (len(hid), V_vis) for hidden atoms, from visible atoms of the same facet."""
    if name == "facet mean":
        return np.repeat(P_vis_rows.mean(0, keepdims=True), len(hid), 0)
    if name == "knn":
        S = E[hid] @ E[vis_same].T
        out = np.empty((len(hid), P_vis_rows.shape[1]), dtype=np.float32)
        for r, s in enumerate(S):
            top = np.argsort(-s)[:k]
            w = np.exp((s[top] - s[top].max()) / tau)
            out[r] = (w / w.sum()) @ P_vis_rows[top]
        return out
    if name == "ridge":
        X = E[vis_same]
        mu_x, mu_y = X.mean(0), P_vis_rows.mean(0)
        Xc, Yc = X - mu_x, P_vis_rows - mu_y
        # dual form: few atoms, many dimensions
        A = Xc @ Xc.T + alpha * np.eye(len(X))
        B = Xc.T @ np.linalg.solve(A, Yc)
        return (E[hid] - mu_x) @ B + mu_y
    raise ValueError(name)


# --------------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cutoff", default="2023-01-01")
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--text", choices=["definition", "name"], default="definition")
    ap.add_argument("--url", default="http://localhost:1234/v1/embeddings")
    ap.add_argument("--model", default="text-embedding-nomic-embed-text-v1.5")
    ap.add_argument("--k", type=int, default=10)
    ap.add_argument("--alpha", type=float, default=1.0)
    ap.add_argument("--drop-near", type=int, default=0,
                    help="hide each hidden atom's n most similar visible atoms from the predictor too")
    ap.add_argument("--llm", default=None,
                    help="chat model for the language-model bridge: a local one (qwen3.5-9b) or claude-haiku-5-5")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"],
                    help="effort for a Claude --llm")
    ap.add_argument("--chat-url", default="http://localhost:1234/v1/chat/completions")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default=str(EVAL / "bridge.json"))
    args = ap.parse_args()
    picker = Picker(args.chat_url, args.llm, effort=args.effort) if args.llm else None

    corpus = get_corpus("llm")
    V = len(corpus.vocab)
    E = embed(atom_texts(corpus, args.text), args.url, args.model)
    desc = atom_descriptions(corpus)
    cut = pd.Timestamp(args.cutoff)
    train = corpus.subset((corpus.dates < cut).to_numpy())
    test = corpus.subset((corpus.dates >= cut).to_numpy())
    full = Coherence(train.X)
    Xf = train.X.astype(np.float32)
    n = Xf.sum(0)
    trusted = (np.outer(n, n) / len(Xf)) >= 5          # cells where the full model's pair score rests on data

    rng = np.random.default_rng(args.seed)
    story = np.flatnonzero(np.isin(corpus.facet_of, STORY))
    fold_of = np.full(V, -1)
    for f in STORY:                                     # stratified: every fold hides some atoms of every facet
        ids = rng.permutation(story[corpus.facet_of[story] == f])
        fold_of[ids] = np.arange(len(ids)) % args.folds

    real = [faceted_set_of(a, corpus.facet_of, SET_FACETS) for a in test.atom_lists]
    real = np.array([r for r in real if r is not None])
    slot_of = {f: i for i, f in enumerate(SET_FACETS)}
    models = ["facet mean", "knn", "ridge"] + (["llm", "llm+knn", "llm-form", "llm+llm-form"] if picker else [])
    if picker:
        # one call per story atom: which genres and mechanics would turn it into play. All of them are visible
        form_ids = np.concatenate([corpus.atoms_in(f, for_ideas=True) for f in FORM])
        form_opts = [desc[a] for a in form_ids]
        fp = picker.pick_many([(str(corpus.facet_of[h]), desc[h], form_opts, FORM_PROMPT) for h in story])
        picker.save()
        form_picks = {int(h): form_ids[p] for h, p in zip(story, fp)}
        print(f"genre/mechanic picks for {len(story)} story atoms, {picker.calls} new model calls", flush=True)
    pair_pred = {m: [] for m in models}
    pair_true, pair_kind = [], []
    per_atom = []          # (max similarity to a visible atom of its facet, knn Spearman on its story-form cells)
    set_scores = {m: ([], []) for m in models + ["full"]}

    for fold in range(args.folds):
        hidden = np.flatnonzero(fold_of == fold)
        visible = np.setdiff1d(np.arange(V), hidden)
        coh = Coherence(train.X[:, visible])
        pos = np.full(V, -1)
        pos[visible] = np.arange(len(visible))

        # P over all atoms: visible block from the model that never saw the hidden atoms, hidden rows predicted
        P = {m: np.zeros((V, V), dtype=np.float32) for m in models}
        for m in models:
            P[m][np.ix_(visible, visible)] = coh.P
        for f in STORY:
            hid = hidden[corpus.facet_of[hidden] == f]
            vis_same = visible[corpus.facet_of[visible] == f]
            if len(hid) == 0:
                continue
            rows = coh.P[pos[vis_same]]
            # harder setting: each hidden atom loses its closest visible siblings, as an outside atom would have none
            keeps = [np.sort(np.argsort(-(E[vis_same] @ E[h]))[args.drop_near:]) for h in hid]
            if picker:
                picks = picker.pick_many([(f, desc[h], [desc[v] for v in vis_same[keep]]) for h, keep in zip(hid, keeps)])
                llm_pred = np.vstack([rows[keep[p]].mean(0) if p else rows[keep].mean(0)
                                      for keep, p in zip(keeps, picks)])
                picker.save()
                # llm-form: the siblings whose coherence with the picked genres and mechanics is highest
                form_pred = []
                for h, keep in zip(hid, keeps):
                    fpk = form_picks[int(h)]
                    if len(fpk):
                        prof = rows[keep][:, pos[fpk]].mean(1)
                        form_pred.append(rows[keep[np.argsort(-prof)[:5]]].mean(0))
                    else:
                        form_pred.append(rows[keep].mean(0))
                form_pred = np.vstack(form_pred)
            for m in models:
                if m == "llm":
                    pred = llm_pred
                elif m == "llm+knn":
                    pred = 0.5 * (llm_pred + P["knn"][np.ix_(hid, visible)])
                elif m == "llm-form":
                    pred = form_pred
                elif m == "llm+llm-form":
                    pred = 0.5 * (llm_pred + form_pred)
                else:
                    pred = np.vstack([predict_rows(m, E, [h], vis_same[keep], rows[keep], k=args.k, alpha=args.alpha)
                                      for h, keep in zip(hid, keeps)])
                P[m][np.ix_(hid, visible)] = pred
                P[m][np.ix_(visible, hid)] = pred.T
        # hidden-to-hidden pairs stay 0: the set test below only uses sets with one hidden atom

        # pair level: hidden x visible cells the full model trusts
        for h in hidden:
            js = visible[trusted[h, visible]]
            kind = np.where(np.isin(corpus.facet_of[js], FORM), "story-form",
                            np.where(np.isin(corpus.facet_of[js], STORY), "story-story", "story-other"))
            pair_true.append(full.P[h, js])
            pair_kind.append(kind)
            for m in models:
                pair_pred[m].append(P[m][h, js])
            form = kind == "story-form"
            if form.sum() >= 8:
                vis_same = visible[corpus.facet_of[visible] == corpus.facet_of[h]]
                rho = pd.Series(P["knn"][h, js[form]]).corr(pd.Series(full.P[h, js[form]]), method="spearman")
                per_atom.append((float((E[vis_same] @ E[h]).max()), float(rho)))

        # set level: real sets with exactly one hidden atom vs that atom swapped for another hidden one
        is_hidden = np.isin(real, hidden)
        one = real[is_hidden.sum(1) == 1]
        swapped = one.copy()
        for r in range(len(one)):
            slot = int(np.flatnonzero(np.isin(one[r], hidden))[0])
            cand = hidden[(corpus.facet_of[hidden] == SET_FACETS[slot]) & (hidden != one[r, slot])]
            swapped[r, slot] = rng.choice(cand)
        i, j = np.triu_indices(len(SET_FACETS), 1)
        for m in models + ["full"]:
            PM = full.P if m == "full" else P[m]
            # pairs only: the frequency term needs games, which an outside atom doesn't have
            sc = lambda S: PM[S[:, i], S[:, j]].mean(1) + full.w_min * PM[S[:, i], S[:, j]].min(1)
            set_scores[m][0].append(sc(one))
            set_scores[m][1].append(sc(swapped))
        print(f"fold {fold}: {len(hidden)} hidden atoms, {len(one)} test sets with one of them"
              + (f", {picker.calls} new model calls so far" if picker else ""), flush=True)

    true = np.concatenate(pair_true)
    kinds = np.concatenate(pair_kind)
    report = {"text": args.text, "model": args.model, "k": args.k, "alpha": args.alpha, "drop_near": args.drop_near,
              "hidden_atoms": int((fold_of >= 0).sum()), "pairs": {}, "sets": {}}
    print(f"\npair level: Spearman with the full model's pair scores (trusted cells)")
    print(f"{'':12s}" + "".join(f"{k:>14s}" for k in ["all", "story-form", "story-story"]))
    for m in models:
        pred = np.concatenate(pair_pred[m])
        row = {}
        for kname in ["all", "story-form", "story-story"]:
            sel = np.ones_like(kinds, dtype=bool) if kname == "all" else kinds == kname
            row[kname] = round(float(pd.Series(pred[sel]).corr(pd.Series(true[sel]), method="spearman")), 3)
        row["cells"] = {k: int((kinds == k).sum()) for k in ["story-form", "story-story"]}
        report["pairs"][m] = row
        print(f"{m:12s}" + "".join(f"{row[k]:14.3f}" for k in ["all", "story-form", "story-story"]))

    print(f"\nset level: AUC, real 2023+ sets vs hidden atom swapped ({sum(len(x) for x in set_scores['full'][0])} sets)")
    for m in models + ["full"]:
        a = auc(np.concatenate(set_scores[m][0]), np.concatenate(set_scores[m][1]))
        report["sets"][m] = round(float(a), 3)
        print(f"{m:12s} {a:.3f}")

    if picker:
        # are the picked genres and mechanics ones the atom really goes with? percentile of each pick's pair score
        # among all genre/mechanic atoms, in the model that saw every atom (0.5 = random picks)
        pct = []
        for h in story:
            fpk = form_picks[int(h)]
            if len(fpk):
                row = full.P[h, form_ids]
                pct.append(float(np.mean([(row < full.P[h, a]).mean() for a in fpk])))
        report["form_pick_percentile"] = round(float(np.mean(pct)), 3)
        print(f"\ngenre/mechanic picks: mean percentile of their true pair score {np.mean(pct):.2f} (random 0.50), "
              f"{len(pct)} atoms with picks")

    # does the bridge get worse for atoms unlike anything visible? outside atoms will sit further out
    pa = pd.DataFrame(per_atom, columns=["max_sim", "rho"])
    pa["band"] = pd.qcut(pa.max_sim, 3, labels=["least similar third", "middle third", "most similar third"])
    bands = pa.groupby("band", observed=True).agg(sim_from=("max_sim", "min"), sim_to=("max_sim", "max"),
                                                  median_rho=("rho", "median"), atoms=("rho", "size"))
    print("\nknn story-form Spearman per hidden atom, by similarity to its nearest visible atom")
    print(bands.round(3).to_string())
    report["by_similarity"] = bands.round(3).reset_index().astype({"band": str}).to_dict("records")

    # where would atoms from outside games land? premise-like subjects plain Opus liked, written like the
    # vocabulary's own entries (name: one-sentence definition)
    outside = [
        "change-ringing church bells: A band of ringers pulls ropes to sound a tower's bells in mathematically "
        "ordered sequences, each ringer tracking their bell's changing place by ear and memory.",
        "keeping records with knotted cords (khipu): Recording a community's census, tribute and history in knotted "
        "cords, where knot type, position and colour encode numbers that must be tied and read accurately.",
        "running a village barbershop: Cutting hair to each customer's taste, keeping regulars happy and hearing "
        "the town's news from the chair.",
        "night shift at a sleep clinic: Watching sleeping patients' monitors and brainwave traces through the night, "
        "scoring sleep stages and responding to anything unusual.",
        "delivering mail to nomadic herders: Carrying letters across open steppe to herding families who move with "
        "the seasons, finding each camp from clues, landmarks and word of mouth.",
    ]
    vis_premise = np.flatnonzero(corpus.facet_of == "premise")
    Eo = embed([f"clustering: premise in video games: " + t.replace(": ", ". ", 1) for t in outside],
               args.url, args.model)
    sims = (Eo @ E[vis_premise].T)
    report["outside_examples"] = []
    print("\noutside subjects as premises: similarity to the nearest game premise atom")
    for t, s_ in zip(outside, sims):
        j = int(np.argmax(s_))
        name = t.split(": ", 1)[0]
        report["outside_examples"].append({"text": t, "max_sim": round(float(s_[j]), 3),
                                           "nearest": corpus.vocab[vis_premise[j]]})
        print(f"  {s_[j]:.3f}  {name}  ->  {corpus.vocab[vis_premise[j]]}")
        if picker:
            p = picker.pick("premise", t, [desc[v] for v in vis_premise])
            report["outside_examples"][-1]["llm_picks"] = [corpus.vocab[vis_premise[i]] for i in p]
            print(f"         plays like: " + "; ".join(report["outside_examples"][-1]["llm_picks"]))
            p = picker.pick("premise", t, form_opts, FORM_PROMPT)
            report["outside_examples"][-1]["llm_form_picks"] = [corpus.vocab[form_ids[i]] for i in p]
            print(f"         genres/mechanics: " + "; ".join(report["outside_examples"][-1]["llm_form_picks"]))
    if picker:
        picker.save()
        if picker.claude:
            report["claude_usage"] = {**picker.usage, "new_calls": picker.calls, "effort": args.effort}
            print(f"\nClaude: {picker.calls} new calls, {picker.usage['input']:,} input and "
                  f"{picker.usage['output']:,} output tokens")
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
