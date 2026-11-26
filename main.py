#!/usr/bin/env python3
"""The Moon Gets One Star -- make.fun bounty entry.

Writes one one-star review of the Moon to /output/entry.txt.

The joke: the Moon's two most Moon-only traits are the punchline --
it drags the whole ocean around twice a day (the tides), then
disappears for a week every month (the new moon) without a word.
The review voice is a real one-star review: a star rating, a
grievance, "zero communication", and the classic closer "would not
return" -- rewritten as "would not orbit again", which only works
for the Moon. No craters, no cheese, no brightness joke.
"""

import os
import sys

ENTRY = (
    "★☆☆☆☆ Controls the tides, vanishes for a week "
    "every month, zero communication. Would not orbit again."
)

MAX_CHARS = 120


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(
            "entry is %d characters, must be 1-%d" % (len(ENTRY), MAX_CHARS)
        )
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and confirm the file holds exactly the entry.
    with open(out, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    print(ENTRY)
    print("chars: %d" % len(ENTRY))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
