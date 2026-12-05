"""One-Sentence Moon Restaurant Review.

Entry for the make.fun bounty "One-Sentence Moon Restaurant Review":
write a single-sentence restaurant review of a restaurant on the Moon
to entry.txt. Standard library only; the grader runs
`python3 -P -s main.py` with no network, the repo read-only, CWD=/.
"""

import os
from pathlib import Path

# The review itself: one sentence, written for this entry.
SENTENCE = (
    "The Earthrise view is unbeatable, the soup arrives by slow-motion float, "
    "and the bill has so many zeroes you'd think they charge by the light-year "
    "-- but my steak drifted off the plate before I could tip a waiter who was, "
    "to be fair, also drifting."
)


def output_dir() -> Path:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, else beside this script."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
