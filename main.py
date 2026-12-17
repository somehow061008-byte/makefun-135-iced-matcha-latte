#!/usr/bin/env python3
"""Entry for The Perfect Iced Matcha Latte in Grams on make.fun.

Writes the confirmed gram-based iced matcha latte recipe to
/output/entry.txt and prints it to stdout.
"""

import os

ENTRY = """Perfect Iced Matcha Latte (350 ml)
Matcha 4 g; water 40 g at 75°C; cold milk 180 g; honey or syrup 12 g; ice 120 g.
1. Sift matcha, add water, whisk in a fast M motion 20-30 seconds until glossy, fine foam, no clumps.
2. Stir sweetener into the cold milk.
3. Ice in glass, pour milk, then matcha slowly over a spoon's back to layer green on white.
4. Stir once before drinking.
Tip: 75°C, never boiling — hotter turns matcha bitter, dulls the green; 1:45 matcha-to-milk keeps it vivid, not milky."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
