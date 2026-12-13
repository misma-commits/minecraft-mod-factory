---
name: bedrock-blocks-ores-worldgen
description: Bedrock custom blocks, ores, trees, structures and world generation: block components, loot, recipes, features and structure placement.
---

# Bedrock Blocks Ores Worldgen

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Blocks: geometry or full cube, material instances, destroy time, explosion resistance, loot table.
2. Ores: generation feature + feature rule with height range and vein size; smelting/blasting recipes.
3. Structures: .mcstructure or script-placed templates with rotation/mirror variants.
4. Custom trees/plants: feature rules with biome filters and density caps for performance.
5. Every block gets lang name, creative menu category, and a survival obtain path.
6. Check chunk-border behavior and that generation does not overwrite player builds near spawn.

## Quality gates

- Ore rarity balanced against vanilla diamond/netherite progression.
- No generation feature runs without a biome/height filter.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
