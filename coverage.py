"""Concept coverage: tag pitches with the same story-atom vocabulary and tagger used for real games
(llm_atoms.py), then compare how much of each facet's space every source covers.

    python coverage.py results/pitches/pitches_llm5_100.md results/pitches/pitches_baseline_batch100.md --n 95

Text diversity (blind.py) only sees words. This sees concepts: two pitches about different bells in
different villages share no words but the same place, mood and premise. For each facet it reports the number of
distinct atoms used and the effective number exp(entropy). Tags are cached in data/llm/pitch_atoms_<file>.json.
Costs about $0.002 per pitch with Claude Haiku 5.5.
"""

import argparse
import json
import math
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from blind import pitches
from llm_atoms import LLM_DIR, client, tag_params, tag_schema, tag_system
from paths import EVAL


def tag_file(path, vocab):
    cache = LLM_DIR / f"pitch_atoms_{Path(path).stem}.json"
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    system, schema = tag_system(vocab), tag_schema(vocab)
    c = client()

    def one(text):
        for _ in range(2):   # retry once on a cut-off or malformed response
            resp = c.messages.create(**tag_params(system, schema, text))
            try:
                return json.loads("".join(b.text for b in resp.content if b.type == "text"))
            except json.JSONDecodeError:
                print(f"  bad response (stop_reason={resp.stop_reason}), retrying")
        return None

    with ThreadPoolExecutor(8) as pool:
        tags = list(pool.map(one, pitches(path)))
    failed = sum(t is None for t in tags)
    if failed:
        print(f"{path}: {failed} pitches could not be tagged, counted as untagged")
    tags = [t or {} for t in tags]
    cache.write_text(json.dumps(tags, indent=1, ensure_ascii=False), encoding="utf-8")
    return tags


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--n", type=int, default=None, help="compare the first n pitches of each file")
    ap.add_argument("--out", default=str(EVAL / "coverage.json"))
    ap.add_argument("--ideas", default=None,
                    help="the ideas JSON the first file was decoded from: also report decoder drift, i.e. how often "
                         "each sampled atom survives in its pitch and which atoms the decoder adds on its own")
    args = ap.parse_args()

    vocab = json.loads((LLM_DIR / "vocab.json").read_text(encoding="utf-8"))
    tags = {f: tag_file(f, vocab) for f in args.files}
    n = args.n or min(len(t) for t in tags.values())

    report = {"n": n, "facets": {}}
    print(f"{n} pitches per source; distinct atoms / effective number exp(H) / share held by top 3 atoms")
    print(f"{'facet':12}" + "".join(f"{Path(f).stem[:30]:>34}" for f in args.files))
    for facet, atoms in vocab.items():
        row, report["facets"][facet] = f"{facet:12}", {"vocab_size": len(atoms)}
        for f in args.files:
            cnt = Counter(a for t in tags[f][:n] for a in t.get(facet, []))
            total = sum(cnt.values()) or 1
            eff = math.exp(-sum(c / total * math.log(c / total) for c in cnt.values()))
            top3 = sum(c for _, c in cnt.most_common(3)) / total
            report["facets"][facet][f] = {"distinct": len(cnt), "effective": round(eff, 1),
                                          "top3_share": round(top3, 2), "top": cnt.most_common(5)}
            row += f"{len(cnt):>20}{eff:>7.1f}{top3:>7.0%}"
        print(row + f"   (of {len(atoms)})")
    if args.ideas:
        ideas = json.loads(Path(args.ideas).read_text(encoding="utf-8"))["ideas"]
        t0 = tags[args.files[0]]
        if len(ideas) != len(t0):   # decode.py keeps rank order, so pitches pair with ideas only if none were skipped
            raise SystemExit(f"{args.ideas} has {len(ideas)} ideas but {args.files[0]} has {len(t0)} pitches")
        ideas, t0 = ideas[:n], t0[:n]
        report["drift_n"] = n
        report["drift"] = {}
        print(f"\ndecoder drift in the first {n} of {args.files[0]}: sampled atom kept / atoms most often added on its own")
        for facet in vocab:
            pairs = [(i["atoms"][facet], t.get(facet, [])) for i, t in zip(ideas, t0) if facet in i["atoms"]]
            if not pairs:
                continue
            kept = sum(a in got for a, got in pairs) / len(pairs)
            added = Counter(x for a, got in pairs for x in got if x != a).most_common(3)
            report["drift"][facet] = {"kept": round(kept, 2), "added": added}
            print(f"  {facet:10} {kept:5.0%}   {added}")
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"-> {args.out}")


if __name__ == "__main__":
    main()
