#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Deterministic, standard library only, no network, no randomness, no clock.
"""

import os

# Revision: the letter is exactly 325 characters with no trailing newline,
# because the gate counts every character in entry.txt.
LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you panic-sold your Bitcoin at a loss because "
    "the chart bled red and everyone was screaming sell. You locked in "
    "a loss that was never real until you made it real.\n"
    "\n"
    "Next time the fear comes, hold the line. The lesson cost you money, "
    "but it bought you patience. Don't pay for it twice.\n"
    "\n"
    "\u2014 Me"
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
