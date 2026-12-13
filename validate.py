"""Temporal validation: fit on games released before the cutoff, test on later ones.

1. Coherence AUC: do real later games' faceted sets score above random sets,
   and above real sets with one atom swapped out?
2. Future-triple recovery (the paper's test): among atom triples that no game
   used before the cutoff, which ones did later games use? Does ranking by F
   put those near the top more often than chance?
"""

import argparse
import json
from itertools import combinations

import numpy as np
import pandas as pd

from paths import EVAL, out_path

from alien import (DEFAULT_IDEA_FACETS, Availability, Coherence, Scorer, get_corpus,
                   random_faceted_sets)


def auc(pos, neg):
    allv = np.concatenate([pos, neg])
    ranks = pd.Series(allv).rank().to_numpy()
    rp = ranks[: len(pos)].sum()
    return (rp - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def faceted_set_of(atom_list, facet_of, facets):
    """First atom of each facet in Steam's tag order (tags are sorted by votes)."""
    out = {}
    for a in atom_list:
        out.setdefault(facet_of[a], a)
    return [out[f] for f in facets] if all(f in out for f in facets) else None


_comb_cache = {}


def triple_codes(atom_lists, V):
    codes = []
    for atoms in atom_lists:
        a = np.sort(np.asarray(atoms))
        n = len(a)
        if n < 3:
            continue
        if n not in _comb_cache:
            _comb_cache[n] = np.array(list(combinations(range(n), 3)))
        idx = a[_comb_cache[n]]
        codes.append((idx[:, 0] * V + idx[:, 1]) * V + idx[:, 2])
    return np.concatenate(codes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cutoff", default="2023-01-01")
    ap.add_argument("--min-future", type=int, default=3, help="later games needed to count as a target")
    ap.add_argument("--pool-sample", type=int, default=300_000)
    ap.add_argument("--top", type=float, default=0.01, help="fraction of the ranking to check")
    ap.add_argument("--atoms", choices=["tags", "llm"], default="tags")
    ap.add_argument("--facets", nargs="+", default=None)
    args = ap.parse_args()
    if args.facets is None:
        from llm_atoms import STORY_IDEA_FACETS
        args.facets = STORY_IDEA_FACETS if args.atoms == "llm" else DEFAULT_IDEA_FACETS

    corpus = get_corpus(args.atoms)
    cut = pd.Timestamp(args.cutoff)
    train = corpus.subset((corpus.dates < cut).to_numpy())
    test = corpus.subset((corpus.dates >= cut).to_numpy())
    V = len(corpus.vocab)
    print(f"train games {len(train.names)}  test games {len(test.names)}  atoms {V}")

    coh = Coherence(train.X)
    ava = Availability(train, min_games=2 if args.atoms == "llm" else 3)
    rng = np.random.default_rng(0)
    report = {"atoms": args.atoms, "facets": args.facets, "cutoff": args.cutoff, "train_games": len(train.names), "test_games": len(test.names)}

    # 1. coherence AUC on faceted sets
    facets = args.facets
    real = [faceted_set_of(a, corpus.facet_of, facets) for a in test.atom_lists]
    real = np.array([r for r in real if r is not None])
    rand = random_faceted_sets(corpus, facets, len(real), rng)
    swapped = real.copy()
    for row in swapped:
        slot = rng.integers(len(facets))
        row[slot] = rng.choice(corpus.atoms_in(facets[slot]))
    Cr, Cn, Cs = coh.score(real), coh.score(rand), coh.score(swapped)
    report["auc_real_vs_random"] = round(auc(Cr, Cn), 3)
    report["auc_real_vs_one_swapped"] = round(auc(Cr, Cs), 3)
    print(f"coherence AUC on {len(real)} later games: vs random {report['auc_real_vs_random']}, "
          f"vs one atom swapped {report['auc_real_vs_one_swapped']}")

    # 2. future-triple recovery
    if args.atoms == "llm":   # keep the triple universe manageable: only the idea facets' atoms
        universe = np.flatnonzero(np.isin(corpus.facet_of, facets))
    else:
        universe = np.arange(V)
    remap = np.full(V, -1)
    remap[universe] = np.arange(len(universe))
    sub = lambda lists: [[remap[a] for a in al if remap[a] >= 0] for al in lists]
    V = len(universe)
    tr_codes = np.unique(triple_codes(sub(train.atom_lists), V))
    te_codes, te_counts = np.unique(triple_codes(sub(test.atom_lists), V), return_counts=True)
    targets = set(te_codes[(te_counts >= args.min_future) & ~np.isin(te_codes, tr_codes)].tolist())

    # every triple, coherence for all of them
    i, j, k = [], [], []
    for a in range(V):
        jj, kk = np.triu_indices(V - a - 1, 1)
        i.append(np.full(len(jj), a)); j.append(jj + a + 1); k.append(kk + a + 1)
    T = np.stack([np.concatenate(i), np.concatenate(j), np.concatenate(k)], 1)
    codes = (T[:, 0] * V + T[:, 1]) * V + T[:, 2]
    unseen = ~np.isin(codes, tr_codes)
    T, codes = universe[T[unseen]], codes[unseen]
    is_target = np.isin(codes, list(targets))
    print(f"triples unseen before cutoff {len(T):,}; of those used by >= {args.min_future} later games: "
          f"{is_target.sum():,} ({is_target.mean():.3%})")

    C_all = coh.score(T)
    n_top = int(len(T) * args.top)
    top = np.argpartition(-C_all, n_top)[:n_top]
    rec = is_target[top].sum() / is_target.sum()
    report["targets"] = int(is_target.sum())
    report["unseen_triples"] = int(len(T))
    report["beta0_all_unseen"] = {"top_fraction": args.top, "recall": round(float(rec), 4),
                                  "lift_over_chance": round(float(rec / args.top), 2)}
    print(f"beta=0, all unseen triples: top {args.top:.1%} by coherence holds {rec:.1%} of targets "
          f"({rec / args.top:.1f}x chance)")

    # beta sweep needs availability, so use a uniform sample of the unseen pool
    samp = rng.choice(len(T), min(args.pool_sample, len(T)), replace=False)
    Ts, ys = T[samp], is_target[samp]
    scorer = Scorer(coh, ava, 0.0).calibrate(random_faceted_sets(corpus, facets[:3], 20_000, rng))
    zc, zu = scorer.z(coh.score(Ts), ava.score(Ts))
    n_top = int(len(Ts) * args.top)
    report["beta_sweep_sample"] = {"sample": int(len(Ts)), "targets_in_sample": int(ys.sum()), "rows": []}
    print(f"beta sweep on {len(Ts):,} sampled unseen triples ({ys.sum()} targets):")
    for beta in [0.0, 0.2, 0.4, 0.5, 0.6, 0.7]:
        F = (1 - beta) * zc + beta * zu
        top = np.argpartition(-F, n_top)[:n_top]
        rec = ys[top].sum() / max(ys.sum(), 1)
        row = {"beta": beta, "recall": round(float(rec), 4), "lift": round(float(rec / args.top), 2),
               "mean_zU_of_top": round(float(zu[top].mean()), 2)}
        report["beta_sweep_sample"]["rows"].append(row)
        print(f"  beta={beta:.1f}  recall@{args.top:.0%}={rec:.1%}  lift={rec / args.top:4.1f}x  "
              f"mean z(U) of top={zu[top].mean():+.2f}")

    examples = [" + ".join(corpus.vocab[x] for x in T[t]) for t in np.flatnonzero(is_target)[np.argsort(-C_all[is_target])][:15]]
    report["top_recovered_examples"] = examples
    print("highest-coherence future combinations (unseen before cutoff):")
    for e in examples:
        print("  ", e)

    with open(out_path(EVAL, "validation.json" if args.atoms == "tags" else "validation_llm.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)


if __name__ == "__main__":
    main()
