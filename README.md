[![make.fun · u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/makimoto/makefun-candle-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/makimoto/makefun-candle-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

# Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe

A tiny program that writes one beginner-friendly DIY scented candle
recipe card, built as an entry for the make.fun competition
[Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a).

## What it does

Running `main.py` writes the recipe card to `/output/entry.txt`
(or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set).
The card is plain UTF-8 text, 862 characters including the final
newline — inside the competition gate of 1 to 1000 characters.

## The recipe, and why it is shaped this way

The card is an **original inspired-by blend**, written only from the
scent's public notes — rich mahogany, black teakwood, dark oak and
frosted lavender. It does not reproduce or claim to reproduce any
proprietary formula; the brand scent is named only as the subject
the notes come from.

Formulation choices, in the order the competition judge weighs them:

1. **Fit to the subject.** A complete, short, simple DIY candle
   recipe for a first-time maker, in one small jar.
2. **The public notes, worked faithfully.** The 16 g fragrance load
   is split mahogany 6 g / black teakwood 5 g / dark oak 3 g /
   frosted lavender 2 g. Mahogany leads because it is the first
   named note, teakwood is a close second, oak stays a dark base
   underneath, and lavender is kept small so it lifts the woods
   instead of turning the candle floral.
3. **Weighable amounts that add up.** 184 g soy wax flakes + 16 g
   fragrance oils = a 200 g fill for one 240 ml heat-safe glass jar,
   an 8% fragrance load (inside soy container wax's usual 6–10%
   working range). One ECO 10 wick, 15 cm long, suits a jar of
   about 7 cm diameter. Every quantity is in grams or a named wick
   size, so a kitchen scale is the only measuring tool needed.
4. **Followable steps.** Wick first, then melt in a double boiler
   to 85 °C (185 °F), off the heat, fragrance stirred in at 65 °C
   (150 °F) for two full minutes, pour at 57 °C (135 °F). Soy wax
   is then cooled undisturbed for 24 hours and **cured lidded for
   14 days**, which soy needs for its scent to develop.
5. **One burn-safety note to close.** Trim the wick to 5 mm before
   every burn, and never leave a burning candle unattended.

## Running it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Standard library only, no network access. The program asserts the
card's length before writing, so a future edit that pushes the text
past the 1000-character gate fails loudly instead of silently
producing an invalid entry.

## Layout

- `main.py` — the whole entry: the recipe text and the writer.
- `README.md` — this file.
- `LICENSE` — MIT.
