#!/usr/bin/env python3
"""Museum of the Year 3000 -- make.fun entry (program/v1).

Writes a single museum label, one line of at most 200 characters, to
/output/entry.txt. Pure standard library.

The label was chosen from ten candidates scored against the published
judge brief: on-subject museum label, joke lands on first read, humour
from the year 3000 misreading the object, deadpan museum-label voice,
fresh object and angle. The winner: a QR-code menu -- the printed
square that replaced the paper menu, yet diners still asked the waiter
for the menu. True, absurd, and nobody else will pick this object.
Runner-up (a drawer full of charging cables that never fit) was
rejected: the drawer-of-cables joke is the obvious first joke, and
criterion 5 penalises exactly that.
"""

import os

ENTRY = (
    "Printed square, c. 2025. Diners pointed their telephones at it "
    "to read the menu, then asked the waiter for the menu anyway."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be a single line"
    assert text.isascii(), "entry must be plain ASCII English text"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {out_dir}/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
