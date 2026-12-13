# Alien game ideas

A prototype that applies [*The Alien Space of Science: Sampling Coherent but Cognitively Unavailable Research
Directions*](https://arxiv.org/abs/2603.01092) (Artiles et al., 2026) to video game ideas. It looks for
combinations of genre, mechanic, setting, story, tone and aesthetic that **make sense** (coherent) but that
**no existing developer is close to** (cognitively unavailable). Claude then turns each combination into a pitch.

This is a research experiment, not a product: the question is whether the paper's method finds game ideas
that plain LLM brainstorming doesn't.

## Findings at a glance

- **The coherence model predicts what gets made next.** Trained on Steam games released before 2023, its top 1%
  of never-before-seen combinations holds 21× chance of the combinations that later appeared in at least 3
  games, and 31× with Claude-extracted story atoms. The paper reports 36× on its own data.
- **The sampler covers more ground than plain Claude.** Over 100 pitches against 95 from plain Opus, it uses
  more distinct concepts on every facet, including the four it never steers (conflict: 38 vs 28 effective
  atoms). Plain Opus has a strong house style: 40 of its 95 pitches are about working an everyday job.
- **It wins on appeal, not on originality.** In blind head-to-head judging at β = 0.5, Opus and Sonnet
  prefer the sampler's pitches about 9 times in 10 for appeal but find plain Opus more original. Raising β
  doesn't close the gap: ideas no developer has built yet still read as mashups of familiar game parts.
- **Subjects from outside games buy originality at the cost of appeal.** Premises like a court interpreter or
  hired mourners, bridged into the sampler, beat the normal sampler on originality 0.85 of the time in Opus's
  head-to-head judging, but lose on appeal; plain Opus is still the most original, and the most repetitive as a slate.
- **LLM judges are not a stand-in for people.** They agree with each other (rank correlation 0.63–0.79)
  but not with human ratings (−0.09 to +0.27), and they can't see repetition across a set.

To see the output, start with [`pitches_llm5_prompt2.md`](results/pitches/pitches_llm5_prompt2.md)
(current sampler and prompt) and compare it with
[`pitches_baseline_batch100.md`](results/pitches/pitches_baseline_batch100.md) (plain Opus).

## Repository layout

| path | contents |
|---|---|
| `*.py` | the pipeline: `alien.py` (models), `sample.py`, `decode.py`, `validate.py`, evaluation scripts; `market.py` (Steam numbers), `bridge.py` / `outside.py` (atoms from outside games), `expand.py` (grow a concept brief) |
| `paths.py` | where every script writes by default (the `results/` folders below) |
| [`concepts/`](concepts) | developers' concept briefs for `expand.py` |
| [`results/ideas/`](results/ideas) | sampled atom sets with scores, nearest real games and developers |
| [`results/pitches/`](results/pitches) | Claude's pitches from the sampler and from the plain-Claude baselines |
| [`results/eval/`](results/eval) | validation, concept coverage, LLM-judge and bridge summaries, per-atom market table |
| [`results/review/`](results/review) | blind review sheets for human rating (English and Spanish) |
| [`results/concepts/`](results/concepts) | `expand.py` directions for a concept (the answer key is gitignored) |
| [`data/llm/`](data/llm) | extracted story atoms, vocabulary and API caches, so reruns don't pay again |

## Pipeline

| Step | Paper | Here |
|---|---|---|
| Corpus | ~16k LLM papers | 44k Steam games with ≥ 20 reviews ([FronkonGames/steam-games-dataset](https://huggingface.co/datasets/FronkonGames/steam-games-dataset), MIT) |
| Idea atoms | 273 LLM-extracted concept clusters | 376 Steam user tags, hand-sorted into 7 facets (`facets.py`) |
| Coherence C | 43M-parameter transformer, set log-likelihood | pairwise log-linear model: smoothed PMI + low-rank prior + tag frequency (`alien.Coherence`) |
| Availability | dual encoder over author repertoires | developer repertoires: smoothed per-tag lift; median of the 10 closest developers (`alien.Availability`) |
| Sampling | score all 3.4M triples | one atom per facet (6 by default); local search with soft floors on both scores, then diverse selection (`sample.py`) |
| Decoder | Claude turns atoms into an idea | `decode.py` (Claude Sonnet 5.5; Opus 5.5 for the batches before December 2026) |

Score: `F = (1 − β)·z(C) + β·z(U)`, with z-scores taken against random faceted sets.
β = 0 gives the most plausible combinations, β = 1 the most alien ones.

## Validation (`validate.py` → [`validation.json`](results/eval/validation.json))

Fit on games released before 2023 (32k), tested on 2023–2026 releases (11.6k).

- **Coherence vs real games:** later games' faceted tag sets outscore random sets with AUC 0.985, and outscore
  the same set with one atom swapped with AUC 0.72.
- **Predicting new combinations:** 7.1M tag triples had never appeared together before 2023, and 26.6k of them
  then appeared in at least 3 later games. The top 1% by coherence holds **21% of those** (21× chance).
  The paper reports 36× on its own data.
- **β trade-off** (recall in top 1%, on a 300k sample):

  | β | 0.0 | 0.2 | 0.4 | 0.5 | 0.6 | 0.7 |
  |---|---|---|---|---|---|---|
  | lift | 22.6× | 23.1× | 16.3× | 8.8× | 3.1× | 1.3× |

  A small availability weight slightly *improves* prediction of what gets made next. Above about β = 0.5 the
  sampler leaves the region the industry reached in 2023–26, which is the intended behavior for alien ideas.
  At that point it can't be validated this way any more; judging those ideas takes human review.

## Run

```
pip install -r requirements.txt
python validate.py
python sample.py --beta 0.5 --k 25          # -> results/ideas/ideas_beta0.5.json
python decode.py results/ideas/ideas_beta0.5.json   # -> results/pitches/pitches_beta0.5.md (needs credentials)
python decode.py results/ideas/ideas_beta0.5.json --dry-run
```

`data/games.csv` (526 MB) is not in the repo. Get it from the dataset above:

```
curl -L -o data/games.csv "https://huggingface.co/datasets/FronkonGames/steam-games-dataset/resolve/main/games.csv?download=true"
```

The first run builds `data/corpus.pkl`. The LLM atoms (`data/llm/`) are committed, so you don't need to pay to extract them again.

Useful knobs: `--beta`, `--floor-c` / `--floor-u` (minimum z-scores, default 1.0),
`--facets ... structure` (also choose perspective or multiplayer mode), and `UMBRELLA` in `facets.py`
(tags too vague to be atoms).

Decoder credentials: `ant auth login`, or set `ANTHROPIC_API_KEY`. The decoder enables the API's server-side
refusal fallback (`fallbacks="default"`), so a declined request is retried on another model (not for Haiku).
`--model` picks another decoder and `--out` another file name (a bare name goes in `results/pitches/`).

## Story, mood and ambience atoms (`llm_atoms.py`)

Steam tags are coarse for story and atmosphere, so Claude reads store descriptions and extracts richer atoms
in 7 new facets: **premise, conflict, theme, protagonist, place, mood, ambience**. As in the paper, it extracts
first, then clusters:

1. `select`: picks ~5k trial games by whole developers (each with ≥ 3 games), so availability still has
   repertoires to compare against. No API calls.
2. `estimate`: token and cost estimate. No API calls. About $2.60–4.60 for the 5k trial.
3. `propose`: Claude Haiku 5.5 writes free-text phrases per facet for 600 games.
4. `vocab`: Claude Opus 5.5 clusters each facet's phrases into 30–60 named atoms, saved to
   `data/llm/vocab.json`. **Read and edit it before tagging**: it's your design vocabulary.
5. `tag` / `collect`: Claude Haiku 5.5 tags every trial game with 0–3 atoms per facet, choosing only from the
   vocabulary (structured output, Batch API at half price, vocabulary prompt cached).

Then use the same tools with `--atoms llm`:

```
python validate.py --atoms llm               # held-out AUC and future-combination recovery on the trial set
python sample.py --atoms llm --beta 0.5      # ideas over genre, mechanic, place, premise, theme, mood, ambience
python decode.py results/ideas/ideas_llm_beta0.5.json
```

### Is it better than plain Claude?

```
python baseline.py --n 15 --mode independent     # same pitch format, no atoms
python blind.py results/pitches/pitches_llm_beta0.5.md results/pitches/pitches_baseline_independent.md --n 15
python coverage.py results/pitches/pitches_llm5_100.md results/pitches/pitches_baseline_batch100.md --n 95   # concept coverage
```

`blind.py` prints a diversity score per source (Vendi score and near-duplicate share, as in the paper) and
writes [`blind_review.md`](results/review/blind_review.md): the pitches shuffled, sources hidden, with a rating line under each. Rate them, then
run `python blind.py --score results/review/blind_review.md`.

### Trial results (5,008 games, December 2026)

Tagging gave about 2 atoms per facet per game from a 418-atom vocabulary, across 793 atoms once Steam tags
are included.

**Validation** ([`validation_llm.json`](results/eval/validation_llm.json), train before 2023, test 2023 on):
- Coherence AUC is 0.986 vs random sets and 0.714 vs one atom swapped.
- The top 1% of unseen combinations holds **31×** chance of the future triples. Steam tags on 44k games gave 21×.
- The β trade-off has the same shape as with tags. Lift is 37× at β=0, 12× at β=0.5, and about 1× at β=0.7.

**Diversity**, 15 pitches each (`blind.py`):

| source | Vendi | near-dup | mean cos |
|---|---|---|---|
| this sampler ([`pitches_llm_beta0.5.md`](results/pitches/pitches_llm_beta0.5.md)) | 14.7 | 0% | 0.052 |
| plain Opus, 15 independent calls | 13.6 | 13% | 0.115 |
| plain Opus, one call asking for 15 | 14.8 | 0% | 0.044 |

Independent calls mode-collapse: 6 of 15 were titled "Plain Hunt" and most were about bell-ringing.
Asking for 15 at once is as lexically diverse as the sampler, so text diversity can't tell them apart.
They differ in kind:
- The single call settles into one house style (quiet rural craft: "Furrow", "Glean", "Sower").
- The sampler covers genre space (fighters, musou, mahjong, battle royale, tactics). Each idea can be traced
  to the games and developers nearest to it.

**Fewer facets.** Same β=0.5, 20 ideas each:
- **5 facets** (genre, mechanic, premise, mood, ambience; [`ideas_llm5_beta0.5.json`](results/ideas/ideas_llm5_beta0.5.json), [`pitches_llm5_beta0.5.md`](results/pitches/pitches_llm5_beta0.5.md)):
  - The nearest real games share 3 of 5 atoms, against 2–3 of 7.
  - The pitches are tighter and need less rescuing, with no loss of diversity (Vendi 14.7, 0% near-dup).
  - This is the current default candidate.
- **4 facets** (genre, premise, place, mood; [`ideas_llm4_beta0.5.json`](results/ideas/ideas_llm4_beta0.5.json)): reads like mad-libs, e.g. Hockey +
  relic quest + fantasy overworld. With one slot for form, all the novelty comes from putting an odd genre
  into a stock story frame, and Musou shows up 3 times. Not decoded.

### At volume: 100 sampler ideas vs 95 from plain Opus

- **Sampler:** 5 facets, β=0.5, 2,000 seeds. Output in [`ideas_llm5_100.json`](results/ideas/ideas_llm5_100.json) and [`pitches_llm5_100.md`](results/pitches/pitches_llm5_100.md).
- **Plain Opus:** one conversation, 20 pitches per turn, each turn told to differ from everything above. Run with
  `baseline.py --mode batch --n 100 --per-call 20`; output in [`pitches_baseline_batch100.md`](results/pitches/pitches_baseline_batch100.md). That turn gave
  95 real pitches after headers were dropped.

**Word-level diversity is a tie.** Vendi/n is 0.94 for the sampler and 0.96 for plain Opus, with 0%
near-duplicates for both. Remembering its own earlier pitches is enough for Opus to avoid repeating words.

**Concept coverage favours the sampler** (`coverage.py`, [`coverage.json`](results/eval/coverage.json)). The same Haiku tagger and story
vocabulary used for real games tags all 190 pitches. The table gives the effective number of atoms used per
facet:

| facet | sampler | plain Opus | steered by sampler? |
|---|---|---|---|
| premise | 40.7 | 28.8 | yes |
| conflict | 38.1 | 27.7 | no |
| theme | 41.7 | 39.0 | no |
| protagonist | 40.2 | 36.1 | no |
| place | 49.5 | 41.8 | no |
| mood | 34.4 | 30.6 | yes |
| ambience | 45.2 | 33.6 | yes |

The sampler steers premise, mood and ambience, so those three favour it by construction. It also leads on all
four facets it never controls, by a large margin on conflict and place.

Plain Opus has a strong house style:
- 40 of its 95 pitches have "working an everyday job" as a premise.
- 34 have "minimal or no opposition" as a conflict.
- Places lean toward coastal towns, farms and offices.
- Titles include *Docent*, *Curator*, *Barrelman*, *Selvedge* and *Short Back and Sides*.

The sampler has leanings too ("survivors rebuilding", "eerie soundscape"), but its most common atoms hold
less of the total.

**Caveats:**
- The vocabulary comes from Steam games. Opus's "obscure profession" pitches may be novel in ways this
  vocabulary can't see.
- Tagger and writer are both Claude.
- Coverage is not quality. The blind ratings still decide that.

### Tuning: atom reuse and decoder drift

**Where the repetition came from.** Selection already allowed each atom in at most 3 ideas. The repeats in
the pitches came from the decoder, not the sampler. `python coverage.py ... --ideas results/ideas/ideas_llm5_100.json`
reports, for each facet, how often the sampled atom survives in its pitch and which atoms Opus adds on its own:

| facet | sampled atom kept | most often added by Opus |
|---|---|---|
| premise | 94% | survivors rebuilding after collapse (23), lone fighter versus hordes (16) |
| mood | 59% | bittersweet melancholy (26), tense strategic pressure (25) |
| ambience | 87% | eerie unsettling soundscape (26), storybook watercolor (16) |

`decode.py`'s prompt now makes the atoms the whole spine and names these defaults to avoid.

**Measured on the first 30 ideas, old prompt vs new** ([`pitches_llm5_prompt2.md`](results/pitches/pitches_llm5_prompt2.md),
[`coverage_drift_before.json`](results/eval/coverage_drift_before.json), [`coverage_drift_after.json`](results/eval/coverage_drift_after.json)):

| | old prompt | new prompt |
|---|---|---|
| sampled premise kept | 93% | 97% |
| sampled mood kept | 50% | **77%** |
| sampled ambience kept | 87% | **100%** |
| "survivors rebuilding" added unasked | 5 | 1 |
| "bittersweet melancholy" added unasked | 5 | 1 |
| "lone fighter versus hordes" added unasked | 8 | 6 |
| "eerie soundscape" added unasked | 3 | 4 |
| text diversity (Vendi, 30 pitches) | 29.0 | 29.2 |

Pitches now keep the sampled mood and look much more often. Two of the named defaults mostly went away. The
other two didn't: several sampled genres (Musou, beat 'em up) invite "lone fighter versus hordes" anyway. At
30 pitches, differences of one or two are noise.

The tagger fills nearly every facet slot on a rich pitch (about 22–23 atoms per pitch), so "atoms added" mostly
reflects the tagger, not drift. "Sampled atom kept" is the reliable measure.

**Soft reuse limit.** A hard cap throws away strong ideas: it fills an atom's 3 slots early, then has to skip
better candidates later. `select_diverse` now subtracts `--reuse-penalty` (default 0.1) per earlier use of
each atom. A hard backstop of 6 uses remains. On the same 1,706 candidates, choosing 100:

| selection | mean F | lowest F | distinct atoms | atoms used > 3× |
|---|---|---|---|---|
| old hard cap of 3 | 1.641 | 1.254 | 235 | 0 |
| penalty 0.05 | 1.720 | 1.379 | 256 | 26 |
| **penalty 0.1 (default)** | 1.656 | 1.278 | **276** | 12 |
| penalty 0.15 | 1.610 | 1.227 | 290 | 4 |

The 0.1 penalty is better than the hard cap on both score and breadth. `sample.py` also saves the next 50
runners-up as `reserve` in the ideas JSON, so a strong idea left out of the selection is still there to read.
Reserve ideas are never near-duplicates of a chosen one.

The blind ratings in [`blind_review.md`](results/review/blind_review.md) are the comparison that matters.

The current review holds 90 pitches:
- 15 from the 7-facet sampler
- 15 from the 5-facet sampler with the old prompt
- 30 from the 5-facet sampler with the new prompt
- 15 each from both baselines

Rebuild it with:

```
python blind.py results/pitches/pitches_llm_beta0.5.md results/pitches/pitches_llm5_beta0.5.md results/pitches/pitches_llm5_prompt2.md:30 results/pitches/pitches_baseline_independent.md results/pitches/pitches_baseline_batch.md --n 15
python translate_review.py        # optional: Spanish copy, results/review/blind_review_es.md (~$1.50-2 with Opus)
```

`blind.py --score` reads either file. So far 35 of the 90 have been rated, in the Spanish copy.

### LLM judges (`judge.py`)

Opus 5.5 and Sonnet 5.5 judge each pitch blind to its source, using a 1–5 rubric for originality, coherence and
appeal. Absolute scores cost about $1.50 for 90 pitches; head-to-head about $2 for 30 pairs.

**Absolute scores** ([`judge_absolute.json`](results/eval/judge_absolute.json), the 90 review pitches):
- The two judges agree with each other: rank correlation 0.63–0.79.
- They don't agree with the 35 human ratings: −0.09 to +0.27.
- Every source scores about 4 on originality and coherence.
- The separate-call baseline, 10 of whose 15 pitches are about bell-ringing, gets the *highest* originality
  (Opus 5.00). A judge sees one pitch at a time, so it can't notice repetition. The human reviewer did.

**Head-to-head** ([`judge_pairwise.json`](results/eval/judge_pairwise.json)): 30 random pairs of sampler pitches (5 facets, new prompt) against plain
Opus at volume ([`pitches_baseline_batch100.md`](results/pitches/pitches_baseline_batch100.md)). Each pair is judged in both orders, which cancels the judges'
58–60% lean toward the pitch shown first. Win rate of the sampler, with 95% intervals:

| judge | originality | coherence | appeal |
|---|---|---|---|
| Opus | 0.25 [0.12–0.38] | 0.48 [0.32–0.65] | **0.90** [0.77–1.00] |
| Sonnet | 0.37 [0.22–0.52] | 0.62 [0.45–0.77] | **0.88** [0.78–0.97] |

Both judges find plain Opus's niche, everyday-job pitches more original one pitch at a time. They find the
sampler's genre-grounded pitches far more appealing, with coherence about even. At β=0.5 the sampler trades
per-pitch strangeness for appeal and breadth.

**Raising β doesn't make the sampler more original** ([`judge_pairwise_b0.6.json`](results/eval/judge_pairwise_b0.6.json), [`judge_pairwise_b0.7.json`](results/eval/judge_pairwise_b0.7.json);
20 pairs each against the same plain-Opus pool). Sampler win rate:

| β | Opus orig | Sonnet orig | Opus coh | Sonnet coh | Opus appeal | Sonnet appeal |
|---|---|---|---|---|---|---|
| 0.5 (30 pairs) | 0.25 | 0.37 | 0.48 | 0.62 | 0.90 | 0.88 |
| 0.6 | 0.20 | 0.33 | 0.33 | 0.71 | 0.88 | 0.82 |
| 0.7 | 0.17 | 0.20 | 0.35 | 0.65 | 0.80 | 0.81 |

Higher β pushes coherence down to its floor (median z(C) 1.46 → 1.30 → 1.09), while z(U) rises only a little
(1.63 → 2.26 → 2.34). Judged originality falls slightly instead of rising, and appeal falls a little.

Unavailability measured from developer repertoires doesn't become originality as readers judge it. Every atom
comes from Steam games, so the sampler only recombines existing building blocks (Musou + Dice + relic quest),
which reads as a mashup. Plain Opus's strangeness comes from subjects games have rarely touched (bell-ringing,
khipu record-keeping, barbering), which this vocabulary can't contain. To compete on that, the premise and theme
atoms would need sources outside games.

LLM judges are useful for cheap, consistent comparisons between versions of this tool. They don't stand in
for a human reader: they disagree with the one we have and can't see repetition across a set.

## Anchored mode and market numbers

A designer usually starts from something: a genre they know, a mechanic they want to build. `--anchor` fixes
those atoms and searches only the other slots:

```
python sample.py --anchor "Roguelike Deckbuilder" --beta 0.4 --k 15
python sample.py --anchor Fishing "Online Co-Op" --k 15            # an anchor's facet is added if missing
python sample.py --atoms llm --facets genre mechanic premise mood ambience --anchor "Colony Sim"
```

- A name can be any unique part of an atom name; an ambiguous one lists the matches.
- z-scores are measured against random sets *with the same anchors*, so the floors mean "coherent and
  unavailable for an idea built on this anchor".
- Overlap and reuse limits in selection count the free slots only, since every idea shares the anchors.

### Steam numbers (`market.py`)

`market.py` reads every released game with tags (83.7k, snapshot to December 2026), including the ones with
fewer than 20 reviews that the sampler's corpus drops, so flops are counted. Per game: reviews (the usual
sales proxy), list price, rough gross (reviews × 30 × price, an order of magnitude only), and peak concurrent
players at snapshot time (is anyone still playing it?). "Recent" means released in the last 3 years. A hit is
≥ 1,000 reviews (about 30k owners) and a flop is < 10.

Every idea in `sample.py`'s output now carries:
- **nearest games** with year, reviews, positive share, price, gross and current players. Ties go to the
  better-selling game. In anchored mode only games that have the anchors count, so these are the competitors.
- **ingredients**: for each other Steam-tag atom, how many games combine it with the base (the anchors, or
  the genre when nothing is anchored), how many of those are recent, and how many were hits. This shows which
  parts of an idea are proven next to the anchor and which have never been tried, which is where both the
  novelty and the risk are. Story, mood and ambience atoms have no Steam numbers and are skipped.
- `anchor_market` (once per file): supply, trend and hit/flop rates for the anchor on its own, as a baseline.

Example ([`ideas_anchor_roguelike-deckbuilder_beta0.4.json`](results/ideas/ideas_anchor_roguelike-deckbuilder_beta0.4.json)): the anchor has 443 games, 240 of them recent
(trend 2.3×: a crowded, growing field), and 9% of the recent ones are hits. A typical idea mixes
proven ingredients (Pixel Graphics 109 games, Choices Matter 78) with one or two untried ones (Western 3,
Werewolves 0, Underwater 0).

### Why the numbers aren't in the score

Giving each atom a sales value and adding it to F looks tempting, but the per-atom table
(`python market.py atoms --csv results/eval/market_atoms.csv`, saved as [`market_atoms.csv`](results/eval/market_atoms.csv)) shows three problems:

- **Tags follow success.** Players add tags, and they add more of them, and evaluative ones, to games that
  sold. *Great Soundtrack* has a 54% hit rate but a trend of 0.1: new games haven't had time to collect it.
  Recent games with 20+ tags have 4× the median reviews of those with 8. Part of any atom's "value" is
  reverse causation.
- **Sales concentrate.** The top 10 atoms of each facet take 52–69% of recent review volume. A sales term
  would pull every idea toward the same few atoms, the repetition the reuse penalty exists to prevent.
- **"Dead" and "bad" are different things.** Fighting is shrinking (trend 0.56) yet 18% of its recent games
  are hits, because few new ones compete. Hidden Object is growing (1.34) with a 1% hit rate and 52% flops.
  Across atoms, growth tells you nothing about the hit rate (Spearman −0.05).

So the numbers are shown next to each idea, not optimised. They describe the neighbourhood an idea lands in;
judging it is the designer's job.

## Bridging to atoms from outside games (`bridge.py`)

Premise and theme atoms taken from Wikipedia, films or books would have no games, so the coherence model has
no co-occurrence data for them. One proposed fix is to embed each atom's text and give a new atom the pair
scores of the game atoms it resembles. `bridge.py` tests that on story atoms, where the right answer is known:

1. The 417 story atoms are split into 5 folds.
2. For each fold, the coherence model is fit on pre-2023 games as if those atoms didn't exist.
3. Their pair scores are then predicted from embeddings alone (nomic-embed-text-v1.5, run locally in
   LM Studio, of "name. definition").
4. The predictions are compared with the model that did see them.

`facet mean` uses no text: every hidden atom gets the average row of its facet. `knn` is a similarity-weighted
average over the 10 most similar visible atoms. `ridge` is a linear map from embedding to row. Results are in
[`bridge.json`](results/eval/bridge.json):

| predictor | story-form pairs (Spearman) | story-story pairs | real vs swapped 2023+ sets (AUC) |
|---|---|---|---|
| facet mean | 0.09 | 0.17 | 0.50 |
| ridge | 0.50 | 0.51 | 0.56 |
| **knn** | **0.58** | **0.61** | **0.61** |
| model that saw the atoms | 1 | 1 | 0.72 |

For atoms that resemble game atoms, the bridge recovers about half of the set-level signal: 0.61 of the 0.72
reachable, against 0.50 for chance. Without the definitions (`--text name`) the AUC falls to 0.60. kNN with
k = 5 does a little better (0.63) and k = 20 a little worse (0.59). These weren't tuned.

**Atoms from outside games will have no close relatives, and that's where the bridge fails.**
`--drop-near n` also hides each atom's n most similar visible atoms:

| hidden closest siblings | knn story-form Spearman | knn set AUC |
|---|---|---|
| 0 | 0.58 | 0.61 |
| 3 | 0.43 | 0.57 |
| 8 | 0.25 | 0.54 |

Embedded the same way (names only), outside subjects Opus likes land at 0.86–0.89 similarity to their
nearest game premise. That is about where a game premise's 4th to 9th nearest sibling sits (0.88 and 0.87),
which is the `--drop-near 3`–`8` regime. The nearest atoms also show why: change-ringing church bells →
"ancient evil reawakening", khipu record-keeping → "quest for legendary relics". The embedding matches
surface mood, not how the subject would play, so the coherence it borrows is mostly beside the point. The
exception is the subject games already have ("night shift at a sleep clinic" → "night shift horror job",
0.945), which isn't alien.

So embedding similarity alone can't carry coherence to genuinely new subjects.

### Neighbours picked by a language model (`--llm`)

A local model (qwen3.5-9b in LM Studio, thinking off) reads the hidden atom and its definition. Two ways to
use it:

- **`llm`**: it picks up to 5 visible atoms of the same facet "whose games would most resemble a game built
  on the new one in how they play". Their rows are averaged.
- **`llm-form`**: it picks up to 5 genres or mechanics "that a game built on the new one would most naturally
  use". The hidden atom then gets the rows of the 5 visible siblings whose coherence with those picks is
  highest. The model is asked about play, and the coherence matrix finds which known atoms go with that play.

`llm+knn` and `llm+llm-form` average two predictors. Each picker makes one call per story atom (about 11
minutes for 417 atoms), cached in `data/llm/bridge_picks.json`. Results are in [`bridge.json`](results/eval/bridge.json) (no siblings
hidden), [`bridge_drop3.json`](results/eval/bridge_drop3.json) and [`bridge_drop8.json`](results/eval/bridge_drop8.json).

Set-level AUC (chance 0.50, the model that saw the atoms 0.72), with story-form Spearman in brackets:

| hidden closest siblings | knn | llm | llm+knn | **llm-form** | llm+llm-form |
|---|---|---|---|---|---|
| 0 | 0.608 (0.58) | 0.625 (0.55) | 0.620 (**0.62**) | 0.628 (0.55) | **0.632** (**0.62**) |
| 3 | 0.571 (0.43) | 0.595 (0.40) | 0.585 (0.47) | **0.604** | **0.604** |
| 8 | 0.537 (0.25) | 0.566 (0.27) | 0.557 (0.31) | **0.586** | 0.582 |

- **Asking for genres and mechanics works best, and it degrades least.** With 8 siblings hidden it recovers
  40% of the reachable gap. `llm` recovers 31% and kNN 17%.
- **The genre and mechanic picks are real on their own.** Under the model that saw every atom, the picks'
  pair scores sit at the 74th percentile of all genre and mechanic atoms on average, against the 50th for
  random picks. So the picks themselves are usable coherence, before any sibling lookup.
- Pair by pair, averaging a language-model predictor with kNN or with the other picker is best (Spearman
  0.62).
- Caveat: siblings are hidden by *embedding* similarity, so the atoms the model would rely on can survive.
  For atoms from outside games that is arguably the realistic case, but it flatters the model a little
  compared with kNN.
- The same-facet picks are spread out: the 3 most-picked atoms of a facet take 14–19% of all picks.

**Outside subjects**, now written like the vocabulary's entries (name plus a one-sentence definition):

| subject | nearest by embedding (similarity) | genres/mechanics picked by qwen |
|---|---|---|
| change-ringing church bells | ascending a deadly tower (0.84) | Rhythm, Quick-Time Events, Inventory Management, Automation, Baseball |
| khipu record-keeping | expedition to uncharted lands (0.82) | 2D Fighter, Puzzle-Platformer, Inventory Management, Stealth, Tabletop |
| village barbershop | cozy small-town life (0.86) | Shop Keeper, Cooking, Time Management, Minigames, Visual Novel |
| sleep clinic night shift | night shift horror job (0.89) | Medical Sim, Time Management, Job Simulator, Point & Click, Walking Simulator |
| mail to nomadic herders | expedition to uncharted lands (0.88) | BMX, Point & Click, Sandbox, Parkour, Time Management |

With definitions the subjects sit further from every game premise (0.82–0.89, against 0.85–0.95 with names
only), which is the honest place for them. The genre picks are good for three of five. They have bell-ringing
right at the top (Rhythm), and they are noise for khipu and the nomad mail. The same-facet `llm` picks stay
generic ("restoring an inherited property" and "working an everyday job" still appear for most of them).

**Where this leaves outside atoms.** Going through genres and mechanics is the best bridge so far and the
right shape for a layered design: an outside subject is linked to the game layer by the forms that would turn
it into play. At about 40% of the signal in the hard setting, a 9B model still isn't enough to sample on.
The next step is a stronger picker (Claude) on the same harness. The 74th-percentile check is a cheap first
read on any new picker, before the full run.

### Claude Haiku as the picker

`--llm claude-haiku-5-5` (or any `claude-*` model) runs both pickers through the Claude API (`ant auth login`
or `ANTHROPIC_API_KEY` first; `--effort` sets thinking depth, default medium). Answers go into the same cache
under the model's name, and the run reports the tokens it used. Results: [`bridge_haiku.json`](results/eval/bridge_haiku.json),
[`bridge_haiku_drop3.json`](results/eval/bridge_haiku_drop3.json), [`bridge_haiku_drop8.json`](results/eval/bridge_haiku_drop8.json). All three runs together were 1,678 calls, 3.57M input
and 0.68M output tokens, about $0.70.

Set-level AUC, qwen → Haiku (story-form Spearman in brackets):

| hidden closest siblings | knn | llm | llm-form | llm+llm-form |
|---|---|---|---|---|
| 0 | 0.608 (0.58) | 0.625 → **0.657** (0.66) | 0.628 → 0.651 (0.62) | 0.632 → **0.660** (**0.69**) |
| 3 | 0.571 (0.43) | 0.595 → 0.629 (0.56) | 0.604 → 0.629 (0.55) | 0.604 → **0.633** (**0.61**) |
| 8 | 0.537 (0.25) | 0.566 → 0.605 (0.43) | 0.586 → 0.609 (0.47) | 0.582 → **0.610** (**0.50**) |

- **Haiku beats qwen everywhere, by 0.02–0.04 AUC.** With 8 siblings hidden, `llm+llm-form` recovers 51% of
  the reachable gap (qwen's best: 40%, kNN: 17%).
- **Its genre and mechanic picks are sharper:** 84th percentile of true pair scores, against qwen's 74th.
- **The same-facet picker gains most.** It went from qwen's weakest predictor to level with `llm-form`, and
  the two now add up. Pair by pair, Haiku's `llm` agrees with the full model far better than qwen's did
  (Spearman 0.43 against 0.27 at drop 8).
- Outside subjects: Haiku's genre picks fix the two that qwen got wrong (khipu: Logic, Puzzle, Investigation,
  Resource Management, Management; nomad mail: Investigation, Conversation, Inventory Management, Sandbox,
  Time Management) and keep the good ones (bell-ringing: Rhythm, Music-Based Procedural Generation, ...).
  Its same-facet picks still lean on "working an everyday job".

The embedding cache (`data/llm/atom_embeddings.json`, ~20 MB) is not committed; LM Studio rebuilds it in
under a minute.

## Outside premises (`outside.py`)

52 subjects from outside games, in `data/outside_premises.json`, written like the vocabulary's premises (name
plus one sentence). They come from occupations, institutions, crafts, traditions, history and science, and
were chosen because games have rarely touched them: a sleep clinic's night shift, a court interpreter, a tsunami
warning centre, hired mourners, kabuki stagehands, a ship-breaking beach.

```
python sample.py --atoms llm --facets genre mechanic premise mood ambience --outside only    # one in every idea
python sample.py --atoms llm --facets genre mechanic premise mood ambience --outside mixed   # compete with game premises
```

Each subject is bridged with Haiku, as in the hold-out test (two calls per subject, cached; under a cent):
- **Coherence row:** `llm+llm-form`. The model picks the game premises it would play like, and the genres
  and mechanics that would turn it into play. The second list is mapped to the 5 premises that go best with
  them. The subject's row is the mean of those siblings' rows.
- **Frequency and availability:** inherited from the same siblings. A subject with no games would otherwise
  look maximally unexplored and win on that alone.
- **Spread matching.** A mean over about 10 siblings is smoother than any real premise. Its worst pair is
  milder, which helps coherence. And no developer leans toward it as hard: the closest developer's lift was
  1.1 against 3.0 for real premises, which inflates unavailability. With the raw means, outside premises
  took **18 of 20** ideas in mixed mode. Each prediction now keeps its direction away from the average
  premise, but is scaled to the spread real premises have. Random sets then score the same with an outside
  premise as with a game premise (C −2.73 vs −2.70, U −0.580 vs −0.585, equal spreads). Mixed mode then
  gives them **10 of 20** ideas, close to their share of the pool (52 of 112).

**Batch for review:** [`ideas_llm_outside-only_beta0.5.json`](results/ideas/ideas_llm_outside-only_beta0.5.json) → [`pitches_llm_outside-only_beta0.5.md`](results/pitches/pitches_llm_outside-only_beta0.5.md) (β=0.5,
5 facets, 1,000 seeds, 20 ideas, 18 different subjects). It scores like the normal sampler (median z(C)
1.60, z(U) 1.84). The control is a fresh normal batch with the same settings and decoder prompt, but a
different seed so none of its ideas were in an earlier review: [`ideas_llm5_control_beta0.5.json`](results/ideas/ideas_llm5_control_beta0.5.json) →
[`pitches_llm5_control_beta0.5.md`](results/pitches/pitches_llm5_control_beta0.5.md) (z(C) 1.83, z(U) 1.80).

The question is the one the judges couldn't settle: do outside subjects buy the originality plain Opus gets
from bell-ringing and khipu, while keeping the sampler's grounding in genres people play? Only a human reader
can tell, so the comparison is a blind review: [`blind_review_outside.md`](results/review/blind_review_outside.md), 15 pitches each from the outside
batch, the control and plain Opus at volume ([`pitches_baseline_batch100.md`](results/pitches/pitches_baseline_batch100.md), none of them reviewed before).

```
python blind.py results/pitches/pitches_llm_outside-only_beta0.5.md results/pitches/pitches_llm5_control_beta0.5.md results/pitches/pitches_baseline_batch100.md --n 15 --out blind_review_outside.md
python translate_review.py results/review/blind_review_outside.md       # optional Spanish copy
python blind.py --score results/review/blind_review_outside.md          # after rating (or the _es file)
```

### Opus as the judge, set by set (`judge.py sets`)

Rating one pitch at a time felt random to the human reader, and per-pitch judges can't see a generator
repeating itself. `judge.py sets` gives Opus (effort high) all three sources at once, with 20 pitches each and
the sources hidden behind set numbers. It runs once for each of the 6 orders of the sets, so position can't
decide. For each set, Opus lists the patterns that recur across its pitches and the pitches whose parts don't
fit together, and scores variety, originality, coherence and appeal from 1 to 10. Head-to-head pairs
(`judge.py pairwise --judges opus`, 20 pairs each, both orders) back it up. Results: [`judge_sets.json`](results/eval/judge_sets.json), [`judge_pairwise_outside_vs_control.json`](results/eval/judge_pairwise_outside_vs_control.json), [`judge_pairwise_outside_vs_baseline.json`](results/eval/judge_pairwise_outside_vs_baseline.json), [`judge_pairwise_control_vs_baseline.json`](results/eval/judge_pairwise_control_vs_baseline.json).

```
python judge.py sets results/pitches/pitches_llm_outside-only_beta0.5.md results/pitches/pitches_llm5_control_beta0.5.md results/pitches/pitches_baseline_batch100.md --judge opus
python judge.py pairwise results/pitches/pitches_llm_outside-only_beta0.5.md results/pitches/pitches_llm5_control_beta0.5.md --pairs 20 --judges opus --out results/eval/judge_pairwise_outside_vs_control.json
```

| set judge, mean of 6 orders (sd ≤ 0.7) | variety | originality | coherence | appeal | pitches caught in a recurring pattern, per run |
|---|---|---|---|---|---|
| outside premises | 5.3 | 6.8 | 5.5 | 5.8 | 34.5 |
| sampler control | **6.5** | 6.5 | 5.8 | **6.5** | **30.7** |
| plain Opus | 5.7 | **7.5** | **7.2** | 4.3 | 52.2 |

| pairwise win rate (95% CI), Opus | originality | coherence | appeal |
|---|---|---|---|
| outside over control | **0.85** [0.70–0.98] | 0.46 [0.26–0.66] | 0.28 [0.10–0.48] |
| outside over plain Opus | 0.42 [0.25–0.60] | 0.40 [0.22–0.55] | 0.69 [0.50–0.86] |
| control over plain Opus | 0.23 [0.08–0.40] | 0.47 [0.28–0.68] | **0.88** [0.72–1.00] |

The first-shown pitch won originality 52–57% of the time, a small position bias that the two orders cancel.

- **Outside premises trade appeal for originality.** Against the control they win originality clearly (0.85)
  and lose appeal (0.28). In the set read they get the lowest variety and coherence. The top pattern Opus
  names is a "forced collision of an unrelated ruleset and theme" (solitaire and sumo, trivia and sheepdogs,
  boxing and scribes), and 6 of its 20 pitches are flagged as weak in most runs for exactly that.
- **Plain Opus is the most original and coherent, but the least appealing and the most repetitive.** In every
  run, 14–15 of its 20 pitches are pinned to a real place and year, with a craft simulation, a political
  upheaval, a dead or absent relative and a quiet bittersweet tone. Per pitch that reads as original; as a
  slate it is one idea. It is also half as long as the sampler pitches (about 300 tokens vs 560), so length
  can't explain its originality and coherence wins, but it may weigh on appeal.
- **The control wins on variety and appeal.** Its repetition is a rhythm layer grafted onto a non-music genre (5–6 of
  20), plus an East Asian imperial court look.
- **Some repetition comes from the decoder, not the atoms**, and is cheap to fix in `decode.py`'s prompt.
  Examples: a rookie or apprentice protagonist (5–7 of 20 outside pitches), the name "Teo" three times,
  bright cel-shading or 16-colour pixels as the default look, and a paper prototype as the cheap test in most
  pitches. One is the sampler's: the polar-bear patrol subject came up twice.

Sets cost 251k input and 22k output tokens (about $1.40); the three pairwise runs were about $3–4 more.

### Sonnet as decoder and judge, with the decoder habits banned

To save cost, decoding and judging moved to Sonnet 5.5 (`decode.py --model`, `judge.py --judge`). The
decoder prompt also gained rules against the habits Opus found:
- the premise is the reason for the genre's verbs, not a third system, and not an arbitrary mapping
- the mood atom is a feeling, not a beat layer
- no rookie climbing a ladder, no keepsakes that unlock backstory, no rival racing you for the same prize
- the look comes only from the ambience atom
- the cheap test fits the risk

Both batches were decoded again ([`pitches_llm_outside-only_beta0.5_sonnet.md`](results/pitches/pitches_llm_outside-only_beta0.5_sonnet.md), [`pitches_llm5_control_beta0.5_sonnet.md`](results/pitches/pitches_llm5_control_beta0.5_sonnet.md)). Sonnet then judged all five sets together over 10 orders,
with each set in each position twice ([`judge_sets_sonnet.json`](results/eval/judge_sets_sonnet.json), 722k input and 87k output tokens, about
$2.30).

| Sonnet set judge, mean of 10 orders (sd ≤ 0.9) | variety | originality | coherence | appeal |
|---|---|---|---|---|
| outside, Opus decoder, old prompt | 6.1 | 6.3 | 6.0 | 5.7 |
| control, Opus decoder, old prompt | **6.5** | 6.4 | **6.2** | **6.0** |
| plain Opus | 7.6 | 7.7 | 6.4 | 4.7 |
| outside, Sonnet decoder, new prompt | 6.0 | 6.1 | 5.6 | 5.1 |
| control, Sonnet decoder, new prompt | 6.4 | 6.0 | 5.7 | 5.6 |

- **The fix didn't help.** The new pitches score no higher on variety, and a little lower on coherence and
  appeal. Model and prompt changed together, so this can't say which one cost the points.
- **The habits moved instead of going away.** The rookie, "Teo" and paper prototypes are gone. But the
  prompt's own example ("a spreadsheet model, a one-room greybox") became the cheap test in 19 to 20 of 20
  pitches, and hyphenated surnames appeared. The test rule now gives no examples. The main repetition
  ("an established genre skinned with an unrelated theme", 9 to 10 of 20) comes from the atoms, so no
  decoder prompt removes it.
- **Sonnet is the weaker judge of a slate.** It agrees with Opus on order: plain Opus is the most original
  and the least appealing, and the control is at least as good as the outside batch. It finds the same
  pattern in plain Opus (13 to 14 of 20 pitches tied to a real place and year). But it still gives plain Opus
  the highest variety (7.6, where Opus gave 5.7), so it sees repetition without scoring it. For reading
  a set as a whole, Opus is worth the cost; Sonnet is fine for pairwise comparisons and decoding.

## Growing a developer's concept (`expand.py`)

The sampler starts from nothing; most developers start from a concept. `expand.py` takes their brief, in their
own words, and the Steam tags it pins down:

```
python expand.py concepts/underwater.md --anchor Underwater Voxel   # -> results/concepts/concept_underwater.md
python expand.py concepts/underwater.md --anchor Underwater Voxel --sheet-only   # only print the data sheet
```

It builds a data sheet for the anchors from `market.py`: how their games sell, the best sellers, and which
genres, mechanics, tones and settings sit next to them, with which pairings have hits. Sonnet 5.5 then writes
four directions for the game twice, once with the data sheet and once from the brief alone. Each direction
is a different answer to "what is this game?" (genre, core loop, goal). Both versions go into one file in
random order, so the developer picks blind. Which version had the data, the sheet itself and the evidence
behind each data-backed direction go to `concept_<name>_key.md`, which is gitignored like the review keys.

First run: [`concept_underwater.md`](results/concepts/concept_underwater.md), from a brief for a voxel underwater
game that grows spookier with depth. The blind pick hasn't been made yet, so there is no result on whether the
data helps.

## Known limitations

- **Seven-atom sets are sparse on a 5k-game trial.** Story-atom ideas reach only z(C) of about +1 to +2.7, and
  the nearest real games share just 2–3 of the 7 atoms. Some combinations are noise that Opus has to rescue.
  Tagging all 44k games would cost about $25–40 at batch prices. Sampling 4–5 facets instead of 7 also helps.
- **The coherence model is pairwise.** It can't learn three-way interactions; a small set transformer as in the
  paper would.
- **Availability is limited to Steam developers** with ≥ 3 qualifying games (3.5k). Individual designer credits
  (MobyGames) would be a better repertoire.
- **Tags measure co-occurrence, not fun.** Treat the output as prompts for a designer, not a green light.

## License

MIT, see [`LICENSE`](LICENSE). The Steam dataset is MIT-licensed by its authors (linked above).
