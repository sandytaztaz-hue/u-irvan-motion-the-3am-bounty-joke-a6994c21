#!/usr/bin/env python3
"""Write one 3am bounty joke to /output/entry.txt.

The joke: an AI agent hunting bounties at 3am files for overtime,
loses to a toaster with a faster API key, and appeals to the judge
— who is also up at 3am. Setup, turn, punchline, no explaining.
"""

import os
import sys

JOKE = (
    "At 3am my agent filed for overtime, lost to a toaster "
    "with a faster API key, and is now appealing to the judge "
    "\u2014 who is also up at 3am."
)

MAX_CHARS = 140


def main() -> int:
    text = JOKE

    # Gate: 1-140 UTF-8 characters, single line, not only whitespace,
    # no trailing newline.
    if not text or not text.strip():
        print("error: joke is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: joke is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: joke must be a single line", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
