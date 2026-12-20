#!/usr/bin/env python3
"""Write one line: the funniest excuse for forgetting a birthday.

Deterministic, standard library only. Writes the line plus a trailing
newline as UTF-8 to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and prints it.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I remembered at 3 a.m., wrote it on my hand so I wouldn't forget, "
    "then washed my hands like a responsible adult and watched the whole plan "
    "go down the drain."
)


def main() -> None:
    assert LINE.strip(), "entry must not be empty"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) + 1 <= 200, "entry plus newline must fit in 200 characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
