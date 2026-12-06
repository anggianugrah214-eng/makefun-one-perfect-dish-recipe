#!/usr/bin/env python3
"""One Perfect Dish: Pempek Kapal Selam — Palembang.

A small program whose output is one concrete Indonesian recipe:
the dish, its ingredients with amounts, and clear steps a home cook
can follow. Writes the recipe to /output/entry.txt (the make.fun
program/v1 entrypoint contract) and prints it to stdout.
"""

import os

RECIPE = """PEMPEK KAPAL SELAM — Palembang

A chewy golden fish cake split open to a soft yolk, drowned in dark, sour-sweet, chilli-hot cuko. One bite and you're on the Musi riverbank.

Serves 4 (8 pieces)
Fish: 500 g tenggiri fillet, minced; 250 g sago flour; 1 egg; 3 garlic cloves, minced; 1 tsp salt; 1/2 tsp white pepper; 100 ml cold water; 4 eggs, for filling.
Cuko: 200 g palm sugar; 500 ml water; 5 bird's eye chillies; 4 garlic cloves; 2 tbsp tamarind pulp; 1 tbsp dried shrimp (ebi); 1 tsp salt.

1. Simmer all cuko ingredients 10 min; strain. It should be dark, sour, sweet and hot.
2. Mix fish, garlic, salt, pepper, egg and water into a sticky paste. Fold in sago gently — never knead, or it turns rubbery.
3. Wet your hands. Shape 8 fat cups, crack an egg into each, pinch shut.
4. Simmer in salted water on medium heat, 15 min, until they float and feel firm.
5. Fry in hot oil, 2 min a side, until blistered gold.
6. Cut open, pour over warm cuko, add diced cucumber and yellow noodles."""

# The gate requires 1 to 1000 characters of UTF-8 text.
assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
