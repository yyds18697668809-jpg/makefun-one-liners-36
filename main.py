#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by J'adore Recipe — make.fun entry.

Writes one short DIY perfume recipe (at most 900 characters) with
gram amounts, mixing order, maceration time and a patch-test note
to /output/entry.txt, or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR
is set. Pure standard library, deterministic.
"""
import os

ENTRY = """Golden Pear Kitchen Perfume - J'adore-inspired, original (not the proprietary formula)
One 100g bottle; oils named per note, whole grams, kitchen scale.
Top 6g: pear 1g, melon 1g, magnolia 1g, peach 1g, mandarin 1g, bergamot 1g.
Heart 9g: jasmine 2g, lily-of-the-valley 1g, tuberose 1g, freesia 1g, rose 1g, orchid 1g, plum 1g, violet 1g.
Base 5g: musk 2g, vanilla 1g, cedar 1g, blackberry 1g.
Carrier: perfumer's alcohol 80g. Check: 6+9+5+80=100g (20% oils).
Mix: Tare the bottle, add base oils, then heart, then top, re-zeroing after each. Pour in the alcohol, cap, shake gently 30 seconds, label with the date.
Macerate: dark cupboard 14 days, roll daily; rest 2 days before first spray. Jasmine leads the heart so the florals stay luminous, pear-melon sparkles on top, musk-vanilla dries down soft.
Patch test: one drop inside the elbow, wait 24 hours; do not wear if it itches or reddens."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
