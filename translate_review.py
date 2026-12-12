"""Translate blind_review.md into Spanish for rating, keeping pitch ids and a rating line blind.py can score.

    python translate_review.py                       # blind_review.md -> blind_review_es.md
    python blind.py --score results/review/blind_review_es.md   # after rating

Each pitch is one Claude Opus 5.5 request, run in parallel. Translations are cached by pitch text in
data/llm/translations_es.json, so a rebuilt review only pays for pitches it hasn't seen.
About $1.50-2 for 90 pitches.
"""

import argparse
import hashlib
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import anthropic

from blind import RATING_LINE
from decode import MODEL
from llm_atoms import LLM_DIR
from paths import REVIEW

CACHE = LLM_DIR / "translations_es.json"
RATING_ES = "**Valoración:** originalidad _/5 · coherencia _/5 · ganas de hacerlo _/5"

SYSTEM = """You translate video game pitches from English into natural, fluent Spanish (neutral, international).

Rules:
- Keep the markdown structure exactly: the #### title line, bold labels, bullet points, italics.
- Translate the labels as: Logline -> Premisa, Core loop -> Bucle principal, Story & setting -> Historia y
  ambientación, Ambience -> Atmósfera, Biggest risk -> Mayor riesgo.
- Translate the title. If it is a pun or wordplay that doesn't survive, translate it and add the original
  in brackets, for example "#### La campana tenor [The Tenor Bell]".
- Keep invented names and real-world terms that have no Spanish equivalent (Bartitsu, cuju, khipukamayuq).
  Translate game-design jargon where Spanish developers would (roguelike, co-op and similar may stay as is).
- Keep the tone and the concreteness. Don't add, cut or explain anything.
- Output only the translated pitch."""


def key(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("review", nargs="?", default=str(REVIEW / "blind_review.md"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()

    src = Path(args.review)
    out = Path(args.out or src.with_name(src.stem + "_es.md"))
    text = src.read_text(encoding="utf-8")
    blocks = re.findall(r"^## (P\d+)\n(.*?)(?=^---\s*$|^## P\d+|\Z)", text, flags=re.M | re.S)
    bodies = [(pid, b.replace(RATING_LINE, "").strip()) for pid, b in blocks]

    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    todo = [(pid, b) for pid, b in bodies if key(b) not in cache]
    print(f"{len(bodies)} pitches, {len(bodies) - len(todo)} cached, translating {len(todo)}")

    client = anthropic.Anthropic()

    def translate(item):
        pid, body = item
        try:
            resp = client.beta.messages.create(
                model=MODEL, max_tokens=8000, system=SYSTEM,
                output_config={"effort": "low"},
                betas=["server-side-fallback-2026-07-01"], fallbacks="default",
                messages=[{"role": "user", "content": body}],
            )
        except anthropic.AuthenticationError:
            raise SystemExit("No Claude API credentials. Run `ant auth login` or set ANTHROPIC_API_KEY.")
        except anthropic.APIStatusError as e:
            print(f"{pid}: API error {e.status_code}, left in English")
            return pid, body, None
        if resp.stop_reason != "end_turn":
            print(f"{pid}: stop_reason={resp.stop_reason}, left in English")
            return pid, body, None
        return pid, body, "".join(b.text for b in resp.content if b.type == "text").strip()

    with ThreadPoolExecutor(args.workers) as pool:
        for pid, body, es in pool.map(translate, todo):
            if es:
                cache[key(body)] = es
    CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8")

    lines = ["# Revisión a ciegas\n",
             "Las fuentes están ocultas. Valora cada propuesta del 1 al 5 (sustituye cada _ por un número) y luego "
             "ejecuta `python blind.py --score results/review/blind_review_es.md`.\n"]
    missing = 0
    for pid, body in bodies:
        es = cache.get(key(body))
        missing += es is None
        lines.append(f"---\n\n## {pid}\n\n{es or body}\n\n{RATING_ES}\n")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out}" + (f" ({missing} left in English)" if missing else ""))


if __name__ == "__main__":
    main()
