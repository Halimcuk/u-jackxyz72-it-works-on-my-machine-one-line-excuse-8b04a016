#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes exactly one line to /output/entry.txt: the excuse that comes
right after "it works on my machine" when it very clearly does not
work anywhere else.
"""

import os

# The excuse: green at 3:04 a.m. on the laptop, dead in prod by 3:05 —
# the laptop clock was still on daylight saving, so the token had
# already expired in real time. The machine itself lied about the time.
LINE = (
    "Green on my laptop at 3:04 a.m., dead in prod by 3:05 "
    "\u2014 the demo only worked because my laptop clock was still "
    "on daylight saving and the token expired an hour ago in real time."
)


def main() -> None:
    # Gate: the entry must be one line, 1-200 characters, UTF-8.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
