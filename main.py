#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

The one line packs three things into a single sentence:
  * looks     — Miso, a one-eyed ginger with a kinked tail-tip
  * behaviour — sleeps in the fruit bowl, on top of the bananas
  * crime     — at dawn carries exactly one left sock, never the right,
                to the empty bath and sits on it like a throne

Specificity is the point: the fruit-bowl-on-bananas bed and the
left-sock-only dawn ritual are details no other cat could wear.
The humour comes from the truth of living with him — you do not find
the missing sock in the morning, you find Miso enthroned on it in
the bath, and the right sock is always exactly where you left it.

Gate: exactly one line, 1-200 characters, written to entry.txt.
Deterministic, standard library only, no dependence on the cwd.
"""

import os
from pathlib import Path

LINE = (
    "Miso, a one-eyed ginger with a kinked tail-tip, sleeps in the fruit "
    "bowl on the bananas and at dawn carries exactly one left sock, never "
    "the right, to the empty bath to sit on it like a throne."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")
    if not (1 <= len(LINE) <= 200):
        raise ValueError(f"LINE must be 1-200 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
