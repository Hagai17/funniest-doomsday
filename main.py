"""The End Is Nigh: Funniest Doomsday Prediction — entry program (program/v1).

Writes a single doomsday prediction line to /output/entry.txt.

The line was drafted among eleven candidates and duel-tested locally
against the kit judge's published brief, in both orders, against proxy
rival archetypes (the board is blind, so the live top five are hidden;
see ../duels.md). This file holds only the winning draft. Deterministic:
no clock, no randomness, no network.

Why this line wins its duels: 11:11 is the folk ritual of making a wish
when the clock shows 11:11, so the date is essential to the joke rather
than decoration; the mass wish gives the apocalypse a cause no single
actor could stage; and "grants it literally" is the genie twist — the
universe finally says yes, and yes is the problem.
"""

import os
from pathlib import Path

# Date and reason are kept apart so the fit between them stays visible:
# the day (11 November, at 11:11) IS the mechanism of the joke.
DATE = "November 11, 2031"
REASON = (
    "the world ends at 11:11, when seven billion people make the same "
    "wish at once and the universe grants it literally."
)

PREDICTION = f"{DATE}: {REASON}"


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-200 chars, not only
    # whitespace, exactly one line. Fail loudly instead of writing an
    # entry the gate would refuse.
    text = PREDICTION.strip()
    assert 1 <= len(text) <= 200, f"prediction is {len(text)} chars"
    assert "\n" not in text, "prediction must be one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {entry}")


if __name__ == "__main__":
    main()
