"""Sample coherent-but-unavailable game ideas, one atom per facet.

    python sample.py --beta 0.5 --k 30
    python sample.py --beta 0.3 --facets genre mechanic setting narrative tone aesthetic structure

Anchored: fix one or more atoms and search only the other slots. z-scores are then measured against random
sets that contain the same anchors, so "coherent" and "unavailable" mean "for an idea built on this anchor".

    python sample.py --anchor "Roguelike Deckbuilder" --beta 0.4 --k 15
    python sample.py --anchor Fishing Cozy --k 15
    python sample.py --atoms llm --facets genre mechanic premise mood ambience --anchor "Colony Sim"

Outside premises (outside.py): subjects from outside games, bridged in by a language model. "only" puts one in
every idea's premise slot; "mixed" lets them compete with the game premises.

    python sample.py --atoms llm --facets genre mechanic premise mood ambience --outside only

Every idea lists its nearest games with their Steam numbers (in anchored mode, only games that have the anchors),
and its ingredients: for each other Steam-tag atom, how games with the base (the anchors, or else the genre) and
that atom have sold, flops included. See market.py for what the numbers mean.
"""

import argparse
import json
import re

import numpy as np

from alien import (DEFAULT_IDEA_FACETS, Availability, Coherence, Scorer, exact_matches, find_atom,
                   get_corpus, local_search, nearest_game_ids, random_faceted_sets, select_diverse)
from market import HIT_REVIEWS, fmt_money, game_card, ingredients, load_market, neighbourhood
from paths import IDEAS, out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--beta", type=float, default=0.5, help="0 = most coherent, 1 = most alien")
    ap.add_argument("--k", type=int, default=30, help="ideas to keep")
    ap.add_argument("--seeds", type=int, default=600)
    ap.add_argument("--atoms", choices=["tags", "llm"], default="tags",
                    help="tags: Steam tags only, all games. llm: plus story/mood/ambience atoms, trial games only")
    ap.add_argument("--anchor", nargs="+", default=[],
                    help="atoms every idea must contain (name or unique part of one); their facets are added if missing")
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
    ap.add_argument("--near", type=int, default=5, help="nearest games to list per idea")
    ap.add_argument("--no-market", action="store_true", help="skip the Steam market numbers")
    ap.add_argument("--outside", choices=["only", "mixed"], default=None,
                    help="add the premises from outside games (needs --atoms llm and a premise facet)")
    ap.add_argument("--outside-file", default=None, help="default: data/outside_premises.json")
    ap.add_argument("--llm", default="claude-haiku-5-5", help="model that bridges the outside premises")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.facets is None:
        from llm_atoms import STORY_IDEA_FACETS
        args.facets = STORY_IDEA_FACETS if args.atoms == "llm" else DEFAULT_IDEA_FACETS
    facets = list(args.facets)

    corpus = get_corpus(args.atoms)
    fixed = {}
    for name in args.anchor:
        a = find_atom(corpus, name)
        f = str(corpus.facet_of[a])
        if f not in facets:
            facets.append(f)
        slot = facets.index(f)
        if slot in fixed:
            raise SystemExit(f"Two anchors in facet {f!r}: {corpus.vocab[fixed[slot]]} and {corpus.vocab[a]}. "
                             "Ideas take one atom per facet.")
        fixed[slot] = a
    free = [s for s in range(len(facets)) if s not in fixed]
    if not free:
        raise SystemExit("Every facet is anchored: nothing left to sample.")

    # the trial set is small, so let developers with 2 games count as a repertoire
    coh, ava = Coherence(corpus.X), Availability(corpus, min_games=2 if args.atoms == "llm" else 3)
    outside_info = {}
    if args.outside:
        if args.atoms != "llm" or "premise" not in facets:
            raise SystemExit("--outside needs --atoms llm and a premise facet.")
        from bridge import Picker
        from outside import SUBJECTS, extend, load_subjects
        picker = Picker(None, args.llm)
        corpus, outside_info = extend(corpus, coh, ava, load_subjects(args.outside_file or SUBJECTS), picker,
                                      facet="outside" if args.outside == "only" else "premise")
        if args.outside == "only":
            facets[facets.index("premise")] = "outside"
        print(f"{len(outside_info)} outside premises bridged ({picker.calls} new model calls)")
    rng = np.random.default_rng(args.seed)
    scorer = Scorer(coh, ava, args.beta, args.floor_c, args.floor_u)
    scorer.calibrate(random_faceted_sets(corpus, facets, 20_000, rng, for_ideas=True, fixed=fixed))

    S = local_search(scorer, corpus, facets, n_seeds=args.seeds, seed=args.seed, fixed=fixed)
    S = np.unique(S, axis=0)
    F, zc, zu = scorer.score(S)
    ok = (zc >= args.floor_c) & (zu >= args.floor_u)
    S, F, zc, zu = S[ok], F[ok], zc[ok], zu[ok]
    # anchors are in every idea: overlap and reuse are judged on the free slots only
    chosen, reserve = select_diverse(S[:, free], F, k=args.k, reuse_penalty=args.reuse_penalty,
                                     max_shared=min(2, len(free) - 1))

    market = None if args.no_market else load_market()
    reviews = None
    if market is not None:
        reviews = market.by_appid(corpus.ids.astype(int)).reviews.fillna(0).to_numpy()
    # base of the market view: the anchors, or else the idea's genre
    base_slots = sorted(fixed) or [s for s, f in enumerate(facets) if f == "genre"]
    # in anchored mode, nearest games are competitors: games that have every anchor
    pool = corpus.X[:, list(fixed.values())].all(1) if fixed else np.ones(len(corpus.ids), dtype=bool)
    if pool.sum() < args.near:
        pool[:] = True
    pool_idx = np.flatnonzero(pool)

    def describe(rank, i):
        atoms = S[i].tolist()
        near = pool_idx[nearest_game_ids(corpus.subset(pool), atoms, args.near,
                                         tiebreak=None if reviews is None else reviews[pool])]
        names = {("premise" if f == "outside" else f): corpus.vocab[a] for f, a in zip(facets, atoms)}
        idea = {
            "rank": rank,
            "atoms": names,
            "F": round(float(F[i]), 3),
            "z_coherence": round(float(zc[i]), 3),
            "z_unavailability": round(float(zu[i]), 3),
            "games_with_all_atoms": exact_matches(corpus, atoms),
            "nearest_games": [{"name": str(corpus.names[g]), "shared_atoms": int(corpus.X[g, atoms].sum()),
                               **(game_card(market, corpus.ids[g]) if market is not None else {})} for g in near],
            "nearest_developers": ava.nearest_devs(atoms),
        }
        if names.get("premise") in outside_info:
            idea["outside_premise"] = {"name": names["premise"], **outside_info[names["premise"]]}
        if market is not None:
            base = [corpus.vocab[atoms[s]] for s in base_slots]
            idea["market_base"] = base
            idea["ingredients"] = ingredients(market, base, [corpus.vocab[a] for a in atoms])
        return idea

    ideas = [describe(r, i) for r, i in enumerate(chosen, 1)]
    # runners-up that are not near-duplicates of a chosen idea: nothing good is silently dropped
    reserve = [describe(r, i) for r, i in enumerate(reserve[:args.reserve], len(ideas) + 1)]

    anchors = [corpus.vocab[a] for a in fixed.values()]
    if args.out:
        out = args.out
    elif anchors:
        slug = re.sub(r"[^a-z0-9]+", "-", "_".join(anchors).lower()).strip("-")
        out = out_path(IDEAS, f"ideas_{'llm_' if args.atoms == 'llm' else ''}anchor_{slug}_beta{args.beta:.1f}.json")
    else:
        out = out_path(IDEAS, f"ideas_{'llm_' if args.atoms == 'llm' else ''}{'outside-' + args.outside + '_' if args.outside else ''}beta{args.beta:.1f}.json")
    anchor_market = neighbourhood(market, anchors) if (market is not None and anchors) else None
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"beta": args.beta, "atoms": args.atoms, "outside": args.outside,
                   "facets": ["premise" if f == "outside" else f for f in facets], "anchors": anchors,
                   "anchor_market": anchor_market, "reuse_penalty": args.reuse_penalty,
                   "ideas": ideas, "reserve": reserve}, f, indent=2, ensure_ascii=False)

    print(f"{len(S)} distinct candidates, kept {len(ideas)} (+{len(reserve)} in reserve) -> {out}")
    if anchor_market:
        print("anchor market: " + market_line(anchor_market))
    for idea in ideas:
        print(f"\n{idea['rank']:>2}. zC={idea['z_coherence']:+.2f} zU={idea['z_unavailability']:+.2f}  "
              + " | ".join(v for f, v in idea["atoms"].items() if v not in anchors))
        if market is not None:
            print("    near: " + "; ".join(
                f"{g['name']} ({g['shared_atoms']}/{len(facets)}, {g.get('year', '?')}, {g.get('reviews', 0):,} rev)"
                for g in idea["nearest_games"][:3]))
            if idea["ingredients"]:
                print(f"    with {' + '.join(idea['market_base'])}: " + "; ".join(
                    f"{x['atom']} {x['games']} games/{x['recent']} recent/{x['recent_hits']} hits"
                    for x in idea["ingredients"]))


def market_line(nb):
    r = nb["recent"]
    if not r.get("games"):
        return f"{nb['games_all_time']} games ever, none recent"
    if r["games"] < 10:
        return f"{nb['games_all_time']} games ever, {r['games']} recent: too few to judge"
    return (f"{nb['games_all_time']} games ever, {nb['games_recent']} recent (trend {nb['trend']}); recent: "
            f"median {r['median_reviews']} rev, hits (>= {HIT_REVIEWS} rev) {r['hit_rate']:.0%}, flops {r['flop_rate']:.0%}, "
            f"median gross {fmt_money(r['median_gross_usd'])}")


if __name__ == "__main__":
    main()
