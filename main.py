"""Last Slice, One Line — make.fun entry.

The entry (one line, 110 characters, in the last slice's own voice):

    I'm the last slice, and my only fan all week is the fridge light —
    and even it goes dark when the door closes.

Why this line, against the judge brief:

1. It is unmistakably the abandoned slice speaking: "the last slice",
   left in the box while everyone else got taken.
2. The turn is a second abandonment: the slice's one and only fan is
   the fridge light, and even that fan switches off on it every time
   the door closes. The joke lands on the double meaning of "fan"
   (admirer / appliance glow) and on the light deserting it too.
3. One voice, one breath, punch at the end: the darkness closing in is
   the last word, not a trailing complaint.
4. Concrete detail instead of vague complaint: the fridge light, the
   door closing, a whole week passing. No "cheese" and no "cold" as
   the joke itself — the cold is only ever implied by the fridge.
5. Fresh: it sidesteps the obvious nobody-loves-me wail by making the
   slice almost proud of its single fan, then pulling that away too.

Run `python3 main.py --check` to verify the gate (1-140 chars, one
line, not only whitespace) without writing /output/entry.txt.
"""

import os
import sys

ENTRY = (
    "I'm the last slice, and my only fan all week is the fridge light "
    "— and even it goes dark when the door closes."
)


def check_entry(text: str) -> None:
    # The sealed scorer requires 1-140 characters of UTF-8 text, not
    # only whitespace, in a single line: enforce the gate here so a bad
    # line can never ship.
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"


def main() -> None:
    if "--check" in sys.argv[1:]:
        check_entry(ENTRY)
        print(f"entry OK: {len(ENTRY)} chars, single line")
        return
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # make.fun collects outputs as a different user than the program runs
    # as, so the file must be readable by everyone (mode 0644).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
