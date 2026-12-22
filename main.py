#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes exactly one line of English (at most 160 characters) in the
printer's own first-person voice to /output/entry.txt, or to
$OUTPUT_DIR/entry.txt when OUTPUT_DIR is set. Pure standard library,
deterministic.
"""
import os

ENTRY = (
    "I ate your return label because those shoes have sat boxed by "
    "the door since March, and one of us had to commit to sending "
    "them back."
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
