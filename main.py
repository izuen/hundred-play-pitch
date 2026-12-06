#!/usr/bin/env python3
"""A game pitch in exactly four lines: Name, Hook, Core loop, Why replay.

Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters, and the
pitch must stay within 120 words.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

PITCH = (
    "Name: Echo Orchard\n"
    "Hook: You grow a musical orchard where every fruit hums a different "
    "note, and the garden itself composes the soundtrack.\n"
    "Core loop: Plant seeds, water them in rhythm with the falling rain "
    "notes, and harvest fruit before the melody ends to unlock new "
    "instruments.\n"
    "Why replay: Every run shuffles the seed notes and weather patterns, "
    "so no two orchards ever play the same song twice."
)


def main():
    text = PITCH.strip()
    assert text.count("\n") == 3, "pitch must be exactly four lines"
    assert 1 <= len(text) <= 800, f"pitch is {len(text)} chars, cap is 800"
    assert len(text.split()) <= 120, "pitch must stay within 120 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars, {len(text.split())} words)")


if __name__ == "__main__":
    main()
