#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest sentence to /output/entry.txt.
The gate: UTF-8 text, 1 to 200 characters, not only whitespace,
exactly one sentence.
"""

import os

TEXT = (
    "Nobody is too busy for you; you are just not the priority "
    "you keep telling yourself you are."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {len(TEXT)} chars to {out}")


if __name__ == "__main__":
    main()
