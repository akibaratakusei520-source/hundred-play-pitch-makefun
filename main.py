#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — one four-line game pitch.

Writes exactly one pitch for an original game to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt):

  1. Name
  2. Hook (one sentence on why it is fun)
  3. Core loop (what the player does in the first 30 seconds)
  4. Why replay (what makes every run different and pulls you back)

Stdlib only, fully deterministic: the same bytes on every run.
"""

import os

# The pitch: "One Match Left".
# A small, buildable game with one concrete mechanic — light is a
# 60-second timer you strike yourself — and a house that reshuffles
# every run, so replayability is structural, not promised.
PITCH = (
    "Name: One Match Left\n"
    "Hook: You have sixty seconds of light to escape a house that rebuilds itself every time you strike a match.\n"
    "Core loop: Strike the match, memorize the hallway in the flare, then sprint through the dark to grab the key and reach the door before the flame dies.\n"
    "Why replay: Every strike shuffles the house \u2014 new rooms, new hiding spots, a new whispering resident who trades hints for trinkets \u2014 and each run the match burns a little faster, so your best escape is always one strike away.\n"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Gate self-checks, mirroring RULES.txt: UTF-8 text of 1 to 800
    # characters, not only white space; exactly four non-empty lines;
    # within 120 words. Fail loudly instead of shipping an invalid entry.
    text = PITCH
    assert 1 <= len(text) <= 800, "entry outside the 1-800 character gate"
    assert text.strip(), "entry must not be only white space"
    lines = text.rstrip("\n").split("\n")
    assert len(lines) == 4, "entry must be exactly four lines"
    assert all(line.strip() for line in lines), "no line may be blank"
    assert len(text.split()) <= 120, "entry over the 120-word limit"
    assert lines[1].count(".") == 1, "hook must be one sentence"

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(
        f"Wrote {path}: {len(lines)} lines, "
        f"{len(text.split())} words, {len(text)} characters"
    )


if __name__ == "__main__":
    main()
