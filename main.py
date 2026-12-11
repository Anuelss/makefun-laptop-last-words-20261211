#!/usr/bin/env python3
"""Write the last words of a laptop dying at 1% battery to /output/entry.txt.

Pure Python standard library. Set OUTPUT_DIR to override the output
directory for local testing.
"""

import os
from pathlib import Path

# One line, 1-120 characters: a sarcastic laptop, 47 tabs deep, calling
# out the human who clicked "remind me later" instead of finding a charger.
LINE = "47 tabs open, 1% left, and you clicked 'remind me later.' Bold."


def main() -> None:
    # Gate: exactly one line of 1-120 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")

    # Read back and verify what the grader will see.
    written = entry.read_text(encoding="utf-8")
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    assert 1 <= len(written.strip()) <= 120


if __name__ == "__main__":
    main()
