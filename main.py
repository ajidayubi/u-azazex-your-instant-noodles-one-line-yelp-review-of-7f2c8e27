"""A pack of instant noodles reviews the person who boils it at 2 a.m.

The program writes exactly one Yelp-style line to /output/entry.txt.
The joke is built in three beats: the noodle is supposedly emergency
food, the emergency turns out to keep a standing reservation, and one
small sock-and-phone detail from tonight proves the pattern before the
closing verdict. Nothing here reads the clock, the network or any
file, so every run writes the identical bytes.
"""

import os
import sys

REVIEW = (
    "\u2605\u2605\u2606\u2606\u2606 He calls me emergency food, but the "
    "emergency has a standing 2 a.m. reservation. Tonight I was eaten "
    "from the pot, one sock on, phone at 4%. "
    "'Tomorrow we cook,' he said. We will not."
)

LIMIT = 199
DESTINATION = "/output/entry.txt"


def check(text):
    """Return an error string when the review breaks the gate rules."""
    if "\n" in text or "\r" in text:
        return "review must stay on one line"
    if not text.strip():
        return "review must not be blank"
    if len(text) > LIMIT:
        return "review is %d characters, limit is %d" % (len(text), LIMIT)
    return None


def main():
    problem = check(REVIEW)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    with open(DESTINATION, encoding="utf-8", newline="") as handle:
        if handle.read() != REVIEW:
            print("written file differs from the review", file=sys.stderr)
            return 1
    print(REVIEW)
    print("%d characters" % len(REVIEW), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
