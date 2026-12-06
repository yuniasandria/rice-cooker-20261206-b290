#!/usr/bin/env python3
"""Rice cooker one-liner, batch 290 v2.

Writes the single line the rice cooker has been waiting to say to the
entry output file. Pure standard library; no network, no randomness,
deterministic output on every run.
"""

import os
from pathlib import Path

LINE = (
    "You lost my measuring cup in 2019, so now you eyeball the water \u2014 "
    "that's why Tuesday's rice could patch a wall."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("entry line must be 1-140 characters, got %d" % len(LINE))
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    if out.parent != Path("."):
        out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the line, so the gate counts
    # 111 characters and the Size tie-break counts the smallest possible bytes.
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
