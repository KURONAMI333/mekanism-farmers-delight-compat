#!/usr/bin/env python3
"""Generate the mekanism:crushing biofuel recipes for this mod.

Each row is (farmer's delight item id without namespace, input count,
output id, output count). Output counts follow PLAN W1-4 and line up with
Mekanism's own biofuel recipes (crops 2, mushroom blocks 4, hay block ->
2 block_bio_fuel, pumpkin pie 7, cake 6, bread 4, cookie 4 -> 3).

Items that Mekanism already accepts through a tag input are deliberately
absent here, because a second crushing recipe for the same item collides:
  - farmersdelight:rice (and cabbage_seeds / tomato_seeds, not listed in
    PLAN) already pass via mekanism:crushing/biofuel/seeds (tag c:seeds)
  - farmersdelight:wild_cabbages, wild_onions, wild_tomatoes, wild_carrots,
    wild_potatoes, wild_beetroots already pass via
    mekanism:crushing/biofuel/small_flowers (tag minecraft:small_flowers)
  - farmersdelight:wild_rice already passes via
    mekanism:crushing/biofuel/tall_flowers (tag minecraft:tall_flowers)

Run from anywhere:  python3 tools/gen_recipes.py
"""
import json
from pathlib import Path

BIO_FUEL = "mekanism:bio_fuel"
BLOCK_BIO_FUEL = "mekanism:block_bio_fuel"

# (item, input count, output id, output count)
RECIPES = [
    # Crops and vegetables
    ("cabbage", 1, BIO_FUEL, 2),
    ("tomato", 1, BIO_FUEL, 2),
    ("onion", 1, BIO_FUEL, 2),
    ("rice_panicle", 1, BIO_FUEL, 2),
    ("pumpkin_slice", 1, BIO_FUEL, 2),
    # Leaves and small plant material
    ("cabbage_leaf", 1, BIO_FUEL, 1),
    ("straw", 1, BIO_FUEL, 2),
    ("tree_bark", 1, BIO_FUEL, 1),
    ("rotten_tomato", 1, BIO_FUEL, 2),
    # Mushroom colonies (same output as Mekanism's mushroom_blocks recipe)
    ("brown_mushroom_colony", 1, BIO_FUEL, 4),
    ("red_mushroom_colony", 1, BIO_FUEL, 4),
    # Crates, bags and bales (block bio fuel, like hay_block)
    ("cabbage_crate", 1, BLOCK_BIO_FUEL, 2),
    ("tomato_crate", 1, BLOCK_BIO_FUEL, 2),
    ("onion_crate", 1, BLOCK_BIO_FUEL, 2),
    ("carrot_crate", 1, BLOCK_BIO_FUEL, 2),
    ("potato_crate", 1, BLOCK_BIO_FUEL, 2),
    ("beetroot_crate", 1, BLOCK_BIO_FUEL, 2),
    ("rice_bag", 1, BLOCK_BIO_FUEL, 2),
    ("straw_bale", 1, BLOCK_BIO_FUEL, 2),
    # Dough, crusts, pies and cookies
    ("wheat_dough", 1, BIO_FUEL, 2),
    ("pie_crust", 1, BIO_FUEL, 4),
    ("apple_pie", 1, BIO_FUEL, 7),
    ("sweet_berry_cheesecake", 1, BIO_FUEL, 7),
    ("chocolate_pie", 1, BIO_FUEL, 7),
    ("apple_pie_slice", 1, BIO_FUEL, 2),
    ("sweet_berry_cheesecake_slice", 1, BIO_FUEL, 2),
    ("chocolate_pie_slice", 1, BIO_FUEL, 2),
    # Vanilla cookie crushes 4 -> 3 in Mekanism itself; mirror that ratio.
    ("sweet_berry_cookie", 4, BIO_FUEL, 3),
    ("honey_cookie", 4, BIO_FUEL, 3),
]

OUT_DIR = Path(__file__).resolve().parent.parent / (
    "src/main/resources/data/fd_mekanism_compat/recipe/crushing/biofuel"
)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for item, in_count, out_id, out_count in RECIPES:
        recipe = {
            "type": "mekanism:crushing",
            "input": {"count": in_count, "item": f"farmersdelight:{item}"},
            "output": {"count": out_count, "id": out_id},
        }
        path = OUT_DIR / f"{item}.json"
        path.write_text(
            json.dumps(recipe, separators=(",", ":")) + "\n", encoding="utf-8"
        )
    print(f"wrote {len(RECIPES)} recipes to {OUT_DIR}")


if __name__ == "__main__":
    main()
