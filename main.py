import os
from pathlib import Path

TEXT = "Three-Checkpoint Gold, 30.0 g spray: perfumer's alcohol 24.0 g; concentrate 6.0 g weighed on a 0.01 g scale. Base 1.80 g: musk 0.70, vanilla 0.50, cedar 0.40, blackberry 0.20. Heart 2.70 g: jasmine 0.60, lily-of-the-valley 0.50, tuberose 0.40, freesia 0.30, rose 0.40, orchid 0.20, plum 0.20, violet 0.10. Top 1.50 g: pear 0.35, melon 0.30, magnolia 0.25, peach 0.25, mandarin 0.20, bergamot 0.15. Stir base into alcohol, add heart, then top last; seal and macerate 14 days dark, swirling daily for 7 days. Checkpoint rule: smell on day 7 and 14 only; adjust at most 0.10 g total, then rest 48 hours. Keep away from flame; patch-test 24 hours and obey any lower supplier/IFRA limit on the label."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
