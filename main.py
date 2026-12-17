#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry."""

from pathlib import Path

RECIPE = (
    "Perfect Iced Matcha Latte: sift 4g ceremonial matcha into a bowl, "
    "add 10g honey and 60g water at 75°C, then whisk briskly in a W motion "
    "for 25 seconds until glossy with fine foam. Fill a glass with 100g ice, "
    "pour in 170g cold milk, then slowly pour the matcha over the ice so "
    "it layers on top. Tip: keep water at 75°C, never boiling, at about "
    "1:15 matcha-to-water for sweet, vivid flavour."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
