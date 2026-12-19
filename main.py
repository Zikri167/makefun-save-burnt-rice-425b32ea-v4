"""Write the three-step burnt-rice rescue entry to disk.

The text is fixed on purpose: this program exists so the same
273-character plan is produced byte for byte on every run,
with no arguments, no input, and no network access.
"""

import os
import re
import sys

# The rescue itself, in order: cool the pot without stirring,
# lift only the clean top layer, then let bread absorb the smell.
ENTRY = (
    "1. Lid on, pot off the burner, base cooled on a damp towel; "
    "never stir. "
    "2. Spoon fluffy top rice into a warm dry bowl, leaving a "
    "finger-thick layer above every tan grain. "
    "3. Lay a bread slice on top, lid 5 minutes to drink the "
    "burnt smell, discard it, fluff with the spoon."
)

LIMIT = 280
PRIMARY = os.path.join(os.sep + "output", "entry.txt")
FALLBACK = "entry.txt"


def check(text):
    """Refuse to write anything that breaks the bounty rules."""
    if len(text) > LIMIT:
        raise ValueError("entry is %d chars, limit is %d" % (len(text), LIMIT))
    markers = re.findall(r"(?:^|\s)([123])\.\s", text)
    if markers != ["1", "2", "3"]:
        raise ValueError("expected steps 1, 2, 3 in order, got %r" % markers)


def save(text):
    """Prefer /output/entry.txt; fall back to the working directory."""
    payload = text + "\n"
    try:
        os.makedirs(os.path.dirname(PRIMARY), exist_ok=True)
        with open(PRIMARY, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
        return PRIMARY
    except OSError:
        with open(FALLBACK, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
        return FALLBACK


def main():
    check(ENTRY)
    save(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
