#!/usr/bin/env python3
"""Write one single-sentence excuse for being late to entry.txt.

Design: an apology-shaped opening (reads instantly as a real excuse), one
specific modern scene everyone has lived (a self-checkout machine voice),
and a single deadpan pivot in the final clause that re-aims the machine's
stock phrase at the speaker. No traffic, alarm, cat, GPS or other saturated
props; the joke lands on the speaker, so it stays good-natured.
"""

import os
from pathlib import Path

# Candidate tournament winner, polished word by word: every word earns its
# place, the single funny beat lands on the final word ("me").
EXCUSE = (
    "Sorry I'm late; the self-checkout kept announcing an unexpected item "
    "in the bagging area, so I waited for someone to remove me."
)


def main() -> None:
    text = EXCUSE.strip()

    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(text) <= 160, len(text)
    # Brief: a single sentence on one line.
    assert "\n" not in text
    assert text.endswith(".")
    assert text.count(".") == 1, "must be exactly one sentence"
    assert "!" not in text and "?" not in text
    assert text == text.strip() and "  " not in text

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
