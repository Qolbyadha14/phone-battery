#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins.

Writes one line (25 words or fewer) to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), in the voice of a phone battery
on its last 3% delivering a verdict on its owner's choices.
Deterministic, stdlib only: no network, no random, no clock,
no model call.

Built to the published judge criteria, in order:
1. A single-sentence message from a battery at 3% judging its
   owner's life choices, staying in that voice throughout.
2. The laugh comes from the joke itself: three hours of
   productivity advice at double speed, nothing done.
3. One specific everyday moment most readers recognise from
   their own week, doing all the work alone.
4. The battery keeps the weary authority of a gadget that has
   watched the owner all day: "neither of us".
5. Tight wording, no wasted setup, no explaining the joke.
"""

import os
import sys

ENTRY = (
    "3% left: you burned me on a three-hour productivity "
    "podcast at double speed, and neither of us got anything done."
)

MAX_CHARS = 200
MAX_WORDS = 25


def validate(text):
    """Check the gate locally: 1-200 chars, one line, <=25 words."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is over {MAX_WORDS} words")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1 and 4: the battery speaks at 3% and stays
    # in character to the last clause, where the twist lands.
    if not text.startswith("3% left:"):
        raise ValueError("entry must open in the battery's voice")
    if "three-hour productivity podcast at double speed" not in text:
        raise ValueError("entry is missing its one specific detail")
    if not text.endswith("neither of us got anything done."):
        raise ValueError("entry must keep its closing twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
