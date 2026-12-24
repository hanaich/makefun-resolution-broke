#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line.

Writes one funny line (at most 160 characters) confessing a New Year's
resolution already broken, and how, to /output/entry.txt.
"""

import os

# Final line, tightened for timing: the 9:07 a.m. timestamp gives false
# precision (already negotiating by breakfast), "rebranded" turns the
# excuse into corporate spin, "soft launch" is the twist, and ending on
# "February" lands the delay as the last beat with nothing after it.
TEXT = (
    "No excuses was my resolution; by 9:07 a.m. I'd rebranded failure "
    "as a 'soft launch' and moved the real start to February."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT.strip(), "text must not be only whitespace"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
