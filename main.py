import os
from pathlib import Path

TEXT = 'Golden Hour, 10 ml roller (drops; use fragrance oils/accords sold for perfume): carrier 8 ml jojoba. Base: musk 6, vanilla 4, cedar 3, blackberry 2. Heart: jasmine 6, lily-of-the-valley 5, tuberose 4, freesia 3, rose 3, orchid 2, plum 2, violet 2. Top: pear 4, melon 3, magnolia 3, peach 3, mandarin 2, bergamot 2. Add base to the bottle, then heart, then top; cap and roll gently 20 times, never shake hard. Rest 10 days in the dark, rolling once daily; if a note shouts after day 10, add 1 ml jojoba and wait 48 hours before judging again. Patch-test one drop inside the elbow for 24 hours; stop if it itches or reddens, and never apply undiluted oils.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
