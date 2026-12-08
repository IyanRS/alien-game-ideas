"""Baseline: game pitches straight from Claude, with no atoms, in the same format as decode.py.

    python baseline.py --n 15 --mode independent   # n separate requests (the paper's "Claude independent")
    python baseline.py --n 15 --mode batch         # one request for n distinct ideas ("Claude batch")
"""

import argparse
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import anthropic

from decode import MODEL, SYSTEM

FORMAT = SYSTEM.split("Format (markdown, under 350 words):", 1)[1]
SYSTEM_BASE = ("You are a senior game designer. Pitch original video game ideas that are unusual but coherent: "
               "a combination of genre, mechanics, setting, story, mood and ambience that existing games have not "
               "already explored. Do not use existing franchises, characters or studios. Be concrete: verbs, a "
               "moment-to-moment loop, a scene. No marketing adjectives.\n\n"
               "Format for each pitch (markdown, under 350 words):" + FORMAT.replace(
                   "**How the atoms fit:** one line per atom.\n", ""))


def ask(client, user, effort):
    with client.beta.messages.stream(   # long outputs (15 pitches) need streaming
        model=MODEL, max_tokens=32000, system=SYSTEM_BASE,
        output_config={"effort": effort},
        betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        messages=[{"role": "user", "content": user}],
    ) as stream:
        resp = stream.get_final_message()
    if resp.stop_reason == "refusal":
        return ""
    return "".join(b.text for b in resp.content if b.type == "text").strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=15)
    ap.add_argument("--mode", choices=["independent", "batch"], default="independent")
    ap.add_argument("--effort", default="medium")
    args = ap.parse_args()

    client = anthropic.Anthropic()
    try:
        if args.mode == "independent":
            with ThreadPoolExecutor(5) as pool:
                texts = list(pool.map(lambda _: ask(client, "Write one pitch.", args.effort), range(args.n)))
        else:
            text = ask(client, f"Write {args.n} pitches, each as different from the others as you can make it.",
                       args.effort)
            texts = ["### " + t.strip() for t in re.split(r"^### ", text, flags=re.M) if t.strip()]
    except anthropic.AuthenticationError:
        raise SystemExit("No Claude API credentials. Run `ant auth login` or set ANTHROPIC_API_KEY.")

    out = Path(f"pitches_baseline_{args.mode}.md")
    sections = [f"# Baseline pitches ({args.mode}, plain Claude)\n"]
    sections += [f"## {i}. baseline\n\n{t}\n" for i, t in enumerate(texts, 1) if t]
    out.write_text("\n".join(sections), encoding="utf-8")
    print(f"wrote {len(sections) - 1} pitches -> {out}")


if __name__ == "__main__":
    main()
