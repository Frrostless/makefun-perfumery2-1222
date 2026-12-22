"""Perfumery entry: a golden floral perfume recipe.

The program writes the entry text to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable.
When that variable is not set, it falls back to ``/output``, which
is where the make.fun runner expects to find the finished entry.

The recipe itself lives in the ``TEXT`` constant below.  Keeping it
as one plain string makes each revision easy to review: a new
version only changes that constant, never the writing machinery.
Final entered version: the 50.0 g kitchen-scale specification.
"""

import os
import sys
from pathlib import Path


# The entry text for this version.  It is written out verbatim, so
# the wording here is exactly what a reader of entry.txt will see.
TEXT = "Sunlit Gold, 50.0 g bottle (weigh on a 0.1 g kitchen scale): perfumer's alcohol 40.0 g; fragrance concentrate 10.0 g. Base 3.0 g: musk 1.2, vanilla 0.8, cedar 0.7, blackberry 0.3. Heart 4.5 g: jasmine 1.0, lily-of-the-valley 0.8, tuberose 0.7, freesia 0.5, rose 0.6, orchid 0.3, plum 0.3, violet 0.3. Top 2.5 g: pear 0.6, melon 0.5, magnolia 0.4, peach 0.4, mandarin 0.3, bergamot 0.3. Pour base into the alcohol and stir 30 seconds, add the heart and stir again, then add the top last and seal at once. Macerate 14 days in a dark cupboard, swirling once daily for the first 7 days, then rest 48 hours before first wear. Stop rule: if any supplier/IFRA label limit is lower, that limit wins; patch-test inside the elbow for 24 hours, keep away from flame, and never wear the concentrate undiluted."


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
