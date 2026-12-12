"""LLM judges for pitches, blind to their source.

    python judge.py absolute                     # score every pitch in blind_review.md, 1-5 on three criteria
    python judge.py pairwise A.md B.md --pairs 30   # random A-vs-B pairs, judged in both orders

Judges: Claude Opus 5.5 and Claude Sonnet 5.5 (--judges). Two models from one family still share tastes, and
the plain-Claude baseline is close to their own default style, so check judges against human ratings before
trusting them: `absolute` reports agreement with any ratings already filled in blind_review_es.md / blind_review.md.
Results are cached in data/llm/judge_cache.json and summaries written to results/eval/judge_absolute.json / judge_pairwise.json.
"""

import argparse
import hashlib
import json
import random
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import anthropic
import numpy as np

from blind import KEY, RATING_RE, pitches
from llm_atoms import LLM_DIR
from paths import EVAL, REVIEW, out_path

CACHE = LLM_DIR / "judge_cache.json"
JUDGES = {"opus": "claude-opus-5-5", "sonnet": "claude-sonnet-5-5"}
CRITERIA = ["originality", "coherence", "appeal"]

RUBRIC = """You are an experienced game designer and publisher reviewing original video game pitches.

Criteria:
- originality: how far the idea is from games that already exist, as a whole (not just one gimmick).
  1 = a familiar game with new paint; 3 = a fresh twist on a known formula; 5 = nothing quite like it exists.
- coherence: whether the genre, mechanics, story, mood and look reinforce each other and the core loop is
  clearly playable. 1 = parts fight each other or the loop is unclear; 3 = works but some parts feel bolted on;
  5 = every part makes the others stronger.
- appeal: how many players would want to play this, judged for its audience rather than your own taste.
  1 = hard to imagine an audience; 3 = a solid niche; 5 = broad, immediate pull.

Use the whole scale. Judge only what the pitch says; ignore polish of the writing itself."""

ABS_SCHEMA = {
    "type": "object",
    "properties": {"notes": {"type": "string"},
                   **{c: {"type": "integer", "enum": [1, 2, 3, 4, 5]} for c in CRITERIA}},
    "required": ["notes", *CRITERIA], "additionalProperties": False,
}
PAIR_SCHEMA = {
    "type": "object",
    "properties": {"notes": {"type": "string"},
                   **{c: {"type": "string", "enum": ["A", "B", "tie"]} for c in CRITERIA}},
    "required": ["notes", *CRITERIA], "additionalProperties": False,
}


class Judge:
    def __init__(self):
        self.client = anthropic.Anthropic()
        self.cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}

    def ask(self, model, system, user, schema):
        k = hashlib.sha256(f"{model}\n{system}\n{user}".encode("utf-8")).hexdigest()[:20]
        if k in self.cache:
            return self.cache[k]
        for _ in range(2):
            resp = self.client.messages.create(
                model=model, max_tokens=4000, system=system,
                output_config={"effort": "medium", "format": {"type": "json_schema", "schema": schema}},
                messages=[{"role": "user", "content": user}],
            )
            try:
                out = json.loads("".join(b.text for b in resp.content if b.type == "text"))
                self.cache[k] = out
                return out
            except json.JSONDecodeError:
                continue
        return None

    def save(self):
        CACHE.write_text(json.dumps(self.cache, indent=1, ensure_ascii=False), encoding="utf-8")


def run(jobs, fn, workers=8):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(fn, jobs))


def human_ratings():
    """Filled-in ratings from the review files, by pitch id: (originality, coherence, want)."""
    out = {}
    for path in (REVIEW / "blind_review.md", REVIEW / "blind_review_es.md"):
        if path.exists():
            text = path.read_text(encoding="utf-8")
            for pid, block in re.findall(r"^## (P\d+)\n(.*?)(?=^## P\d+|\Z)", text, flags=re.M | re.S):
                m = re.search(RATING_RE, block)
                if m:
                    out[pid] = tuple(int(x) for x in m.groups())
    return out


def spearman(a, b):
    ra, rb = (np.argsort(np.argsort(x, kind="stable"), kind="stable") for x in (a, b))
    return float(np.corrcoef(ra, rb)[0, 1])


def cmd_absolute(args, judge):
    key = json.loads(KEY.read_text())
    text = (REVIEW / "blind_review.md").read_text(encoding="utf-8")
    items = {pid: re.split(r"^\*\*Rating:\*\*", b, flags=re.M)[0].strip().replace("#### ", "### ", 1)
             for pid, b in re.findall(r"^## (P\d+)\n(.*?)(?=^---\s*$|^## P\d+|\Z)", text, flags=re.M | re.S)}
    jobs = [(j, pid) for j in args.judges for pid in items]
    res = run(jobs, lambda job: judge.ask(JUDGES[job[0]], RUBRIC, f"Rate this pitch.\n\n{items[job[1]]}", ABS_SCHEMA))
    judge.save()
    scores = defaultdict(dict)   # judge -> pid -> [o, c, a]
    for (j, pid), r in zip(jobs, res):
        if r:
            scores[j][pid] = [r[c] for c in CRITERIA]

    report = {"by_source": {}, "agreement_with_human": {}, "judge_agreement": {}}
    print(f"{'source':34}{'n':>4}" + "".join(f"{j + ' ' + c[:4]:>13}" for j in args.judges for c in CRITERIA))
    for src in sorted(set(key.values())):
        pids = [p for p in items if key[p] == src]
        row, report["by_source"][src] = f"{src.replace('pitches_', '')[:33]:34}{len(pids):>4}", {}
        for j in args.judges:
            m = np.mean([scores[j][p] for p in pids if p in scores[j]], 0)
            report["by_source"][src][j] = dict(zip(CRITERIA, np.round(m, 2).tolist()))
            row += "".join(f"{v:>13.2f}" for v in m)
        print(row)

    if len(args.judges) == 2:
        a, b = args.judges
        common = [p for p in items if p in scores[a] and p in scores[b]]
        rho = [spearman([scores[a][p][i] for p in common], [scores[b][p][i] for p in common]) for i in range(3)]
        report["judge_agreement"] = dict(zip(CRITERIA, np.round(rho, 2).tolist()))
        print(f"\n{a} vs {b} rank agreement (Spearman): " + ", ".join(f"{c} {r:.2f}" for c, r in zip(CRITERIA, rho)))

    human = human_ratings()
    if human:
        print(f"\nagreement with your {len(human)} ratings (Spearman; your third score is 'want to make it'):")
        for j in args.judges:
            common = [p for p in human if p in scores[j]]
            rho = [spearman([human[p][i] for p in common], [scores[j][p][i] for p in common]) for i in range(3)]
            report["agreement_with_human"][j] = {"n": len(common), **dict(zip(CRITERIA, np.round(rho, 2).tolist()))}
            print(f"  {j:7} " + ", ".join(f"{c} {r:+.2f}" for c, r in zip(CRITERIA, rho)))
    out = out_path(EVAL, "judge_absolute.json")
    out.write_text(json.dumps(report, indent=1), encoding="utf-8")
    print(f"-> {out}")


def cmd_pairwise(args, judge):
    A, B = pitches(args.a), pitches(args.b)
    rng = random.Random(args.seed)
    n = min(args.pairs, len(A), len(B))
    pairs = list(zip(rng.sample(range(len(A)), n), rng.sample(range(len(B)), n)))
    # each pair in both orders, so a judge's preference for the first or second slot cancels out
    jobs = [(j, ia, ib, flip) for j in args.judges for ia, ib in pairs for flip in (False, True)]

    def one(job):
        j, ia, ib, flip = job
        first, second = (B[ib], A[ia]) if flip else (A[ia], B[ib])
        user = (f"Compare these two pitches on each criterion. Answer A, B or tie.\n\n"
                f"=== Pitch A ===\n{first}\n\n=== Pitch B ===\n{second}")
        r = judge.ask(JUDGES[j], RUBRIC, user, PAIR_SCHEMA)
        if not r:
            return None
        # score from the point of view of file A: 1 win, 0.5 tie, 0 loss
        win = {"A": 0.0 if flip else 1.0, "B": 1.0 if flip else 0.0, "tie": 0.5}
        return {c: win[r[c]] for c in CRITERIA}

    res = run(jobs, one)
    judge.save()
    report = {"a": args.a, "b": args.b, "pairs": n, "judges": {}}
    print(f"{n} pairs, each judged in both orders. Win rate of {args.a} over {args.b} (0.5 = even):")
    for j in args.judges:
        rows = [(job, r) for job, r in zip(jobs, res) if r and job[0] == j]
        rate = {c: float(np.mean([r[c] for _, r in rows])) for c in CRITERIA}
        # position bias: how often the first-shown pitch wins
        first_wins = np.mean([(r["originality"] == (0.0 if job[3] else 1.0)) for job, r in rows])
        # 95% interval by bootstrapping over pairs
        by_pair = defaultdict(list)
        for job, r in rows:
            by_pair[(job[1], job[2])].append(r)
        keys = list(by_pair)
        ci = {}
        boot = np.random.default_rng(0)
        for c in CRITERIA:
            means = [np.mean([x[c] for k in boot.choice(len(keys), len(keys)) for x in by_pair[keys[k]]])
                     for _ in range(2000)]
            ci[c] = np.percentile(means, [2.5, 97.5]).round(2).tolist()
        report["judges"][j] = {"win_rate": {c: round(v, 3) for c, v in rate.items()}, "ci95": ci,
                               "first_shown_wins_originality": round(float(first_wins), 2)}
        print(f"  {j:7} " + ", ".join(f"{c} {rate[c]:.2f} [{ci[c][0]:.2f}-{ci[c][1]:.2f}]" for c in CRITERIA)
              + f"   (first-shown pitch wins originality {first_wins:.0%})")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1), encoding="utf-8")
    print(f"-> {out}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("absolute")
    a.add_argument("--judges", nargs="+", default=list(JUDGES), choices=list(JUDGES))
    p = sub.add_parser("pairwise")
    p.add_argument("a")
    p.add_argument("b")
    p.add_argument("--pairs", type=int, default=30)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--judges", nargs="+", default=list(JUDGES), choices=list(JUDGES))
    p.add_argument("--out", default=str(EVAL / "judge_pairwise.json"))
    args = ap.parse_args()
    try:
        judge = Judge()
        {"absolute": cmd_absolute, "pairwise": cmd_pairwise}[args.cmd](args, judge)
    except anthropic.AuthenticationError:
        raise SystemExit("No Claude API credentials. Run `ant auth login` or set ANTHROPIC_API_KEY.")


if __name__ == "__main__":
    main()
