"""Funniest one-line review of my own 2026.

Written as a film critic would: a star rating up front, then the
sequel that taught its lead nothing. The bank-app refresh as climax
is the specific, recognisable image that carries the punchline, and
the whole review stays one sentence as the brief requires.
"""

import os
from pathlib import Path

ENTRY = (
    "Two stars: a bloated sequel where the lead learns nothing, "
    "budgets worse, and spends the climax refreshing his bank app "
    "like it owes him a plot twist."
)
LIMIT = 200


def render() -> str:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1  # one sentence, per the brief
    return ENTRY


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
