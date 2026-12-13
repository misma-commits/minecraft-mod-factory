---
name: armor-equipment-design
description: Armor sets and equipment with set bonuses, attachable models, trims, wings/capes and transformation visuals.
---

# Armor Equipment Design

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Full set identity: helmet/chest/legs/boots share palette and motif; each piece readable alone.
2. Attachable geometry fitted to player bones; no clipping in sneak/swim/fly poses.
3. Set bonuses that change gameplay (dash, aura, spell discount), not only armor points.
4. Wings/capes/horns as attachables with flap/idle animations and particle trails.
5. Crafting/upgrade path and repair material defined; durability balanced to tier.
6. Transformation armor swaps with VFX, never a naked frame between sets.

## Quality gates

- Armor looks good from front, side and back screenshots.
- Set bonus documented in item lore.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
