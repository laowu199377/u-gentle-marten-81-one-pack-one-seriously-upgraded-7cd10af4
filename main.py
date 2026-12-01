#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

RECIPE = """Miso-Butter Corn Ramen

One pack instant noodles, any flavour, seasoning included.
Broth: 1 tbsp white miso, 10g butter, 1 tsp soy sauce, 1/2 tsp sugar.
Protein: 2 rashers bacon, sliced.
Vegetables: 60g tinned sweetcorn, drained; 2 spring onions, sliced.
Egg: 1. Toppings: 1 tsp chilli oil, 1 tsp toasted sesame seeds.

1. Boil 500ml water. Cook the egg 6.5 min, cool, peel, halve.
2. Same pan: boil 350ml water, whisk in seasoning and miso.
3. Add noodles, medium-high heat, 2.5 min, loosening with chopsticks.
4. Add bacon and corn, cook 1 min.
5. Off heat, stir in butter, soy and sugar to melt.
6. Bowl up, top with egg, spring onions, chilli oil, sesame. Eat at once.

Variations: Spicy - swap miso for 1 tbsp gochujang, add chilli flakes. Veggie - 80g mushrooms fried 2 min in the butter instead of bacon.

Tips: Only 350ml water keeps the broth rich. Cook noodles 30 seconds short - they finish in the hot broth. Warm the bowl so the butter stays glossy."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, f"entry is {len(text.strip())} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
