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
TEXT = "Three-Checkpoint Gold, 30.0 g spray: perfumer's alcohol 24.0 g; concentrate 6.0 g weighed on a 0.01 g scale. Base 1.80 g: musk 0.70, vanilla 0.50, cedar 0.40, blackberry 0.20. Heart 2.70 g: jasmine 0.60, lily-of-the-valley 0.50, tuberose 0.40, freesia 0.30, rose 0.40, orchid 0.20, plum 0.20, violet 0.10. Top 1.50 g: pear 0.35, melon 0.30, magnolia 0.25, peach 0.25, mandarin 0.20, bergamot 0.15. Stir base into alcohol, add heart, then top last; seal and macerate 14 days dark, swirling daily for 7 days. Checkpoint rule: smell on day 7 and 14 only; adjust at most 0.10 g total, then rest 48 hours. Keep away from flame; patch-test 24 hours and obey any lower supplier/IFRA limit on the label."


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
