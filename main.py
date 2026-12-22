#!/usr/bin/env python3
"""Funniest One-Line Excuse for Forgetting to Reply — make.fun entry.

Writes one standalone sentence (at most 200 characters) to
/output/entry.txt, or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is
set. Pure standard library, deterministic.
"""
import os

ENTRY = (
    "Sorry — I answered you in the shower, out loud, with hand "
    "gestures, and my brain filed it under sent; the shampoo bottle "
    "thought it was a great reply."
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
