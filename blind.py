"""Blind comparison of pitch sets, plus a diversity measure.

    python blind.py results/pitches/pitches_llm_beta0.5.md results/pitches/pitches_baseline_independent.md --n 15
    python blind.py a.md b.md:30 --n 15      # file:n overrides --n for that file
        -> results/review/blind_review.md   pitches shuffled, sources hidden, a rating line under each
        -> results/review/blind_key.json    which pitch came from which file (gitignored)
        -> prints diversity per source (no API calls)

After rating, fill in the scores in blind_review.md and run
    python blind.py --score results/review/blind_review.md

--out names another review file (its key goes next to it as <name>_key.json), so earlier reviews are kept;
a bare file name goes in results/review/:
    python blind.py a.md b.md --out blind_review_outside.md
    python blind.py --score results/review/blind_review_outside.md   # or its translation, blind_review_outside_es.md
"""

import argparse
import json
import random
import re
from pathlib import Path

import numpy as np

from paths import REVIEW as REVIEW_DIR

KEY = REVIEW_DIR / "blind_key.json"
REVIEW = REVIEW_DIR / "blind_review.md"
RATING_LINE = "**Rating:** originality _/5 · coherence _/5 · want to make it _/5"
RATING_RE = (r"(?:originality|originalidad) (\d)\s*/5 · (?:coherence|coherencia) (\d)\s*/5 · "
             r"(?:want to make it|ganas de hacerlo) (\d)\s*/5")   # also matches translate_review.py's Spanish line


def pitches(path):
    """Every '### Title ...' block in a pitch file, without the atoms or score lines above it."""
    text = Path(path).read_text(encoding="utf-8")
    blocks = re.split(r"^(?=### )", text, flags=re.M)
    out = []
    for b in blocks:
        if not b.startswith("### "):
            continue
        b = re.split(r"^## ", b, flags=re.M)[0].strip()      # stop at the next idea header
        b = re.sub(r"^\*\*How the atoms fit:\*\*.*?(?=^\*\*|\Z)", "", b, flags=re.M | re.S)  # baseline has none
        out.append(re.sub(r"(\n-{3,}\s*)+$", "", b.strip()))  # drop trailing --- separators
    return out


# --------------------------------------------------------------------------- diversity

WORD = re.compile(r"[a-z][a-z'-]{2,}")
STOP = set("the and for with that this you your are from into their they them its not but can has have will "
           "each one two out all who what when where how than then more most only own very just also over "
           "about after before every under while which would could should been being was were".split())


def tfidf(docs):
    toks = [[w for w in WORD.findall(d.lower()) if w not in STOP] for d in docs]
    vocab = {w: i for i, w in enumerate(sorted({w for t in toks for w in t}))}
    M = np.zeros((len(docs), len(vocab)))
    for r, t in enumerate(toks):
        for w in t:
            M[r, vocab[w]] += 1
    idf = np.log((1 + len(docs)) / (1 + (M > 0).sum(0))) + 1
    M = M * idf
    return M / np.maximum(np.linalg.norm(M, axis=1, keepdims=True), 1e-9)


def diversity(docs, dup=0.35):
    """Vendi score (effective number of distinct items, from the paper) on TF-IDF cosine,
    and the share of pitches with a near-duplicate in the same set."""
    E = tfidf(docs)
    K = E @ E.T
    lam = np.clip(np.linalg.eigvalsh(K / len(docs)), 1e-12, None)
    vendi = float(np.exp(-(lam * np.log(lam)).sum()))
    off = K - np.eye(len(docs))
    near = float((off.max(1) > dup).mean())
    return vendi, near, float(off.sum() / (len(docs) * (len(docs) - 1)))


# --------------------------------------------------------------------------- main

def key_for(review):
    """blind_review.md and its translations share blind_key.json; any other review has <stem>_key.json."""
    stem = Path(review).stem
    stem = stem[:-3] if stem.endswith("_es") else stem
    return KEY if stem == "blind_review" else Path(review).with_name(f"{stem}_key.json")


def build(files, n, seed, review=REVIEW):
    review = Path(review)
    if review.parent == Path("."):
        review = REVIEW_DIR / review      # a bare name goes with the other reviews
    rng = random.Random(seed)
    items = []
    print(f"{'source':45s} {'n':>3s} {'Vendi':>6s} {'near-dup':>9s} {'mean cos':>9s}")
    for spec in files:
        f, _, k = spec.rpartition(":") if re.search(r":\d+$", spec) else (spec, "", "")
        ps = pitches(f)
        rng.shuffle(ps)
        ps = ps[:int(k) if k else n]
        v, near, mc = diversity(ps)
        print(f"{f:45s} {len(ps):3d} {v:6.1f} {near:9.0%} {mc:9.3f}")
        items += [(f, p) for p in ps]
    rng.shuffle(items)
    lines = ["# Blind review\n", f"Sources are hidden. Rate each pitch, then run `python blind.py --score {review.as_posix()}`.\n"]
    key = {}
    for i, (f, p) in enumerate(items, 1):
        pid = f"P{i:02d}"
        key[pid] = Path(f).name
        lines.append(f"---\n\n## {pid}\n\n{p.replace('### ', '#### ', 1)}\n\n{RATING_LINE}\n")
    review.parent.mkdir(parents=True, exist_ok=True)
    review.write_text("\n".join(lines), encoding="utf-8")
    key_for(review).write_text(json.dumps(key, indent=2))
    print(f"{len(items)} pitches -> {review} (key in {key_for(review)}; don't open it before rating)")


def score(path):
    key = json.loads(key_for(path).read_text())
    text = Path(path).read_text(encoding="utf-8")
    rows = {}
    for pid, block in re.findall(r"^## (P\d+)\n(.*?)(?=^## P\d+|\Z)", text, flags=re.M | re.S):
        m = re.search(RATING_RE, block)
        if m:
            rows.setdefault(key[pid], []).append([int(x) for x in m.groups()])
    if not rows:
        raise SystemExit("No filled-in ratings found: replace each _ with a number from 1 to 5.")
    print(f"{'source':45s} {'n':>3s} {'orig':>5s} {'coh':>5s} {'want':>5s}")
    for f, rs in rows.items():
        m = np.mean(rs, 0)
        print(f"{f:45s} {len(rs):3d} {m[0]:5.2f} {m[1]:5.2f} {m[2]:5.2f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--n", type=int, default=15, help="pitches per source")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--score", default=None)
    ap.add_argument("--out", default=str(REVIEW), help="review file to write")
    args = ap.parse_args()
    if args.score:
        score(args.score)
    else:
        build(args.files, args.n, args.seed, args.out)


if __name__ == "__main__":
    main()
