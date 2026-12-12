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
- **LLM judges are not a stand-in for people.** They agree with each other (rank correlation 0.63–0.79)
  but not with human ratings (−0.09 to +0.27), and they can't see repetition across a set.

To see the output, start with [`pitches_llm5_prompt2.md`](results/pitches/pitches_llm5_prompt2.md)
(current sampler and prompt) and compare it with
[`pitches_baseline_batch100.md`](results/pitches/pitches_baseline_batch100.md) (plain Opus).

## Repository layout

| path | contents |
|---|---|
| `*.py` | the pipeline: `alien.py` (models), `sample.py`, `decode.py`, `validate.py`, evaluation scripts |
| [`results/ideas/`](results/ideas) | sampled atom sets with scores, nearest real games and developers |
| [`results/pitches/`](results/pitches) | Claude's pitches from the sampler and from the plain-Claude baselines |
| [`results/eval/`](results/eval) | validation, concept coverage and LLM-judge summaries |
| [`results/review/`](results/review) | blind review sheets for human rating (English and Spanish) |
| [`data/llm/`](data/llm) | extracted story atoms, vocabulary and API caches, so reruns don't pay again |

## Pipeline

| Step | Paper | Here |
|---|---|---|
| Corpus | ~16k LLM papers | 44k Steam games with ≥ 20 reviews ([FronkonGames/steam-games-dataset](https://huggingface.co/datasets/FronkonGames/steam-games-dataset), MIT) |
| Idea atoms | 273 LLM-extracted concept clusters | 376 Steam user tags, hand-sorted into 7 facets (`facets.py`) |
| Coherence C | 43M-parameter transformer, set log-likelihood | pairwise log-linear model: smoothed PMI + low-rank prior + tag frequency (`alien.Coherence`) |
| Availability | dual encoder over author repertoires | developer repertoires: smoothed per-tag lift; median of the 10 closest developers (`alien.Availability`) |
| Sampling | score all 3.4M triples | one atom per facet (6 by default); local search with soft floors on both scores, then diverse selection (`sample.py`) |
| Decoder | Claude turns atoms into an idea | `decode.py` (Claude Opus 5.5) |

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
refusal fallback (`fallbacks="default"`), so a request Opus declines is retried on another model.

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
