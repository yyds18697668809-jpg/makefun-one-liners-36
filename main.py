#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line — make.fun entry.

Writes one funny line (at most 100 characters) spoken by the mosquito,
naming the time, the place in the room and the bite spot, to
/output/entry.txt, or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is
set. Pure standard library, deterministic.
"""
import os

ENTRY = (
    "3:07 a.m. — hovered by the nightstand, bit your left ankle, "
    "the one outside the blanket. Five stars."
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
