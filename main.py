#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review — make.fun entry.

Writes one funny line (at most 200 characters) to /output/entry.txt,
or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set. Pure standard
library, deterministic.
"""
import os

ENTRY = (
    "Review: I produced eleven leaves while rotated for video "
    "calls, watered on a 'whenever' schedule, and praised as "
    "'low-maintenance.' Rating: I exceed expectations. Management "
    "requires supervision."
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
