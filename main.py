import os
from pathlib import Path

TEXT = "Sunlit Gold, 50.0 g bottle (weigh on a 0.1 g kitchen scale): perfumer's alcohol 40.0 g; fragrance concentrate 10.0 g. Base 3.0 g: musk 1.2, vanilla 0.8, cedar 0.7, blackberry 0.3. Heart 4.5 g: jasmine 1.0, lily-of-the-valley 0.8, tuberose 0.7, freesia 0.5, rose 0.6, orchid 0.3, plum 0.3, violet 0.3. Top 2.5 g: pear 0.6, melon 0.5, magnolia 0.4, peach 0.4, mandarin 0.3, bergamot 0.3. Pour base into the alcohol and stir 30 seconds, add the heart and stir again, then add the top last and seal at once. Macerate 14 days in a dark cupboard, swirling once daily for the first 7 days, then rest 48 hours before first wear. Stop rule: if any supplier/IFRA label limit is lower, that limit wins; patch-test inside the elbow for 24 hours, keep away from flame, and never wear the concentrate undiluted."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
