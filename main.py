#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast — make.fun entry.

Writes one plain-text line (at most 180 characters) to /output/entry.txt,
or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set. Pure standard library,
deterministic.
"""
import os

ENTRY = (
    "Melt a teaspoon of white miso into butter, fry the egg low and slow, "
    "basting the yolk glossy: lacy crisp edges, a custardy centre, and "
    "ramen-shop savoury depth in four minutes."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
