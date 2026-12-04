#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line, at most 20 words, forecasting next week for a crypto
wallet in horoscope form. The line is fixed text: no randomness, no clock,
no network, so every run writes byte-identical output.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output/entry.txt).
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    # Horoscope form, next-week arc (moon Tuesday, crash Thursday), and the
    # punchline last: gas fees — the one bill a wallet can never dodge.
    "Next week, your wallet moons on Tuesday, crashes by Thursday, "
    "and somehow the gas fees get custody of your rent."
)

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> int:
    text = ENTRY.strip()
    words = text.split()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if len(words) > MAX_WORDS:
        print(f"entry is {len(words)} words, must be at most {MAX_WORDS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars, {len(words)} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
