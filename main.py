"""Perfumery entry: a golden floral perfume recipe.

The program writes the entry text to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable.
When that variable is not set, it falls back to ``/output``, which
is where the make.fun runner expects to find the finished entry.

The recipe itself lives in the ``TEXT`` constant below.  Keeping it
as one plain string makes each revision easy to review: a new
version only changes that constant, never the writing machinery.
"""

import os
import sys
from pathlib import Path


# The entry text for this version.  It is written out verbatim, so
# the wording here is exactly what a reader of entry.txt will see.
TEXT = 'Golden Hour, 10 ml roller (drops; use fragrance oils/accords sold for perfume): carrier 8 ml jojoba. Base: musk 6, vanilla 4, cedar 3, blackberry 2. Heart: jasmine 6, lily-of-the-valley 5, tuberose 4, freesia 3, rose 3, orchid 2, plum 2, violet 2. Top: pear 4, melon 3, magnolia 3, peach 3, mandarin 2, bergamot 2. Add base to the bottle, then heart, then top; cap and roll gently 20 times, never shake hard. Rest 10 days in the dark, rolling once daily; if a note shouts after day 10, add 1 ml jojoba and wait 48 hours before judging again. Patch-test one drop inside the elbow for 24 hours; stop if it itches or reddens, and never apply undiluted oils.'


# Guard rails for the entry text.  The lower bound catches an
# accidentally emptied constant, and the upper bound keeps the
# entry inside the size the field is meant to hold.
MIN_LENGTH = 200
MAX_LENGTH = 2000


def check_text(text):
    """Raise ValueError unless *text* is a plausible entry."""
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry text must not be empty")
    if len(stripped) < MIN_LENGTH:
        raise ValueError("entry text is suspiciously short")
    if len(stripped) > MAX_LENGTH:
        raise ValueError("entry text is longer than allowed")
    return stripped


def output_directory():
    """Return the directory the entry file should be written to."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def write_entry(text, directory):
    """Write *text* to ``entry.txt`` inside *directory*."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


def main():
    """Validate the entry, write it out, and echo it to stdout."""
    try:
        entry = check_text(TEXT)
    except ValueError as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    write_entry(entry, output_directory())
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
