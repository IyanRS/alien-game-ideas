"""Sample coherent-but-unavailable game ideas, one atom per facet.

    python sample.py --beta 0.5 --k 30
    python sample.py --beta 0.3 --facets genre mechanic setting narrative tone aesthetic structure
"""

import argparse
import json

import numpy as np

from paths import IDEAS, out_path

from alien import (DEFAULT_IDEA_FACETS, Availability, Coherence, Scorer, exact_matches,
                   get_corpus, local_search, nearest_games, random_faceted_sets, select_diverse)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--beta", type=float, default=0.5, help="0 = most coherent, 1 = most alien")
    ap.add_argument("--k", type=int, default=30, help="ideas to keep")
    ap.add_argument("--seeds", type=int, default=600)
    ap.add_argument("--atoms", choices=["tags", "llm"], default="tags",
                    help="tags: Steam tags only, all games. llm: plus story/mood/ambience atoms, trial games only")
    ap.add_argument("--reuse-penalty", type=float, default=0.1,
                    help="F cost per earlier use of each atom when selecting (0 = no reuse limit but the backstop)")
    ap.add_argument("--reserve", type=int, default=50, help="runners-up to save alongside the ideas")
    ap.add_argument("--facets", nargs="+", default=None,
                    help="default: genre mechanic setting narrative tone aesthetic (tags), "
                         "genre mechanic place premise theme mood ambience (llm)")
    ap.add_argument("--floor-c", type=float, default=1.0,
                    help="coherence z-score an idea should not fall below (soft during search, hard at the end)")
    ap.add_argument("--floor-u", type=float, default=1.0,
                    help="unavailability z-score an idea should not fall below")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.facets is None:
        from llm_atoms import STORY_IDEA_FACETS
        args.facets = STORY_IDEA_FACETS if args.atoms == "llm" else DEFAULT_IDEA_FACETS

    corpus = get_corpus(args.atoms)
    # the trial set is small, so let developers with 2 games count as a repertoire
    coh, ava = Coherence(corpus.X), Availability(corpus, min_games=2 if args.atoms == "llm" else 3)
    rng = np.random.default_rng(args.seed)
    scorer = Scorer(coh, ava, args.beta, args.floor_c, args.floor_u)
    scorer.calibrate(random_faceted_sets(corpus, args.facets, 20_000, rng, for_ideas=True))

    S = local_search(scorer, corpus, args.facets, n_seeds=args.seeds, seed=args.seed)
    S = np.unique(S, axis=0)
    F, zc, zu = scorer.score(S)
    ok = (zc >= args.floor_c) & (zu >= args.floor_u)
    S, F, zc, zu = S[ok], F[ok], zc[ok], zu[ok]
    chosen, reserve = select_diverse(S, F, k=args.k, reuse_penalty=args.reuse_penalty)

    def describe(rank, i):
        atoms = S[i].tolist()
        return {
            "rank": rank,
            "atoms": {f: corpus.vocab[a] for f, a in zip(args.facets, atoms)},
            "F": round(float(F[i]), 3),
            "z_coherence": round(float(zc[i]), 3),
            "z_unavailability": round(float(zu[i]), 3),
            "games_with_all_atoms": exact_matches(corpus, atoms),
            "nearest_games": [{"name": n, "shared_atoms": s} for n, s in nearest_games(corpus, atoms)],
            "nearest_developers": ava.nearest_devs(atoms),
        }

    ideas = [describe(r, i) for r, i in enumerate(chosen, 1)]
    # runners-up that are not near-duplicates of a chosen idea: nothing good is silently dropped
    reserve = [describe(r, i) for r, i in enumerate(reserve[:args.reserve], len(ideas) + 1)]

    out = args.out or out_path(IDEAS, f"ideas_{'llm_' if args.atoms == 'llm' else ''}beta{args.beta:.1f}.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"beta": args.beta, "atoms": args.atoms, "facets": args.facets,
                   "reuse_penalty": args.reuse_penalty, "ideas": ideas, "reserve": reserve}, f, indent=2, ensure_ascii=False)

    print(f"{len(S)} distinct candidates, kept {len(ideas)} (+{len(reserve)} in reserve) -> {out}")
    for idea in ideas:
        near = ", ".join(f"{g['name']} ({g['shared_atoms']})" for g in idea["nearest_games"][:2])
        print(f"{idea['rank']:>2}. zC={idea['z_coherence']:+.2f} zU={idea['z_unavailability']:+.2f}  "
              + " | ".join(idea["atoms"].values()) + f"   near: {near}")


if __name__ == "__main__":
    main()
