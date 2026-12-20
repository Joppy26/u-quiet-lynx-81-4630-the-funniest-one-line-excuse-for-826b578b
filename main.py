#!/usr/bin/env python3
"""Write one line: the funniest excuse for forgetting a birthday.

Deterministic, standard library only. Writes the line plus a trailing
newline as UTF-8 to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and prints it.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I remembered at 3 a.m., wrote it on my hand in pen so I wouldn't "
    "forget, then washed my hands like a responsible adult and watched your "
    "birthday go down the drain."
)


def validate(line: str) -> None:
    """Enforce the competition contract: one line, at most 200 characters
    including the trailing newline written to entry.txt."""
    assert line.strip(), "entry must not be empty"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert "  " not in line, "entry must not contain double spaces"
    assert len(line) + 1 <= 200, "entry plus newline must fit in 200 characters"


def main() -> None:
    validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
