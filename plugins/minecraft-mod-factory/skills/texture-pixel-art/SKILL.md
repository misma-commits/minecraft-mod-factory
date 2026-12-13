---
name: texture-pixel-art
description: Minecraft texture and image art: generated concept images, spawn egg images, item icons, entity texture painting on UVs, emissive/PBR maps, palette discipline and generated-art iteration.
---

# Texture Pixel Art

Read the repository AGENTS.md and docs/3d-models-images-and-spawn-eggs.md
first. This skill is one of 25; combine it with model-geometry-3d, the
platform skill (bedrock-addon / java-mod) and mod-qa-validator. Default
delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. **Generate the image first.** Concept/reference sheet per creature, boss,
   character and hero item (front/side/back, palette, head close-up), the
   spawn egg image, item icons and pack key art. View every generated image
   and iterate — a melted or off-brief image is regenerated, never shipped
   and never modeled from.
2. **Palette per creature/power**: dominant hue + accent + dark outline,
   identical across concept image, model texture, spawn egg, icon and
   particles. The egg must read as that creature from colors alone.
3. **Spawn egg painting**: egg silhouette, base = body color, spots/stripes
   = markings/accent, highlight for volume, transparent background, 64x64.
   Bedrock spawn_egg base/overlay colors match the painted egg.
4. **Entity texture painting**: eyes with highlights, nose/mouth, markings
   from the concept, top-light shading, darker belly/underside, glow parts.
   Mapped to the geometry UV plan; seams checked on the model, not the PNG.
5. **Icons** readable at 16x16 in inventory and gorgeous at 64x64 in hand.
6. **Emissive/PBR**: texture_set + MER maps for glow under Vibrant Visuals
   (Bedrock); emissive layers for eyes, runes, crystals.
7. **Original assets only** for fan mods; generate original designs, never
   rip textures or copy official art.

## Quality gates

- Concept image, model texture, spawn egg, icon and particles share one
  color story and pattern language.
- No flat single-color or raw-gradient final textures on mobs/heroes.
- Face readable at gameplay distance; no visible UV seams on hero parts.
- Egg image matches the creature it spawns.

## Validate

Run the repo validator/build for the target platform, check every reference
resolves (including egg texture registration), and ship an in-game test
checklist with spawning from the egg. Never claim in-game testing you did
not run.
