#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse — make.fun entry.

Writes one sentence (at most 240 characters), the funniest excuse
for leaving someone on read, to /output/entry.txt, or to
$OUTPUT_DIR/entry.txt when OUTPUT_DIR is set. Pure standard library,
deterministic.
"""
import os

ENTRY = (
    "Sorry, I read it in the grocery line holding a still-warm "
    "rotisserie chicken with both hands, and by the time I set it "
    "down, replying felt like admitting the chicken had won."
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
