"""Steam market numbers for atoms, ideas and their nearest games.

The sampler's corpus keeps only games with >= 20 reviews, which hides the flops. This table keeps every
released game with tags, so a neighbourhood's numbers include the games nobody bought.

Signals (all from the same Steam snapshot):
  reviews     positive + negative reviews: the usual proxy for sales (owners are roughly 20-60x reviews)
  gross       rough gross revenue: reviews x 30 x list price. Order of magnitude only
  peak_ccu    concurrent players when the snapshot was taken: is anyone still playing it?
  play_2w     average minutes played in the last two weeks, among owners

    python market.py atoms                  # per-atom table: supply, trend, typical sales, still played?
    python market.py atoms --facet genre --sort trend
"""

from __future__ import annotations

import argparse
import pickle
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from alien import CSV, ROOT, _split
from facets import tag_to_facet

CACHE = ROOT / "data" / "market.pkl"
BOXLEITER = 30            # owners per review; published estimates range from about 20 to 60
RECENT_YEARS = 3          # "recent" = released in the last 3 years of the snapshot
HIT_REVIEWS = 1000        # >= 1000 reviews: roughly 30k owners, a commercial success for an indie
FLOP_REVIEWS = 10         # < 10 reviews: roughly < 300 owners


@dataclass
class Market:
    df: pd.DataFrame       # one row per game: appid, name, date, year, reviews, price, gross, peak_ccu, play_2w
    tag_names: list        # (T,) facet-mapped Steam tags
    X: np.ndarray          # (G, T) bool, game has tag
    now: pd.Timestamp      # newest release date in the snapshot

    @property
    def recent(self):
        return (self.df.date > self.now - pd.DateOffset(years=RECENT_YEARS)).to_numpy()

    def cols(self, names):
        index = {t: i for i, t in enumerate(self.tag_names)}
        return [index[t] for t in names if t in index]

    def has(self, names):
        """(G,) bool: game carries every tag in `names`."""
        return self.X[:, self.cols(names)].all(1)

    def by_appid(self, appids):
        return self.df.set_index("appid").reindex(appids)


def load_market() -> Market:
    if CACHE.exists():
        with open(CACHE, "rb") as f:
            c = pickle.load(f)
        if c.get("key") == "v2":
            return Market(c["df"], c["tag_names"], c["X"], c["now"])
    cols = ["AppID", "Name", "Release date", "Price", "Initial price", "Positive", "Negative", "Peak CCU",
            "Average playtime two weeks", "Tags"]
    df = pd.read_csv(CSV, usecols=cols, low_memory=False)
    df["date"] = pd.to_datetime(df["Release date"], errors="coerce", format="mixed")
    df = df[df.date.notna() & df.Tags.notna()].reset_index(drop=True)
    t2f = tag_to_facet()
    tag_names = sorted(t2f)
    index = {t: i for i, t in enumerate(tag_names)}
    X = np.zeros((len(df), len(tag_names)), dtype=bool)
    for g, s in enumerate(df.Tags):
        X[g, [index[t] for t in _split(s) if t in index]] = True
    out = pd.DataFrame({
        "appid": df.AppID.astype(int),
        "name": df.Name.astype(str),
        "date": df.date,
        "year": df.date.dt.year,
        "reviews": (df.Positive.fillna(0) + df.Negative.fillna(0)).astype(int),
        "positive": df.Positive.fillna(0).astype(int),
        # list price: "Price" is the current one, often mid-sale
        "price": df["Initial price"].where(df["Initial price"] > 0, df.Price).fillna(0.0).astype(float),
        "peak_ccu": df["Peak CCU"].fillna(0).astype(int),
        "play_2w": df["Average playtime two weeks"].fillna(0).astype(int),
    })
    out["gross"] = out.reviews * BOXLEITER * out.price
    m = Market(out, tag_names, X, out.date.max())
    with open(CACHE, "wb") as f:
        pickle.dump({"key": "v2", "df": m.df, "tag_names": tag_names, "X": X, "now": m.now}, f)
    return m


# --------------------------------------------------------------------------- summaries

def _stats(df):
    """Numbers for one group of games (typically the recent releases of a neighbourhood)."""
    if len(df) == 0:
        return {"games": 0}
    return {
        "games": int(len(df)),
        "median_reviews": int(df.reviews.median()),
        "hit_rate": round(float((df.reviews >= HIT_REVIEWS).mean()), 3),
        "flop_rate": round(float((df.reviews < FLOP_REVIEWS).mean()), 3),
        "median_gross_usd": int(df.gross.median()),
        "still_played": round(float((df.peak_ccu > 0).mean()), 3),
    }


def neighbourhood(m: Market, tag_names, top=3):
    """Every Steam game with all the idea's Steam-tag atoms, flops included.

    supply:   how many such games, all-time and recent
    trend:    recent share of this neighbourhood / recent share of all games (> 1: growing)
    recent:   sales numbers for the recent releases (what a new game would compete with)
    top:      the best-selling recent games in it"""
    tag_names = [t for t in tag_names if t in set(m.tag_names)]
    if not tag_names:
        return None
    mask = m.has(tag_names)
    recent = m.recent
    base = recent.mean()
    n_all, n_recent = int(mask.sum()), int((mask & recent).sum())
    sub = m.df[mask & recent]
    best = sub.nlargest(top, "reviews")
    return {
        "atoms": tag_names,
        "games_all_time": n_all,
        "games_recent": n_recent,
        "trend": round(float(n_recent / n_all / base), 2) if n_all else None,
        "recent": _stats(sub),
        "top_recent": [{"name": r.name, "year": int(r.year), "reviews": int(r.reviews)} for r in best.itertuples()],
    }


def ingredients(m: Market, base, others):
    """For each atom in `others`: how games with `base` + that atom have done. Shows which parts of an idea are
    proven next to its anchor and which are untried, which is where the risk and the novelty are.
    Atoms that are not Steam tags (story, mood, ambience) are skipped."""
    base = [t for t in base if t in set(m.tag_names)]
    if not base:
        return []
    has_base, recent = m.has(base), m.recent
    out = []
    for t in others:
        if t not in set(m.tag_names) or t in base:
            continue
        mask = has_base & m.has([t])
        sub = m.df[mask & recent]
        out.append({"atom": t, "games": int(mask.sum()), "recent": int(len(sub)),
                    "recent_hits": int((sub.reviews >= HIT_REVIEWS).sum()),
                    "recent_median_reviews": int(sub.reviews.median()) if len(sub) else None})
    return out


def game_card(m: Market, appid):
    r = m.by_appid([int(appid)]).iloc[0]
    if pd.isna(r["name"]):
        return {}
    return {
        "year": int(r.year),
        "reviews": int(r.reviews),
        "positive": round(r.positive / r.reviews, 2) if r.reviews else None,
        "price": float(r.price),
        "gross_usd": int(r.gross),
        "peak_ccu": int(r.peak_ccu),
    }


def fmt_money(x):
    x = float(x)
    for unit, d in (("B", 1e9), ("M", 1e6), ("k", 1e3)):
        if abs(x) >= d:
            return f"${x / d:.1f}{unit}"
    return f"${x:.0f}"


# --------------------------------------------------------------------------- per-atom table

def atom_table(m: Market, min_games=25):
    """One row per Steam-tag atom. Everything is over recent releases unless the column says otherwise."""
    t2f = tag_to_facet()
    df, recent = m.df, m.recent
    base = recent.mean()
    tot_reviews_recent = df.reviews[recent].sum()
    tot_ccu = df.peak_ccu.sum()
    tot_reviews = df.reviews.sum()
    rows = []
    for tag, facet in t2f.items():
        mask = m.has([tag])
        if mask.sum() < min_games:
            continue
        sub = df[mask & recent]
        s = _stats(sub)
        rows.append({
            "atom": tag, "facet": facet,
            "games": int(mask.sum()), "recent": int((mask & recent).sum()),
            "trend": (mask & recent).sum() / mask.sum() / base,
            "median_reviews": s.get("median_reviews", 0),
            "hit_rate": s.get("hit_rate", 0.0),
            "flop_rate": s.get("flop_rate", 0.0),
            # share of recent reviews this atom's recent games got: where the sales go
            "sales_share": df.reviews[mask & recent].sum() / tot_reviews_recent,
            # current players per historic review, relative to all games: > 1 still played, < 1 fading
            "alive": (df.peak_ccu[mask].sum() / tot_ccu) / (df.reviews[mask].sum() / tot_reviews),
        })
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("atoms")
    a.add_argument("--facet", default=None)
    a.add_argument("--sort", default="hit_rate")
    a.add_argument("--n", type=int, default=40)
    a.add_argument("--csv", default=None, help="also write the full table here")
    args = ap.parse_args()

    m = load_market()
    print(f"{len(m.df):,} games with tags; snapshot ends {m.now.date()}; recent = last {RECENT_YEARS} years "
          f"({m.recent.sum():,} games)")
    t = atom_table(m)
    if args.csv:
        t.to_csv(args.csv, index=False)
    if args.facet:
        t = t[t.facet == args.facet]
    t = t.sort_values(args.sort, ascending=False).head(args.n)
    with pd.option_context("display.width", 200, "display.max_rows", 500):
        print(t.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
