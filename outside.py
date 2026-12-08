"""Premises from outside games, bridged into the sampler.

An outside subject (bell-ringing, khipu, a sleep clinic) has no games, so the coherence model has no data for it
and the availability model would call it maximally unexplored. The bridge (bridge.py, best with Claude Haiku)
gives it both from the game premises it would play like:

  1. A language model picks up to 5 game premises whose games would play most like one built on the subject
     (`llm`), and up to 5 genres or mechanics that would turn the subject into play (`llm-form`); the second
     list is mapped to the 5 game premises that go best with those genres and mechanics.
  2. Coherence row: the average of the two predictions (`llm+llm-form`, the best bridge in the hold-out test:
     about half of the reachable signal with the 8 closest siblings hidden).
  3. Frequency term and availability: inherited the same way, as the weighted mean over those siblings. So an
     outside premise is exactly as available as the game premises it stands in for, and gets no novelty bonus
     for having no games. Its novelty has to come from what it is, which is what a reader sees.

The subjects live in data/outside_premises.json (name, one-sentence definition, rough source).
"""

import json
from pathlib import Path

import numpy as np

from alien import Corpus

ROOT = Path(__file__).parent
SUBJECTS = ROOT / "data" / "outside_premises.json"


def load_subjects(path=SUBJECTS):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def bridge_subjects(corpus, coh, subjects, picker, n_form_siblings=5):
    """-> list of (weights over atoms, info dict) per subject: the premise siblings it inherits from."""
    from bridge import FORM, FORM_PROMPT, atom_descriptions

    desc = atom_descriptions(corpus)
    premises = corpus.atoms_in("premise", for_ideas=True)
    form_ids = np.concatenate([corpus.atoms_in(f, for_ideas=True) for f in FORM])
    targets = [f"{s['name']}: {s['definition']}" for s in subjects]
    picks = picker.pick_many([("premise", t, [desc[p] for p in premises]) for t in targets])
    fpicks = picker.pick_many([("premise", t, [desc[a] for a in form_ids], FORM_PROMPT) for t in targets])
    picker.save()

    out = []
    for s, p, fp in zip(subjects, picks, fpicks):
        w = np.zeros(len(corpus.vocab), dtype=np.float64)
        parts = []
        if p:
            parts.append(premises[p])
        if fp:   # the premises whose coherence with the picked genres and mechanics is highest
            prof = coh.P[np.ix_(premises, form_ids[fp])].mean(1)
            parts.append(premises[np.argsort(-prof)[:n_form_siblings]])
        for ids in parts:
            w[ids] += 1.0 / (len(ids) * len(parts))
        out.append((w, {"plays_like": [corpus.vocab[a] for a in premises[p]] if p else [],
                        "genres_mechanics": [corpus.vocab[a] for a in form_ids[fp]] if fp else [],
                        "form_siblings": [corpus.vocab[a] for a in parts[-1]] if fp else []}))
    return out


def extend(corpus, coh, ava, subjects, picker, facet="outside"):
    """Add the subjects as atoms of `facet` with bridged coherence and inherited availability.

    facet="outside": they get a slot of their own (put "outside" in place of "premise" in the facet list to make
    every idea use one). facet="premise": they compete with the game premises in the premise slot.
    Mutates coh and ava; returns (new corpus, info per subject). Subjects the model gave no picks are dropped."""
    bridged = bridge_subjects(corpus, coh, subjects, picker)
    keep = [(s, w, info) for s, (w, info) in zip(subjects, bridged) if w.sum() > 0]
    W = np.array([w for _, w, _ in keep], dtype=np.float32)           # (O, V) weights over game atoms
    V, O = len(corpus.vocab), len(keep)

    # A mean over ~10 siblings is smoother than any real premise: its worst pairs are milder (higher coherence)
    # and no developer leans toward it as hard (higher unavailability), so in mixed mode the sampler took
    # outside premises 18 times out of 20 for that alone. Restore the spread: keep each prediction's direction
    # away from the average premise, scaled to the spread real premises have around it.
    prem = corpus.atoms_in("premise", for_ideas=True)

    def matched(pred, real, axis):
        mean = real.mean(axis=axis, keepdims=True)
        return mean + (pred - mean) * ((real - mean).std() / (pred - mean).std())

    P = np.zeros((V + O, V + O), dtype=np.float32)
    P[:V, :V] = coh.P
    rows = matched(W @ coh.P, coh.P[prem], axis=0)                    # siblings' rows, (O, V)
    rows[:, prem] = (W @ coh.P)[:, prem]     # premise-premise cells are never used (one premise per idea)
    P[V:, :V] = rows
    P[:V, V:] = rows.T
    coh.P = P                       # outside-to-outside pairs stay 0: one premise per idea, they never meet
    coh.logp = np.concatenate([coh.logp, W @ coh.logp]).astype(np.float32)
    ava.L = np.concatenate([ava.L, matched(ava.L @ W.T, ava.L[:, prem], axis=1)], axis=1).astype(np.float32)

    names = [s["name"] for s, _, _ in keep]
    new = Corpus(corpus.ids, corpus.names, corpus.dates, corpus.devs, corpus.blurbs, corpus.atom_lists,
                 np.concatenate([corpus.X, np.zeros((len(corpus.X), O), dtype=bool)], axis=1),
                 list(corpus.vocab) + names,
                 np.concatenate([corpus.facet_of, np.array([facet] * O)]).astype(str))
    info = {s["name"]: {"definition": s["definition"], "source": s.get("source"), **i} for s, _, i in keep}
    dropped = [s["name"] for s in subjects if s["name"] not in info]
    if dropped:
        print(f"no picks for {len(dropped)} subjects, left out: {', '.join(dropped)}")
    return new, info
