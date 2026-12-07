#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes a single funny line to /output/entry.txt: the line a GPS unit
says to a driver who is completely lost. The line stays in the GPS's
calm, helpful register — a confident instruction, delivered a moment
too late, into a lake that has apparently been expecting the driver.
"""

import os

ENTRY = (
    "In 200 metres, turn left into the lake. "
    "Don't worry \u2014 the lake has been expecting you."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. Refuse to hand in a line that fails it.
assert ENTRY and not ENTRY.isspace() and len(ENTRY) <= 200
assert "\n" not in ENTRY.rstrip("\n")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
