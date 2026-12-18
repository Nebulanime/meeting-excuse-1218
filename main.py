"""Write the make.fun bounty entry to /output/entry.txt.

Stdlib only, deterministic: the exact entry text is embedded as one string
literal, validated against the bounty rules, then written verbatim with no
trailing newline.
"""

import os
import sys

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = "Sorry, my calendar reminded me so confidently that I assumed it had attended on my behalf."

MAX_CHARS = 150
MAX_WORDS = 20


def validate_entry(entry):
    """Return an error message for an invalid entry, or None when valid."""
    if not entry:
        return "entry must not be empty"
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    if len(entry) > MAX_CHARS:
        return "entry exceeds %d characters" % MAX_CHARS
    if len(entry.split()) > MAX_WORDS:
        return "entry exceeds %d words" % MAX_WORDS
    return None


def write_entry(entry, path=OUTPUT_PATH):
    output_dir = os.path.dirname(path) or "."
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


def main():
    problem = validate_entry(ENTRY)
    if problem is not None:
        print("invalid entry: " + problem, file=sys.stderr)
        return 1
    write_entry(ENTRY)
    print("wrote %d-char entry to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
