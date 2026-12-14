---
name: conversion-java-bedrock
description: Recreate an existing mod from its file (.jar/.mcaddon/.mcpack) for phone, computer or both, as faithfully as possible, using all 3D and image skills. Feature catalog, fidelity map, honest impossibles.
---

# Conversion Java Bedrock — recreate a mod from its file

Read the repository AGENTS.md and docs/recreate-a-mod.md first. This skill
is one of 25; combine it with model-geometry-3d, texture-pixel-art,
animations-particles-vfx, bedrock-entities-bosses, weapon-item-design,
armor-equipment-design, boss-fight-design, sound-music-design,
performance-optimization, the platform skill and mod-qa-validator. Default
delivery is dual-target: phone (Bedrock) and PC (Java) from one spec;
single platform only when the user explicitly asks.

## Workflow

1. Inspect the source file first: unzip jar/mcaddon/mcpack, catalog every
   item, block, entity, power, recipe, particle, sound, screen, command,
   model, texture and lang entry. Count files/classes; big mods phase.
2. Fidelity map per feature: native equivalent, simulation, or impossible
   with reason. Ship this table; no silent cuts.
3. Images and 3D with ALL the 3D skills: generated concept/reference image
   per creature/boss/character/hero item matching the original look;
   multi-bone shaped models rebuilt part by part (min 6 bones / 12 cubes
   per mob, bosses far more); painted textures on planned UVs; spawn egg
   with its own image per mob; animations matched to original timing.
   Boxy stand-ins are rejected (docs/3d-models-images-and-spawn-eggs.md).
4. Behavior fidelity: same names, damage, health, cooldowns, energy,
   progression, recipes, drops, boss phases. Controls remapped honestly
   (keybinds <-> touch: use item, sneak+use cycle, actionbar, chat).
5. GLSL shaders -> particles/fog/PBR emissive; custom GUI -> forms/
   actionbar; mixins -> Script API or honest simulation.
6. Assets recreated originally in the same style for public release;
   source assets only for private use or with author permission.
7. Validate the target package (validator checks model/egg/animation
   chain) and deliver installable files + fidelity table + test checklist.

## Quality gates

- User knows exactly what was recreated, simulated and cut, per system.
- Models/textures/eggs match the original's silhouette and color story.
- No claim of 1:1 conversion or in-game testing that did not happen.
