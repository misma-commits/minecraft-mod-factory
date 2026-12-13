---
name: bedrock-entities-bosses
description: Bedrock custom entities and bosses: behavior components, entity geometry/animations, boss phases, telegraphed attacks, loot and spawn rules.
---

# Bedrock Entities Bosses

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Design the fight first: phases, telegraphs, weak points, arena needs (see boss-fight-design).
2. BP entity JSON: health, movement, attack, knockback resistance, boss bar component where supported.
3. RP: geometry with named bones for rings/wings/jaws, idle/attack/hurt/death animations, render controllers.
4. Phase logic in Script API on health thresholds; title cards + sound on every phase change.
5. Spawn egg + summon command + natural spawn rules with caps so the world is not flooded.
6. Loot table + experience; test despawn/persistence behavior.

## Quality gates

- Boss readable at 30 blocks: silhouette, glowing core, phase color change.
- Every attack telegraphed at least 0.6 s before damage.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.

## Model, image and spawn egg (mandatory)

Follow docs/3d-models-images-and-spawn-eggs.md. Every entity starts from a
generated concept image (reference sheet), gets a multi-bone shaped 3D
geometry (minimum 6 bones / 12 cubes, validator-enforced), a painted
texture, idle/walk/attack animations, and a spawn egg: client entity
spawn_egg base/overlay colors matching a painted egg PNG registered in
item_texture.json, is_spawnable true, lang for mob + egg. Boxy placeholder
mobs are rejected and redone. tools/scaffold_bedrock.py --mobs generates
this whole chain as a starting rig to reshape to the concept image.
