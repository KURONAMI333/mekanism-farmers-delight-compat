# Store metadata — Mekanism & Farmer's Delight Compat

| Field | Value |
|---|---|
| Title | Mekanism & Farmer's Delight Compat |
| Slug | `mekanism-farmers-delight-compat` (same as `displayURL` in `neoforge.mods.toml`) |
| Summary | Turn Farmer's Delight crops, crates and baked goods into Mekanism bio fuel in the Crusher, with 29 recipes. |
| License | All Rights Reserved; modpack distribution allowed. Pick the All Rights Reserved entry in the CF form (its numeric id is not confirmed locally). |
| Class | Mods (CF classId 6) |
| Comments | ON |

## CurseForge categories

| Slot | Category | Reason |
|---|---|---|
| Primary | Addons (426) | The download decision is "can my Farmer's Delight stock go into a Mekanism Crusher", not a standalone feature. The add-on shelf is where players with both host mods look. |
| Additional | Technology (412) | The content is a machine recipe; without a Crusher nothing happens. The recipes produce Mekanism fuel. |

Not proposed: Food (nothing new is eaten; the food becomes fuel), Energy (no generator, fuel value or energy API is added), Farmer's Delight (10754) and Twilight Forest (7669) sub-shelves (leaving the category set at what the download decision is about; whether CF accepts a sub-shelf together with its parent Addons is not confirmed locally), Bug Fixes and Utility & QoL (no screen, command or option).

## Required relations

| Type | Project | CF project id | Reason |
|---|---|---|---|
| Required dependency | Farmer's Delight | 398521 | All 29 recipe inputs are `farmersdelight:*` items, and `neoforge.mods.toml` declares it `type="required"`. |
| Required dependency | Mekanism | 268560 | The recipes are `mekanism:crushing`, and the outputs are `mekanism:bio_fuel` and `mekanism:block_bio_fuel`. |

Farmer's Delight id was read from the CF Core API by slug `farmers-delight`; Mekanism from slug `mekanism` (2026-12-07).

## Notes for the first publish

- No GitHub repository exists for this mod yet, so the body has no Source line. Add the line to the body and the CF Source field when the repo is created.
- Counts in the body were read from `src/main/resources/data/fd_mekanism_compat/recipe/crushing/biofuel/`: 29 recipes, 8 of them producing `mekanism:block_bio_fuel`, and the per-item output counts quoted in the bullets.
- Eight Farmer's Delight items are excluded because Mekanism's own tag-driven recipes already take them (rice via `c:seeds`, six wild crops via `minecraft:small_flowers`, wild rice via `minecraft:tall_flowers`). The body says this in one sentence rather than a table.
- Gallery: at least one image of the Crusher's JEI category with the added recipes, or a craft of a crate into block bio fuel. Not yet produced.
