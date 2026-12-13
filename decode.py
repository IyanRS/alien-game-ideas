"""Turn sampled atom sets into readable game pitches with Claude.

    python decode.py results/ideas/ideas_beta0.5.json   # calls the API, writes results/pitches/pitches_beta0.5.md
    python decode.py results/ideas/ideas_beta0.5.json --dry-run   # only writes the prompts
    python decode.py results/ideas/ideas_beta0.5.json --model claude-opus-5-5 --out pitches_opus.md

The default decoder is Sonnet 5.5; the batches before December 2026 were decoded by Opus 5.5.
A bare --out name goes in results/pitches/.

Credentials: `ant auth login`, or set ANTHROPIC_API_KEY.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path

import anthropic

from paths import PITCHES, out_path

MODEL = "claude-sonnet-5-5"

SYSTEM = """You are a senior game designer. You turn a set of design atoms into one original game pitch.

Rules:
- Use every atom, in a way a player would actually feel. Reinterpret an atom when the literal reading is weak
  (for example "Dice" can be a mechanic of chance, not literal dice), and say how you read it.
- The atoms are the whole spine of the game. Do not add a second premise, mood or art direction of your own:
  the premise atom is the story, the mood atom is the feeling, the ambience atom is the look and sound. In
  particular, don't fall back on post-collapse rebuilding, lone-hero-versus-hordes, bittersweet melancholy or
  an eerie soundscape unless an atom asks for it.
- The atoms were chosen because they rarely appear together. Do not water that down into a familiar game;
  find the reading where they reinforce each other.
- Do not use existing franchises, characters or studios. The nearest existing games are listed only so you
  can make the pitch clearly different from them.
- Be concrete: verbs, a moment-to-moment loop, a scene. No marketing adjectives.
- Keep the loop to the genre's core verbs shaped by the mechanic atom. The premise is the reason for those
  verbs, not a third system. When the genre and premise are far apart, find what the premise's activity and
  the genre's verbs have in common; do not run one game beside the other or map one onto the other by an
  arbitrary key (answers become stances, combos become text).
- The mood atom is how playing feels, not a mechanic. Do not turn it into a beat-matching or timing layer
  unless the genre or mechanic atom is itself about music or rhythm.
- This pitch will be read next to many others written from the same instructions, so avoid the choices that
  make them blur together: the rookie, apprentice or new hire climbing a ladder under a gruff mentor (unless
  the premise is exactly that); keepsakes that unlock backstory; a rival who races you for the same prize.
  Give characters names that belong to their setting, or no names. Take the look only from the ambience atom;
  do not add cel-shading, speed lines or pixel art it does not ask for.
- The cheap test must be specific to this game's risk: what you would build or ask, and what result would
  kill the idea. Do not reach for a stock format.

Format (markdown, under 350 words):
### <Title>
**Logline:** one sentence.
**Core loop:** 3-5 bullet points.
**Story & setting:** a short paragraph.
**Ambience:** look, sound and mood in 2-3 sentences.
**How the atoms fit:** one line per atom.
**Biggest risk:** one sentence on what could make this not fun, and one idea to test it cheaply."""


def prompt_for(idea, facets):
    atoms = "\n".join(f"- {f}: {idea['atoms'][f]}" for f in facets)
    near = ", ".join(g["name"] for g in idea["nearest_games"])
    return (f"Design atoms:\n{atoms}\n\nNearest existing games (share the most atoms; stay clearly different): {near}\n\n"
            f"Write the pitch.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ideas")
    ap.add_argument("--n", type=int, default=None, help="only the first n ideas")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--out", default=None, help="output file (default: pitches_<ideas stem>.md)")
    args = ap.parse_args()

    data = json.loads(Path(args.ideas).read_text(encoding="utf-8"))
    ideas = data["ideas"][: args.n]
    stem = Path(args.ideas).stem.replace("ideas", "pitches")

    if args.dry_run:
        out = out_path(PITCHES, f"{stem}_prompts.md")
        parts = [f"## System\n\n{SYSTEM}\n"]
        parts += [f"## Idea {i['rank']}\n\n{prompt_for(i, data['facets'])}\n" for i in ideas]
        out.write_text("\n".join(parts), encoding="utf-8")
        print(f"wrote {out}")
        return

    client = anthropic.Anthropic()
    try:
        client.models.retrieve(args.model)   # fail fast on missing credentials, before the thread pool
    except anthropic.AuthenticationError:
        raise SystemExit("No Claude API credentials. Run `ant auth login` or set ANTHROPIC_API_KEY, "
                         "or use --dry-run to only write the prompts.")

    def pitch(idea):
        try:
            req = dict(model=args.model, max_tokens=16000, system=SYSTEM, output_config={"effort": args.effort},
                       messages=[{"role": "user", "content": prompt_for(idea, data["facets"])}])
            if "haiku" in args.model:   # no server-side fallback for Haiku
                resp = client.messages.create(**req)
            else:   # if the model declines on a safety classifier, let the API retry on a suitable model
                resp = client.beta.messages.create(**req, betas=["server-side-fallback-2026-07-01"],
                                                   fallbacks="default")
        except anthropic.APIStatusError as e:
            print(f"idea {idea['rank']}: API error {e.status_code}, skipped")
            return None
        if resp.stop_reason == "refusal":
            print(f"idea {idea['rank']}: declined, skipped")
            return None
        text = "".join(b.text for b in resp.content if b.type == "text").strip()
        atoms = " · ".join(idea["atoms"].values())
        print(f"idea {idea['rank']} done")
        return (f"## {idea['rank']}. {atoms}\n\n*zC {idea['z_coherence']:+.2f}, "
                f"zU {idea['z_unavailability']:+.2f}*\n\n{text}\n")

    with ThreadPoolExecutor(args.workers) as pool:
        results = list(pool.map(pitch, ideas))   # keeps rank order
    sections = [f"# Pitches (beta = {data['beta']})\n"] + [r for r in results if r]

    out = Path(args.out) if args.out and Path(args.out).parent != Path(".") else out_path(PITCHES, args.out or f"{stem}.md")
    out.write_text("\n".join(sections), encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
