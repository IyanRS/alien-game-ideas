"""Grow a developer's concept into full-game directions, with Steam data behind them, and test that the data helps.

    python expand.py concepts/underwater.md --anchor Underwater Voxel

The concept file is the developer's own brief, in their words. The anchors are the Steam tags it pins down.
The script builds a data sheet for the anchors: how their games sell, the best sellers, which genres,
mechanics, tones and settings sit next to them and which of those pairings have hits. It then asks the
writer (Sonnet 5.5) for four directions twice: once with the data sheet and once with only the brief. Both
come out in one file, as Version 1 and 2 in random order, so the developer can pick blind. The key, the
data sheet and the evidence behind each data-backed direction are written to a separate _key.md file.
"""

import argparse
import json
import random
import re
from pathlib import Path

import anthropic

from facets import tag_to_facet
from market import FLOP_REVIEWS, HIT_REVIEWS, RECENT_YEARS, load_market, neighbourhood, ingredients
from paths import CONCEPTS, out_path

MODEL = "claude-sonnet-5-5"
FACET_ORDER = ["genre", "mechanic", "tone", "setting", "narrative", "aesthetic"]

SYSTEM = """You are a senior game designer helping a developer grow their concept into a full game.

Write four directions for the game. Each is a different answer to "what is this game?", not four variations
of one answer: differ in genre, in the core loop, and in what the player is trying to do. Keep every choice the
developer fixed; make every choice they left open.

Each direction, in markdown, under 450 words, with these bold labels in order:
**Hook:** one sentence a player would repeat to a friend.
**Genre and loop:** the genre, and what the player does minute to minute and session to session.
**The descent:** how going deeper changes play, not only the look.
**Voxels:** what the voxels do: purely visual, or editable, and what that buys the game.
**Lore:** who you are, what is down there, and why it gets darker.
**Progression and ending:** what grows over the game and how it ends.
**Closest games:** the two or three nearest existing games and what this does that they don't.
**Biggest risk:** what could make it not fun or not sell, and a cheap way to find out early.

Be concrete: verbs, scenes, numbers of things. No marketing adjectives. Do not use existing franchises or
characters."""

DATA_NOTE = """

You also have a data sheet from Steam: how games with the developer's anchors have sold and which genres,
mechanics, tones and settings sit next to them. Use it to choose directions: lean on pairings that have hits
nearby, avoid crowded pairings with no hits unless you can say why yours is different, and use the gaps
where few games exist. Do not quote numbers or the data sheet in the direction text; the developer reads
that separately. In each direction's evidence field, say in two or three sentences which facts from the
data sheet led you to it."""


def pct(x):
    return f"{100 * x:.1f}%"


def data_sheet(m, anchors, per_facet=8):
    fac = tag_to_facet()
    rec = m.recent
    allr = m.df[rec]
    lines = [f"Steam snapshot ending {m.now.date()}. Recent = released in the last {RECENT_YEARS} years. "
             f"Hit = {HIT_REVIEWS:,}+ reviews (about 30k owners); flop = under {FLOP_REVIEWS} reviews.",
             f"All recent games: {len(allr):,}; hit rate {pct((allr.reviews >= HIT_REVIEWS).mean())}, "
             f"flop rate {pct((allr.reviews < FLOP_REVIEWS).mean())}, median {int(allr.reviews.median())} reviews.", ""]
    groups = [[a] for a in anchors] + ([anchors] if len(anchors) > 1 else [])
    for base in groups:
        nb = neighbourhood(m, base, top=6)
        if not nb:
            continue
        mask = m.has(base)
        best = m.df[mask].nlargest(10, "reviews")
        r = nb["recent"]
        lines.append(f"## {' + '.join(base)}")
        lines.append(f"{nb['games_all_time']} games all time, {nb['games_recent']} recent (trend {nb['trend']}: "
                     f"share of recent releases vs the average; above 1 is growing).")
        if r["games"]:
            lines.append(f"Recent: hit rate {pct(r['hit_rate'])}, flop rate {pct(r['flop_rate'])}, "
                         f"median {r['median_reviews']} reviews, median gross ${r['median_gross_usd']:,}.")
        lines.append("Best sellers all time: " + "; ".join(f"{g.name} ({g.year}, {g.reviews:,} reviews)"
                                                         for g in best.itertuples()))
        if nb["games_all_time"] >= 40:
            rows = [x for x in ingredients(m, base, list(m.tag_names)) if x["games"] >= 5]
            lines.append("Tags that sit next to it (games all time / recent / recent hits):")
            for f in FACET_ORDER:
                sel = sorted([x for x in rows if fac.get(x["atom"]) == f], key=lambda x: -x["games"])[:per_facet]
                if sel:
                    lines.append(f"- {f}: " + "; ".join(f"{x['atom']} {x['games']}/{x['recent']}/{x['recent_hits']}"
                                                       for x in sel))
            proven = sorted([x for x in rows if x["recent_hits"] >= 2], key=lambda x: -x["recent_hits"])
            crowded = sorted([x for x in rows if x["recent"] >= 15 and x["recent_hits"] == 0],
                             key=lambda x: -x["recent"])
            if proven:
                lines.append("- with 2+ recent hits: " + ", ".join(f"{x['atom']} ({x['recent_hits']})" for x in proven))
            if crowded:
                lines.append("- 15+ recent games and no hit: " + ", ".join(f"{x['atom']} ({x['recent']})"
                                                                       for x in crowded[:12]))
        lines.append("")
    return "\n".join(lines)


def schema(with_evidence):
    props = {"title": {"type": "string"}, "text": {"type": "string"}}
    if with_evidence:
        props["evidence"] = {"type": "string"}
    one = {"type": "object", "additionalProperties": False, "required": list(props), "properties": props}
    return {"type": "object", "additionalProperties": False, "required": ["directions"],
            "properties": {"directions": {"type": "array", "items": one}}}


def write(client, brief, sheet, effort):
    system = SYSTEM + (DATA_NOTE if sheet else "")
    user = f"The developer's concept, in their words:\n\n{brief}"
    if sheet:
        user += f"\n\n# Data sheet\n\n{sheet}"
    with client.messages.stream(
        model=MODEL, max_tokens=32000, system=system,
        output_config={"effort": effort, "format": {"type": "json_schema", "schema": schema(bool(sheet))}},
        messages=[{"role": "user", "content": user}],
    ) as stream:
        resp = stream.get_final_message()
    text = "".join(b.text for b in resp.content if b.type == "text")
    print(f"  {'with data' if sheet else 'brief only'}: {resp.usage.input_tokens:,} in, "
          f"{resp.usage.output_tokens:,} out")
    return json.loads(text)["directions"]


def render(dirs):
    return "\n\n".join(f"### {d['title']}\n\n{d['text'].strip()}" for d in dirs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("concept", help="markdown file with the developer's brief")
    ap.add_argument("--anchor", nargs="+", required=True, help="Steam tags the concept pins down")
    ap.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--sheet-only", action="store_true", help="only print the data sheet")
    args = ap.parse_args()

    m = load_market()
    missing = [a for a in args.anchor if a not in set(m.tag_names)]
    if missing:
        raise SystemExit(f"not Steam tags in the data: {missing}")
    sheet = data_sheet(m, args.anchor)
    if args.sheet_only:
        print(sheet)
        return
    brief = Path(args.concept).read_text(encoding="utf-8").strip()

    client = anthropic.Anthropic()
    try:
        client.models.retrieve(MODEL)
    except anthropic.AuthenticationError:
        raise SystemExit("No Claude API credentials. Run `ant auth login` or set ANTHROPIC_API_KEY.")
    with_data = write(client, brief, sheet, args.effort)
    plain = write(client, brief, None, args.effort)

    rng = random.Random(args.seed)
    versions = [("data", with_data), ("brief only", plain)]
    rng.shuffle(versions)
    stem = re.sub(r"\W+", "-", Path(args.concept).stem).strip("-")
    out = out_path(CONCEPTS, f"concept_{stem}.md")
    key = out_path(CONCEPTS, f"concept_{stem}_key.md")
    out.write_text(
        f"# Directions for your concept\n\n> {brief.replace(chr(10), chr(10) + '> ')}\n\n"
        "Two versions, four directions each, in random order. Read both, then pick the version you would rather "
        "build from, and the one or two directions you would actually pursue. The key is in "
        f"`{key.name}`.\n\n"
        + "\n\n".join(f"## Version {i}\n\n{render(d)}" for i, (_, d) in enumerate(versions, 1)) + "\n",
        encoding="utf-8")
    data_v = 1 + [k for k, _ in versions].index("data")
    key.write_text(
        f"# Key\n\nVersion {data_v} was written with the Steam data sheet; Version {3 - data_v} from the brief "
        "only. Same model, same instructions otherwise.\n\n## Why each data-backed direction\n\n"
        + "\n\n".join(f"**{d['title']}:** {d['evidence']}" for d in with_data)
        + f"\n\n## Data sheet\n\n{sheet}\n", encoding="utf-8")
    print(f"-> {out}, {key}")


if __name__ == "__main__":
    main()
