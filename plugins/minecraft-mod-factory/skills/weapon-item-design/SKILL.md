---
name: weapon-item-design
description: Design hero weapons and items players fall in love with: shaped 3D models, layered textures, idle/swing/cast animations, rarity feel and balance.
---

# Weapon Item Design

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Silhouette first: the weapon reads at a glance in hand, on ground and in inventory icon.
2. Shaped geometry (blade, guard, grip, pommel, runes) — never a flat recolored vanilla sword as final.
3. Layered 64x64+ textures: base material, edge highlight, glow runes, wear. Generate, review, iterate.
4. Animations: idle bob/sway, swing arc, cast wind-up, ultimate raise. First and third person checked.
5. Stats with identity: damage/speed/reach tradeoffs, one signature passive, upgrade path.
6. Name, lore line and rarity color that match the power fantasy.

## Quality gates

- Main character weapons pass the 'screenshot test': would a player post this?
- No boxy placeholder geometry ships as final.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
