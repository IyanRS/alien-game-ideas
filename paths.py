"""Where outputs go. Every script writes here by default, so runs never clutter the repo root."""
from pathlib import Path

ROOT = Path(__file__).parent
RESULTS = ROOT / "results"
IDEAS = RESULTS / "ideas"        # sample.py: sampled atom sets, scores, nearest games
PITCHES = RESULTS / "pitches"    # decode.py / baseline.py: Claude's pitches
EVAL = RESULTS / "eval"          # validate.py, coverage.py, judge.py summaries
REVIEW = RESULTS / "review"      # blind.py review sheets (and the gitignored answer key)


def out_path(folder: Path, name: str) -> Path:
    """A file in one of the results folders, creating the folder if needed."""
    folder.mkdir(parents=True, exist_ok=True)
    return folder / name
