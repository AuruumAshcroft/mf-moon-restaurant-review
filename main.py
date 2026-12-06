#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes a single-sentence restaurant review of the Moon (as if the
reviewer has just eaten there) to /output/entry.txt. Pure stdlib, no
network, deterministic output.

Usage: python3 main.py [output_path]   (default: /output/entry.txt)
"""
import os
import sys

ENTRY = (
    "Four stars: the crater-side table overlooks Earth, the tasting menu "
    "is dust served beautifully, and \u2014 billed by the kilo at one-sixth "
    "gravity \u2014 I ate like a king and paid like a peasant."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    # Gate: UTF-8 text, 1-240 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is blank"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert any(w in ENTRY for w in ("Moon", "crater", "gravity")), "must be the Moon"
    # Criterion 3 guard: a real critic's voice needs a verdict and a bill.
    assert "stars" in ENTRY, "needs a rating verdict"
    assert any(w in ENTRY for w in ("billed", "paid", "bill")), "needs the bill"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
