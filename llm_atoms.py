"""Richer story / mood / ambience atoms, extracted by Claude from store descriptions.

The paper's recipe (extract concepts, cluster them into atoms) in three steps:

  1. propose  Haiku reads a sample of descriptions and writes short free-text phrases per facet.
  2. vocab    Opus clusters each facet's phrases into a vocabulary of 30-60 named atoms
              (data/llm/vocab.json, plain JSON you can edit by hand).
  3. tag      Haiku tags every trial game with 0-3 atoms per facet, choosing only from the vocabulary.

Run:
    python llm_atoms.py select --n 5000         # pick the trial games (no API calls)
    python llm_atoms.py estimate                # token and dollar estimate (no API calls)
    python llm_atoms.py propose --n 600
    python llm_atoms.py vocab
    python llm_atoms.py tag                     # Batch API, 50% price; add --wait to block
    python llm_atoms.py collect                 # fetch batch results -> data/llm/game_atoms.jsonl

Credentials: `ant auth login`, or set ANTHROPIC_API_KEY.
"""

import argparse
import json
import random
import re
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from alien import CSV, LLM_DIR, load_corpus

EXTRACT_MODEL = "claude-haiku-5-5"
VOCAB_MODEL = "claude-opus-5-5"

LLM_FACETS = {
    "premise": "the core situation or story hook the player is in (e.g. 'stranded crew rebuilding a ship', "
               "'new heir inheriting a failing estate')",
    "conflict": "what opposes the player or drives tension (e.g. 'rival corporation', 'slowly spreading curse')",
    "theme": "what the game is about underneath (e.g. 'grief and letting go', 'cost of ambition')",
    "protagonist": "who the player is, as a role (e.g. 'retired soldier', 'lost child', 'faceless commander')",
    "place": "the concrete locale, narrower than a genre setting (e.g. 'isolated lighthouse', "
             "'small coastal town', 'office tower')",
    "mood": "the emotional feel of playing it (e.g. 'melancholic calm', 'mounting dread', 'goofy chaos')",
    "ambience": "the audiovisual atmosphere (e.g. 'rain-soaked neon nights', 'sunlit watercolor countryside', "
                "'droning analog synths')",
}

STORY_IDEA_FACETS = ["genre", "mechanic", "place", "premise", "theme", "mood", "ambience"]

PRICES = {  # $ per million tokens: input, output, cache read
    EXTRACT_MODEL: (0.10, 0.50, 0.01),
    VOCAB_MODEL: (4.00, 20.00, 0.20),
}

LLM_DIR.mkdir(parents=True, exist_ok=True)
TRIAL = LLM_DIR / "trial_ids.json"
PHRASES = LLM_DIR / "phrases.jsonl"
VOCAB = LLM_DIR / "vocab.json"
STATE = LLM_DIR / "batch_state.json"
OUT = LLM_DIR / "game_atoms.jsonl"


# --------------------------------------------------------------------------- data

def clean(text, limit=2500):
    text = re.sub(r"<[^>]+>", " ", str(text or ""))
    return re.sub(r"\s+", " ", text).strip()[:limit]


def load_descriptions(ids):
    df = pd.read_csv(CSV, usecols=["AppID", "Name", "Tags", "About the game"], low_memory=False)
    df = df[df.AppID.isin(ids)].rename(columns={"About the game": "About"})
    return {int(r.AppID): {"name": r.Name, "tags": r.Tags if isinstance(r.Tags, str) else "", "about": clean(r.About)}
            for r in df.itertuples(index=False) if isinstance(r.Name, str)}


def game_text(g):
    return f"Title: {g['name']}\nSteam tags: {g['tags']}\n\nStore description:\n{g['about']}"


def trial_ids():
    return json.loads(TRIAL.read_text())


# --------------------------------------------------------------------------- client helpers

def client():
    import anthropic
    return anthropic.Anthropic()


def call_json(model, system, user, schema, effort="low", max_tokens=16000):
    import anthropic
    try:
        resp = client().messages.create(
            model=model, max_tokens=max_tokens, system=system,
            output_config={"effort": effort, "format": {"type": "json_schema", "schema": schema}},
            messages=[{"role": "user", "content": user}],
        )
    except anthropic.AuthenticationError:
        raise SystemExit("No Claude API credentials. Run `ant auth login` or set ANTHROPIC_API_KEY.")
    if resp.stop_reason != "end_turn":
        raise RuntimeError(f"stop_reason={resp.stop_reason}")
    text = "".join(b.text for b in resp.content if b.type == "text")
    return json.loads(text), resp.usage


# --------------------------------------------------------------------------- 0. select

def cmd_select(args):
    """Developer-clustered sample: pick whole developers with >= 3 qualifying games until
    ~n games, so every trial game sits inside a repertoire the availability model can use."""
    corpus = load_corpus()
    about = pd.read_csv(CSV, usecols=["AppID", "About the game"], low_memory=False)
    long_enough = set(about.AppID[about["About the game"].fillna("").str.len() >= 400].astype(int))

    by_dev = {}
    for gid, devs in zip(corpus.ids, corpus.devs):
        if int(gid) in long_enough:
            for d in devs:
                by_dev.setdefault(d, []).append(int(gid))
    devs = [d for d, gs in by_dev.items() if len(gs) >= 3]
    random.Random(args.seed).shuffle(devs)
    chosen = []
    seen = set()
    for d in devs:
        new = [g for g in by_dev[d] if g not in seen]
        chosen += new
        seen.update(new)
        if len(chosen) >= args.n:
            break
    chosen = list(dict.fromkeys(chosen))   # the CSV repeats a few AppIDs
    TRIAL.write_text(json.dumps(chosen))
    print(f"{len(chosen)} games from {devs.index(d) + 1} developers -> {TRIAL}")


# --------------------------------------------------------------------------- 1. propose

PROPOSE_SYSTEM = (
    "You read a video game's store page and describe it along design facets. For each facet write 1-3 short, "
    "generic phrases (2-6 words, lowercase). Generic means reusable for other games: no proper names, no titles, "
    "no franchise terms. If the page says nothing about a facet, return an empty list for it.\n\nFacets:\n"
    + "\n".join(f"- {k}: {v}" for k, v in LLM_FACETS.items())
)

PROPOSE_SCHEMA = {
    "type": "object",
    "properties": {f: {"type": "array", "items": {"type": "string"}} for f in LLM_FACETS},
    "required": list(LLM_FACETS),
    "additionalProperties": False,
}


def cmd_propose(args):
    ids = trial_ids()
    sample = random.Random(args.seed).sample(ids, min(args.n, len(ids)))
    games = load_descriptions(sample)
    done = set()
    if PHRASES.exists():
        done = {json.loads(l)["appid"] for l in PHRASES.open(encoding="utf-8")}
    todo = [g for g in sample if g in games and g not in done]
    print(f"proposing phrases for {len(todo)} games ({len(done)} already done)")

    def one(gid):
        out, _ = call_json(EXTRACT_MODEL, PROPOSE_SYSTEM, game_text(games[gid]), PROPOSE_SCHEMA)
        return gid, out

    with ThreadPoolExecutor(args.workers) as pool, PHRASES.open("a", encoding="utf-8") as f:
        for i, fut in enumerate([pool.submit(one, g) for g in todo], 1):
            try:
                gid, out = fut.result()
            except Exception as e:  # keep going; failed games can be retried by re-running
                print(f"  failed: {e}")
                continue
            f.write(json.dumps({"appid": gid, "phrases": out}) + "\n")
            if i % 50 == 0:
                print(f"  {i}/{len(todo)}")


# --------------------------------------------------------------------------- 2. vocab

VOCAB_SYSTEM = """You build a vocabulary of design atoms for one facet of video games.

You get free-text phrases that a model wrote for many games, with how often each came up. Group them into
between 30 and 60 atoms. Each atom is a named cluster:
- name: 2-5 words, lowercase, generic, reusable across games.
- definition: one line saying what belongs in it.
Granularity: specific enough to inspire a designer ("inheriting a failing estate", not "story"), general
enough that it would fit at least 10 games out of a few thousand. Cover the frequent phrases first; drop
one-off noise. Atoms must not overlap much with each other."""

VOCAB_SCHEMA = {
    "type": "object",
    "properties": {"atoms": {"type": "array", "items": {
        "type": "object",
        "properties": {"name": {"type": "string"}, "definition": {"type": "string"}},
        "required": ["name", "definition"], "additionalProperties": False}}},
    "required": ["atoms"],
    "additionalProperties": False,
}


def phrase_counts():
    counts = {f: Counter() for f in LLM_FACETS}
    for line in PHRASES.open(encoding="utf-8"):
        for f, items in json.loads(line)["phrases"].items():
            counts[f].update(p.strip().lower() for p in items if p.strip())
    return counts


def cmd_vocab(args):
    counts = phrase_counts()
    vocab = json.loads(VOCAB.read_text(encoding="utf-8")) if VOCAB.exists() else {}
    for f, desc in LLM_FACETS.items():
        if f in vocab and not args.redo:
            print(f"{f}: kept existing {len(vocab[f])} atoms")
            continue
        lines = "\n".join(f"{n}\t{p}" for p, n in counts[f].most_common(args.max_phrases))
        user = f"Facet: {f} = {desc}\n\nPhrases (count<TAB>phrase):\n{lines}"
        out, usage = call_json(VOCAB_MODEL, VOCAB_SYSTEM, user, VOCAB_SCHEMA, effort="high")
        atoms = {a["name"].strip().lower(): a["definition"].strip() for a in out["atoms"]}
        vocab[f] = [{"name": n, "definition": d} for n, d in atoms.items()]
        VOCAB.write_text(json.dumps(vocab, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"{f}: {len(atoms)} atoms ({usage.input_tokens} in / {usage.output_tokens} out tokens)")
    print(f"vocabulary -> {VOCAB}  (edit freely, then run tag)")


# --------------------------------------------------------------------------- 3. tag

def tag_system(vocab):
    parts = ["You tag a video game with design atoms from a fixed vocabulary. For each facet pick 0-3 atoms that "
             "clearly fit, most central first. Pick none when the store page gives no evidence. Never stretch."]
    for f, atoms in vocab.items():
        parts.append(f"\n## {f}: {LLM_FACETS[f]}")
        parts += [f"- {a['name']}: {a['definition']}" for a in atoms]
    return "\n".join(parts)


def tag_schema(vocab):
    return {
        "type": "object",
        "properties": {f: {"type": "array", "items": {"type": "string", "enum": [a["name"] for a in atoms]}}
                       for f, atoms in vocab.items()},
        "required": list(vocab),
        "additionalProperties": False,
    }


def tag_params(system, schema, text):
    return {
        "model": EXTRACT_MODEL,
        "max_tokens": 2000,
        # the vocabulary is the same for every game: cache it
        "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        "output_config": {"effort": "low", "format": {"type": "json_schema", "schema": schema}},
        "messages": [{"role": "user", "content": text}],
    }


def cmd_tag(args):
    from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
    from anthropic.types.messages.batch_create_params import Request

    vocab = json.loads(VOCAB.read_text(encoding="utf-8"))
    system, schema = tag_system(vocab), tag_schema(vocab)
    done = {json.loads(l)["appid"] for l in OUT.open(encoding="utf-8")} if OUT.exists() else set()
    ids = [g for g in dict.fromkeys(trial_ids()) if g not in done][: args.limit]   # dedupe, keep order
    games = load_descriptions(ids)
    reqs = [Request(custom_id=str(g), params=MessageCreateParamsNonStreaming(**tag_params(system, schema, game_text(games[g]))))
            for g in ids if g in games]
    if not reqs:
        print("nothing to tag")
        return
    # every request repeats the vocabulary, so stay well under the 256 MB batch size limit
    state = json.loads(STATE.read_text()) if STATE.exists() else {"batches": []}
    for a in range(0, len(reqs), args.chunk):
        batch = client().messages.batches.create(requests=reqs[a:a + args.chunk])
        state["batches"].append(batch.id)
        STATE.write_text(json.dumps(state, indent=2))
        print(f"submitted batch {batch.id} with {len(reqs[a:a + args.chunk])} games")
    if args.wait:
        cmd_collect(args)


def cmd_collect(args):
    c = client()
    state = json.loads(STATE.read_text())
    vocab = json.loads(VOCAB.read_text(encoding="utf-8"))
    names = {f: {a["name"] for a in atoms} for f, atoms in vocab.items()}
    pending = []
    for bid in state["batches"]:
        while True:
            b = c.messages.batches.retrieve(bid)
            if b.processing_status == "ended" or not args.wait:
                break
            print(f"{bid}: {b.request_counts.processing} still processing")
            time.sleep(60)
        if b.processing_status != "ended":
            pending.append(bid)
            print(f"{bid}: {b.processing_status}, {b.request_counts.processing} processing")
            continue
        n_ok = n_bad = 0
        with OUT.open("a", encoding="utf-8") as f:
            for r in c.messages.batches.results(bid):
                if r.result.type != "succeeded" or r.result.message.stop_reason != "end_turn":
                    n_bad += 1
                    continue
                text = "".join(x.text for x in r.result.message.content if x.type == "text")
                atoms = json.loads(text)
                atoms = {k: [a for a in v if a in names[k]][:3] for k, v in atoms.items() if k in names}
                f.write(json.dumps({"appid": int(r.custom_id), "atoms": atoms}) + "\n")
                n_ok += 1
        print(f"{bid}: {n_ok} games tagged, {n_bad} failed (re-run tag to retry them)")
    state["batches"] = pending
    STATE.write_text(json.dumps(state, indent=2))


# --------------------------------------------------------------------------- estimate

def tokens(text):
    return len(text) / 3.6  # rough average for English prose


def cmd_estimate(args):
    ids = trial_ids()
    games = load_descriptions(ids)
    per_game = np.mean([tokens(game_text(g)) for g in games.values()])
    est_vocab_atoms = 45 * len(LLM_FACETS)
    vocab_sys = tokens(tag_system({f: [{"name": "x" * 22, "definition": "y" * 70}] * 45 for f in LLM_FACETS}))

    i, o, cr = PRICES[EXTRACT_MODEL]
    propose = args.propose_n * ((tokens(PROPOSE_SYSTEM) + per_game) * i + 150 * o) / 1e6
    vi, vo, _ = PRICES[VOCAB_MODEL]
    vocab = len(LLM_FACETS) * (20_000 * vi + 8_000 * vo) / 1e6
    n = len(games)
    tag = n * ((per_game * i) + (vocab_sys * cr) + 400 * o) / 1e6 * 0.5   # batch = half price
    tag_uncached = n * ((per_game + vocab_sys) * i + 400 * o) / 1e6 * 0.5
    print(f"trial games: {n}, avg description ~{per_game:.0f} tokens, vocabulary prompt ~{vocab_sys:.0f} tokens "
          f"(~{est_vocab_atoms} atoms)")
    print(f"propose ({args.propose_n} games, Haiku):   ~${propose:.2f}")
    print(f"vocab (7 facets, Opus, high effort): ~${vocab:.2f}")
    print(f"tag ({n} games, Haiku, batch):     ~${tag:.2f} with cache hits, ~${tag_uncached:.2f} without")
    print(f"total:                              ~${propose + vocab + tag:.2f} to ${propose + vocab + tag_uncached:.2f}")
    print("Output tokens include some adaptive thinking at low effort; treat this as +/- 50%.")


# --------------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("select"); s.add_argument("--n", type=int, default=5000); s.add_argument("--seed", type=int, default=0)
    s = sub.add_parser("estimate"); s.add_argument("--propose-n", type=int, default=600)
    s = sub.add_parser("propose"); s.add_argument("--n", type=int, default=600)
    s.add_argument("--seed", type=int, default=0); s.add_argument("--workers", type=int, default=8)
    s = sub.add_parser("vocab"); s.add_argument("--max-phrases", type=int, default=1500); s.add_argument("--redo", action="store_true")
    s = sub.add_parser("tag"); s.add_argument("--limit", type=int, default=None); s.add_argument("--wait", action="store_true")
    s.add_argument("--chunk", type=int, default=1000, help="games per batch")
    s = sub.add_parser("collect"); s.add_argument("--wait", action="store_true")
    args = ap.parse_args()
    globals()[f"cmd_{args.cmd}"](args)


if __name__ == "__main__":
    main()
