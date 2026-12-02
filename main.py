#!/usr/bin/env python3
"""Entry 1 for The Midnight Toast Recipe Contest.

Writes one short toast recipe as UTF-8 text to /output/entry.txt.
Standard library only.
"""

import os

RECIPE = """Midnight Garlic-Parmesan Toast

1 slice white bread, 1 tbsp salted butter, 1/4 tsp garlic powder, 2 tbsp grated Parmesan

1. Toast the bread until golden on both sides.
2. Butter it generously while hot, then dust it all over with garlic powder.
3. Shower with Parmesan and press it in lightly so it melts onto the warm butter.
4. Eat at once, while the edges are crisp, the cheese is soft, and the warm garlic smells like a late-night diner.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
