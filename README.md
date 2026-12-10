# Sauvage at Home: DIY Recipe

[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/Nebulanime/sauvage-diy-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/Nebulanime/sauvage-diy-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

A deterministic Python 3 program that generates a DIY perfume recipe recreating the Dior Sauvage scent from its public notes.

## Features

- **Complete note structure**: Calabrian bergamot (top), Sichuan pepper, lavender, star anise (heart), ambroxan, vanilla (base)
- **Measurable proportions**: All materials specified in grams, drops, or milliliters
- **Proper mixing order**: Base notes first, then heart, then top (perfumery best practice)
- **Maceration**: 48-hour rest for the concentrate
- **Dilution**: To 100ml at 10% concentration (eau de toilette)
- **Safety notes**: Patch test, flammable alcohol handling, ventilation, storage

## Usage

```bash
python3 main.py
```

The recipe is written to `/output/entry.txt` (965 characters, UTF-8).

## Requirements

- Python 3.13+
- No external dependencies (stdlib only)
- Runs in under 60 seconds with no network access
