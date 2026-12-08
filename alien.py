"""Alien-space sampler for game ideas.

An adaptation of "The Alien Space of Science" (arXiv 2603.01092) to games:

  atoms         Steam user tags, sorted into design facets (facets.py)
  coherence C   which atom combinations real games make sense of
                (smoothed PMI with a low-rank prior, so unseen pairs still get a score)
  availability  how close the nearest existing developers' repertoires are
                to a combination; U = -availability
  score         F = (1 - beta) * z(C) + beta * z(U)
"""

from __future__ import annotations

import pickle
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

from facets import DEFAULT_IDEA_FACETS, UMBRELLA, tag_to_facet

ROOT = Path(__file__).parent
CSV = ROOT / "data" / "games.csv"
CACHE = ROOT / "data" / "corpus.pkl"


# --------------------------------------------------------------------------- corpus

@dataclass
class Corpus:
    ids: np.ndarray            # (G,) Steam AppIDs
    names: np.ndarray          # (G,) game names
    dates: pd.Series           # (G,) release dates
    devs: list                 # (G,) list of developer names
    blurbs: np.ndarray         # (G,) short text (start of "About the game")
    atom_lists: list           # (G,) list of atom ids in Steam's tag order
    X: np.ndarray              # (G, V) bool, game has atom
    vocab: list                # (V,) tag names
    facet_of: np.ndarray       # (V,) facet name of each atom

    def subset(self, mask) -> "Corpus":
        idx = np.flatnonzero(mask)
        return Corpus(
            self.ids[idx], self.names[idx], self.dates.iloc[idx].reset_index(drop=True),
            [self.devs[i] for i in idx], self.blurbs[idx],
            [self.atom_lists[i] for i in idx], self.X[idx], self.vocab, self.facet_of,
        )

    def atoms_in(self, facet, for_ideas=False):
        ids = np.flatnonzero(self.facet_of == facet)
        if for_ideas:
            ids = np.array([i for i in ids if self.vocab[i] not in UMBRELLA])
        return ids


def _split(s):
    if not isinstance(s, str) or not s:
        return []
    return [x.strip() for x in s.split(",") if x.strip()]


def load_corpus(min_reviews=20, min_atom_games=25) -> Corpus:
    """Games with at least `min_reviews` Steam reviews and at least one atom."""
    key = ("v2", min_reviews, min_atom_games)
    if CACHE.exists():
        with open(CACHE, "rb") as f:
            c = pickle.load(f)
        if c.get("key") == key:
            return c["corpus"]

    cols = ["AppID", "Name", "Release date", "Developers", "Tags", "Positive", "Negative", "About the game"]
    df = pd.read_csv(CSV, usecols=cols, low_memory=False)
    df["nrev"] = df.Positive.fillna(0) + df.Negative.fillna(0)
    df = df[(df.nrev >= min_reviews) & df.Tags.notna()].reset_index(drop=True)
    df["date"] = pd.to_datetime(df["Release date"], errors="coerce", format="mixed")
    df = df[df.date.notna()].reset_index(drop=True)

    t2f = tag_to_facet()
    tag_lists = [[t for t in _split(s) if t in t2f] for s in df.Tags]
    counts = pd.Series([t for ts in tag_lists for t in ts]).value_counts()
    vocab = sorted(t for t, n in counts.items() if n >= min_atom_games)
    index = {t: i for i, t in enumerate(vocab)}
    atom_lists = [[index[t] for t in ts if t in index] for ts in tag_lists]
    keep = np.array([len(a) > 0 for a in atom_lists])

    X = np.zeros((len(df), len(vocab)), dtype=bool)
    for g, atoms in enumerate(atom_lists):
        X[g, atoms] = True

    blurbs = df["About the game"].fillna("").str.replace(r"\s+", " ", regex=True).str[:300].to_numpy()
    corpus = Corpus(
        df.AppID.to_numpy(), df.Name.astype(str).to_numpy(), df.date, [_split(s) for s in df.Developers], blurbs,
        atom_lists, X, vocab, np.array([t2f[t] for t in vocab]),
    ).subset(keep)
    with open(CACHE, "wb") as f:
        pickle.dump({"key": key, "corpus": corpus}, f)
    return corpus


LLM_DIR = ROOT / "data" / "llm"


def load_llm_corpus(min_atom_games=10) -> Corpus:
    """Games tagged by llm_atoms.py, with the LLM atoms (story, mood, ambience...)
    added next to their Steam-tag atoms. Only those games are kept."""
    import json

    base = load_corpus()
    tagged = {}
    with open(LLM_DIR / "game_atoms.jsonl", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            tagged[int(row["appid"])] = row["atoms"]          # {facet: [atom name, ...]}
    c = base.subset(np.isin(base.ids, list(tagged)))

    pairs = [[(f, a) for f, names in tagged[int(g)].items() for a in names] for g in c.ids]
    counts = pd.Series([p for ps in pairs for p in ps]).value_counts()
    new = sorted(p for p, n in counts.items() if n >= min_atom_games)
    taken = set(c.vocab)
    names = [a if a not in taken else f"{a} ({f})" for f, a in new]
    index = {p: len(c.vocab) + i for i, p in enumerate(new)}

    X = np.zeros((len(c.ids), len(c.vocab) + len(new)), dtype=bool)
    X[:, : len(c.vocab)] = c.X
    atom_lists = []
    for g, ps in enumerate(pairs):
        extra = [index[p] for p in ps if p in index]
        X[g, extra] = True
        atom_lists.append(c.atom_lists[g] + extra)
    facet_of = np.concatenate([c.facet_of, np.array([f for f, _ in new], dtype=object)])
    return Corpus(c.ids, c.names, c.dates, c.devs, c.blurbs, atom_lists, X,
                  list(c.vocab) + names, facet_of.astype(str))


def get_corpus(atoms="tags") -> Corpus:
    return load_llm_corpus() if atoms == "llm" else load_corpus()


# --------------------------------------------------------------------------- coherence

class Coherence:
    """Pairwise log-linear model of which atoms go together.

    pair score: smoothed PMI, shrunk toward a rank-k reconstruction when the
                pair's expected count is small (the reconstruction is fit on
                evidence-weighted PMI, so rare atoms don't get noisy priors)
    set score:  w_freq * mean log p(atom)  +  mean(pairs) + w_min * min(pairs)
                The first term plays the role of the marginal in the paper's
                set likelihood: a set made of tags almost nobody uses is less
                plausible as a real game, however well its pairs fit.
    """

    def __init__(self, X, rank=32, shrink=5.0, w_min=0.5, w_freq=0.5):
        X = X.astype(np.float32)
        N = X.shape[0]
        n = X.sum(0)
        M = X.T @ X                                   # co-occurrence counts
        E = np.outer(n, n) / N                        # expected counts if independent
        pmi = np.log((M + 1.0) / (E + 1.0))
        np.fill_diagonal(pmi, 0.0)
        trust = E / (E + shrink)
        w, V = np.linalg.eigh(trust * pmi)            # low-rank prior from reliable cells
        top = np.argsort(-np.abs(w))[:rank]
        prior = (V[:, top] * w[top]) @ V[:, top].T if rank else np.zeros_like(pmi)
        self.P = (trust * pmi + (1 - trust) * prior).astype(np.float32)
        np.fill_diagonal(self.P, 0.0)
        self.logp = np.log((n + 0.5) / (N + 1.0)).astype(np.float32)
        self.w_min, self.w_freq = w_min, w_freq

    def score(self, S):
        """S: (B, k) int array of atom ids -> (B,) coherence."""
        S = np.asarray(S)
        i, j = np.triu_indices(S.shape[1], 1)
        pairs = self.P[S[:, i], S[:, j]]
        return self.w_freq * self.logp[S].mean(1) + pairs.mean(1) + self.w_min * pairs.min(1)


# --------------------------------------------------------------------------- availability

class Availability:
    """Each developer with >= min_games games is a repertoire: a smoothed rate at
    which they use each atom. A developer's closeness to a set is the mean log
    lift of its atoms (their rate / the corpus rate), so a combination is not
    "unavailable" merely because its tags are rare: it is unavailable when no
    single repertoire leans toward all of it. Availability = median closeness
    of the top_m closest developers (as in the paper). U = -availability."""

    def __init__(self, corpus: Corpus, min_games=3, alpha=3.0, top_m=10):
        by_dev = {}
        for g, devs in enumerate(corpus.devs):
            for d in devs:
                by_dev.setdefault(d, []).append(g)
        self.dev_names = [d for d, gs in by_dev.items() if len(gs) >= min_games]
        X = corpus.X.astype(np.float32)
        p = (X.sum(0) + 0.5) / (len(X) + 1.0)   # smoothed: an atom absent from this subset must not give log(0)
        L = np.empty((len(self.dev_names), X.shape[1]), dtype=np.float32)
        for r, d in enumerate(self.dev_names):
            gs = by_dev[d]
            L[r] = np.log((X[gs].sum(0) + alpha * p) / (len(gs) + alpha)) - np.log(p)
        self.L = L
        self.top_m = top_m

    def closeness(self, S):
        """(B, k) -> (D, B) per-developer closeness."""
        S = np.asarray(S)
        return self.L[:, S].mean(2)

    def _availability_from_close(self, close):
        m = self.top_m
        top = -np.partition(-close, m - 1, axis=0)[:m]
        return np.median(top, axis=0)

    def score(self, S, chunk=4000):
        """(B, k) -> (B,) unavailability U."""
        S = np.asarray(S)
        out = np.empty(len(S), dtype=np.float32)
        for a in range(0, len(S), chunk):
            out[a:a + chunk] = -self._availability_from_close(self.closeness(S[a:a + chunk]))
        return out

    def nearest_devs(self, atoms, n=3):
        c = self.closeness(np.asarray([atoms]))[:, 0]
        return [self.dev_names[i] for i in np.argsort(-c)[:n]]


# --------------------------------------------------------------------------- scoring + search

@dataclass
class Scorer:
    coh: Coherence
    ava: Availability
    beta: float
    floor_c: float = -np.inf   # soft floors on z-scores: falling below costs 2 per unit
    floor_u: float = -np.inf
    mu: np.ndarray = field(default=None)
    sd: np.ndarray = field(default=None)

    def calibrate(self, S_ref):
        """z-normalise C and U against a reference sample of random sets."""
        C, U = self.coh.score(S_ref), self.ava.score(S_ref)
        self.mu = np.array([C.mean(), U.mean()])
        self.sd = np.array([C.std(), U.std()])
        return self

    def z(self, C, U):
        return (C - self.mu[0]) / self.sd[0], (U - self.mu[1]) / self.sd[1]

    def score(self, S):
        zc, zu = self.z(self.coh.score(S), self.ava.score(S))
        F = (1 - self.beta) * zc + self.beta * zu
        F = F - 2 * (np.maximum(self.floor_c - zc, 0) + np.maximum(self.floor_u - zu, 0))
        return F, zc, zu


def random_faceted_sets(corpus, facets, n, rng, for_ideas=False, fixed=None):
    """fixed: {slot: atom id} kept in every set (anchored sampling)."""
    fixed = fixed or {}
    groups = [corpus.atoms_in(f, for_ideas) for f in facets]
    return np.stack([np.full(n, fixed[s]) if s in fixed else rng.choice(g, n) for s, g in enumerate(groups)], axis=1)


def local_search(scorer: Scorer, corpus, facets, n_seeds=600, sweeps=4, temp=0.6, seed=0, fixed=None):
    """Start from random faceted sets; for each facet in turn, try every atom of
    that facet in its slot. Early sweeps sample from a softmax over F (keeps
    diversity), the last sweep is greedy. Slots in `fixed` ({slot: atom id}) never change."""
    fixed = fixed or {}
    rng = np.random.default_rng(seed)
    groups = [corpus.atoms_in(f, for_ideas=True) for f in facets]
    S = random_faceted_sets(corpus, facets, n_seeds, rng, for_ideas=True, fixed=fixed)
    for sweep in range(sweeps):
        greedy = sweep == sweeps - 1
        for slot in rng.permutation(len(facets)):
            if slot in fixed:
                continue
            g = groups[slot]
            for b in range(n_seeds):
                cand = np.repeat(S[b:b + 1], len(g), axis=0)
                cand[:, slot] = g
                F, _, _ = scorer.score(cand)
                if greedy:
                    pick = int(np.argmax(F))
                else:
                    p = np.exp((F - F.max()) / temp)
                    pick = int(rng.choice(len(g), p=p / p.sum()))
                S[b, slot] = g[pick]
    return S


def select_diverse(S, F, k=30, max_shared=2, reuse_penalty=0.1, max_atom_uses=6):
    """Greedy top-k with limits on overlap and a soft limit on atom reuse.

    Each step takes the candidate with the best F minus reuse_penalty times the number of earlier picks
    that already use each of its atoms. So a reused atom costs more the more it is used, and an exceptional
    idea can still use an atom a fourth or fifth time; max_atom_uses is only a backstop. Candidates sharing
    more than max_shared atoms with a chosen idea are near-duplicates and are always skipped.
    Returns (chosen, reserve): reserve is every other candidate that passes the overlap rule, best first."""
    S = np.asarray(S)
    alive = np.ones(len(S), dtype=bool)
    uses = np.zeros(S.max() + 1, dtype=np.int32)
    chosen = []
    while len(chosen) < k and alive.any():
        u = uses[S]
        adj = np.where(alive & (u.max(1) < max_atom_uses), F - reuse_penalty * u.sum(1), -np.inf)
        i = int(np.argmax(adj))
        if not np.isfinite(adj[i]):
            break
        chosen.append(i)
        alive[i] = False
        uses[S[i]] += 1
        shared = (S[:, :, None] == S[i][None, None, :]).any(2).sum(1)
        alive &= shared <= max_shared
    reserve = [int(j) for j in np.argsort(-F) if alive[j]]
    return chosen, reserve


def nearest_game_ids(corpus, atoms, n=3, tiebreak=None):
    """Indices of the games sharing the most atoms; ties go to the higher `tiebreak` (e.g. review count)."""
    overlap = corpus.X[:, atoms].sum(1).astype(np.float64)
    if tiebreak is not None:
        t = np.log1p(np.asarray(tiebreak, dtype=np.float64))
        overlap = overlap + 0.5 * t / (t.max() + 1e-9)
    return np.argsort(-overlap, kind="stable")[:n]


def nearest_games(corpus, atoms, n=3, tiebreak=None):
    return [(corpus.names[g], int(corpus.X[g, atoms].sum())) for g in nearest_game_ids(corpus, atoms, n, tiebreak)]


def find_atom(corpus, name):
    """Atom id from a name: exact (case-insensitive) match first, then a unique substring match."""
    low = [v.lower() for v in corpus.vocab]
    q = name.lower().strip()
    if q in low:
        return low.index(q)
    hits = [i for i, v in enumerate(low) if q in v]
    if len(hits) == 1:
        return hits[0]
    if not hits:
        raise SystemExit(f"No atom matches {name!r}. Facet lists are in facets.py and data/llm/vocab.json.")
    raise SystemExit(f"{name!r} matches several atoms: " + "; ".join(f"{corpus.vocab[i]} ({corpus.facet_of[i]})" for i in hits[:15]))


def exact_matches(corpus, atoms):
    return int(corpus.X[:, atoms].all(1).sum())


__all__ = [
    "Corpus", "load_corpus", "load_llm_corpus", "get_corpus", "Coherence", "Availability", "Scorer", "random_faceted_sets",
    "local_search", "select_diverse", "nearest_games", "nearest_game_ids", "find_atom", "exact_matches", "DEFAULT_IDEA_FACETS",
]
