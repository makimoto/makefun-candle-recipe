#!/usr/bin/env python3
"""Kitchen Candle — an inspired-by Mahogany Teakwood recipe card.

Entry point for the make.fun competition
"Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe"
(slug: u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a).

The program writes exactly one recipe card to /output/entry.txt
(UTF-8, at most 1000 characters, as the competition gate requires).
The recipe is an original blend built only from the scent's public
notes — rich mahogany, black teakwood, dark oak and frosted lavender —
and is not, and does not claim to be, the proprietary formula.

Design notes (kept in sync with README.md):
- One 240 ml heat-safe glass jar, a size a first-timer can buy anywhere.
- Soy wax 184 g + fragrance 16 g = a 200 g fill at an 8% fragrance
  load, inside the usual 6-10% working range for soy container wax,
  so every amount is weighable on a kitchen scale and adds up.
- The 16 g of fragrance is split 6/5/3/2 across the four public
  notes: mahogany leads, teakwood supports, oak darkens the base
  and a little frosted lavender lifts the top.
- One ECO 10 wick (15 cm) suits a jar of about 7 cm diameter.
- Working temperatures are given in Celsius with Fahrenheit alongside:
  melt to 85C, add fragrance at 65C, pour at 57C.
- Soy needs curing, so the card names a 14-day cure before burning.
- The card closes with a single burn-safety note, as required.
"""

import os

RECIPE = """Mahogany Teakwood Kitchen Candle (my inspired-by blend)
An original recipe from the public notes only - rich mahogany, black teakwood, dark oak, frosted lavender - not the proprietary formula.
One 240 ml heat-safe glass jar. Weigh: 184 g soy wax flakes; 16 g fragrance oils (mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g) = 8% load, 200 g total fill; 1 ECO 10 wick, 15 cm.
1. Fix the wick, centred, to the dry jar with a wick sticker; warm the jar.
2. Melt the wax in a double boiler to 85 C (185 F), then take it off the heat.
3. At 65 C (150 F) stir in the oils, slowly, for 2 full minutes.
4. Pour at 57 C (135 F), slow and steady; keep the wick centred and straight.
5. Cool undisturbed 24 hours, then cure lidded for 14 days before burning.
Safety: trim the wick to 5 mm before every burn and never leave a burning candle unattended."""


def recipe_text() -> str:
    """Return the card exactly as it will be written, gate-checked."""
    text = RECIPE.strip() + "\n"
    # Gate self-check: the card must be 1..1000 characters of UTF-8.
    assert 1 <= len(text) <= 1000, f"recipe card is {len(text)} characters"
    return text


def main() -> None:
    # The grader mounts the output directory at /output; grade-local
    # style runs hand it over as MAKEFUN_OUTPUT_DIR instead.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(recipe_text())
    # Read-back audit: what landed on disk must be the checked text,
    # byte for byte, so a partial write can never reach the judge.
    with open(target, encoding="utf-8") as fh:
        assert fh.read() == recipe_text(), "entry.txt read-back mismatch"


if __name__ == "__main__":
    main()
