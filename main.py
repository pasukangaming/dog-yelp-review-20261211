#!/usr/bin/env python3
"""Write the dog's one-line Yelp review to the make.fun output dir.

Reads the review line from review.txt (next to this script), validates it
against the competition rules, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The output is verified
byte-identical against the source line after writing.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REVIEW_FILE = HERE / "review.txt"
MAX_CHARS = 199


def load_review() -> str:
    text = REVIEW_FILE.read_text(encoding="utf-8")
    # Strip exactly one trailing newline if present; the review itself
    # must be a single line.
    if text.endswith("\n"):
        text = text[:-1]
    return text


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("review line is empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"review is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    if "★" not in line:
        raise ValueError("review must contain a star rating")
    filled = line.count("★")
    empty = line.count("☆")
    if not 1 <= filled <= 5 or filled + empty != 5:
        raise ValueError(
            f"star rating must be 1-5 filled stars out of 5, got {filled}★ {empty}☆"
        )


def main() -> int:
    line = load_review()
    validate(line)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line, encoding="utf-8")

    # Read back and verify byte-identical output.
    written = out_path.read_text(encoding="utf-8")
    if written != line:
        raise ValueError("output does not match review.txt")

    print(f"Wrote {out_path} ({len(line)} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
