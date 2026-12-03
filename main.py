#!/usr/bin/env python3
"""The Easiest Bounty in the World - one word.

Writes exactly one word to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The word is "saudade": a single Portuguese word for the deep, aching
longing for someone or something absent - a whole feeling in one breath,
needing no explanation to hit. Stdlib only, deterministic, no network.
"""
import os

WORD = "saudade"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not (1 <= len(WORD) <= 280) or not WORD.strip():
        raise SystemExit("entry fails the gate: must be 1-280 non-blank chars")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
