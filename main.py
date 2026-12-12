#!/usr/bin/env python3
"""Make.fun entry v2: "The Funniest One-Line Excuse Your Wi-Fi Gave".

v1 ranked 39/3213 in round 1, then dropped to 192/4810 in round 2:

    I was carrying 31 devices, a doorbell livestream of an empty
    porch, and your dignity on that Zoom call. Something had to go.

Its list-of-three builds slowly and the closer explains the drop
instead of landing a verdict. For v2 I drafted 25 fresh candidates
(copywriter: winners hide in 15-25, clarity over cleverness) and
gated the finalists against v1 sliced by the judge's criteria in
order (eval-frameworks): router voice, funniest first read with a
sharp twist, concrete router detail, quotable spoken line, original.

First draft of the winner:

    I chose the doorbell over your Zoom call: its 4K stream of an
    empty porch was still the most productive meeting in this house.

The twist reframes the drop as a productivity verdict — the router
did not fail, it prioritised, and an empty porch out-produced the
meeting. That lands on first read where v1 needed its whole list.

Second editing pass (copywriter 5-pass edit: structure, cuts,
clarity, voice, power). "Zoom call" lost "call" — Zoom already says
it, and the shorter setup reaches the colon faster. "Still" stayed:
it is the insult, implying the porch won even on a slow day. Read
aloud, the line is one spoken verdict with the landing last:
"the most productive meeting in this house." Final line, 121 chars:

    I chose the doorbell over your Zoom: its 4K stream of an empty
    porch was still the most productive meeting in this house.

Against the judge's criteria, in order: (1) the router itself gives
the excuse, first person, one line; (2) the twist — an empty porch
out-producing your meeting — lands on first read; (3) concrete
router detail: doorbell, 4K stream, the Zoom it dropped; (4) one
spoken sentence, quotable closer; (5) no microwave, blinking-light
or weak-signal stock joke, and no list-of-three formula.
"""

import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

# The choice, the evidence, and the verdict the router delivers.
THE_CHOICE = "I chose the doorbell over your Zoom:"
THE_EVIDENCE = "its 4K stream of an empty porch was still"
THE_VERDICT = "the most productive meeting in this house."

ENTRY = f"{THE_CHOICE} {THE_EVIDENCE} {THE_VERDICT}"


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
