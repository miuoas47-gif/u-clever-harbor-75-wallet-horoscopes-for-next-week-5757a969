#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line (at most 20 words) for a crypto wallet's
week ahead to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: local out/).
Deterministic, stdlib only, no network, no arguments.
"""

import os
import sys

HOROSCOPE = (
    "Next week, Mercury retrogrades your gas fees: one swap fails, "
    "one airdrop ghosts you, and your dust finally feels seen."
)


def main() -> int:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-140
    # characters, not only whitespace, on a single line of at most 20 words.
    text = HOROSCOPE
    assert 1 <= len(text) <= 140, "horoscope outside 1-140 characters"
    assert text.strip() == text, "horoscope has surrounding whitespace"
    assert "\n" not in text, "horoscope must be one line"
    assert len(text.split()) <= 20, "horoscope over 20 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
