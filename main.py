#!/usr/bin/env python3
"""Dior Sauvage inspired DIY perfume recipe generator.

Writes a deterministic DIY recipe to /output/entry.txt that recreates
the Dior Sauvage scent from its public notes with proper proportions,
mixing order, maceration, dilution, and safety notes.
"""

import os

RECIPE = (
    "Dior Sauvage inspired DIY recipe: Start with base notes - add 6 drops 10% ambroxan dilution and 4 drops vanilla absolute "
    "(warm gently in bain-marie to melt) to an amber glass bottle to protect from light. Add heart notes: 15 drops lavender "
    "essential oil, 8 drops Sichuan pepper CO2 extract, 5 drops star anise essential oil. Finish with top note: 20 drops "
    "Calabrian bergamot essential oil which is phototoxic so avoid sun exposure. Blend in order base to heart to top. "
    "Top up with perfumer's alcohol to 10ml total. Macerate the concentrate for 48 hours in a cool dark place allowing "
    "notes to marry. Then dilute with exactly 90ml perfumer's alcohol to 100ml total achieving a true 10% eau de "
    "toilette. Safety: Always do a 24 hour skin patch test before wearing; perfumer's alcohol is highly flammable so "
    "handle with care away from open flames and heat sources; ensure good ventilation during mixing; store the finished "
    "perfume in amber glass in a cool dark location."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
