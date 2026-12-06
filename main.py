#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Candidates considered (round 1). The brief: one line, at most 180
characters, roasting the entrant's own Wi-Fi and the way it betrays
them; precise and recognisable complaint, a surprise turn, sharp
enough to say in one breath:
  - "My Wi-Fi has full bars and zero courage - it drops the moment
    anything important starts, like a coward with a good LinkedIn
    photo."
    A good hit (full bars, zero courage), but the LinkedIn comparison
    is a second joke competing with the first.
  - "My router only works in one corner of the flat, and that corner
    is where the router lives - it's not Wi-Fi, it's a hostage
    situation with a password."
    PICKED: the one-corner betrayal every reader recognises, the
    reveal that the working corner IS the router's corner, and the
    hostage-situation turn lands the burn. 149 characters, one line.
  - "My Wi-Fi drops more often than my motivation, and at least my
    motivation never charged me monthly for the privilege."
    Relatable, but it roasts the speaker's motivation as much as the
    Wi-Fi, so the burn splits.
  - "Full bars, no internet: my Wi-Fi is a mirage with a monthly bill
    and the reliability of a weather forecast."
    Sharp image, but "mirage" and "weather forecast" are two
    comparisons where one would hit harder.
  - "My Wi-Fi is so slow the buffering wheel has tenure - it loads
    like it's doing me a favour, then quits mid-sentence."
    Funny, but the buffering-wheel setup is the most familiar router
    joke in the book; no surprise left.
"""

import os

ENTRY = "My router only works in one corner of the flat, and that corner is where the router lives \u2014 it's not Wi-Fi, it's a hostage situation with a password."


def main():
    # One line only, 1-180 characters per the kit gate; fail loudly
    # rather than write an entry the scorer would reject.
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-180")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
