---
name: model-geometry-3d
description: 3D models for Minecraft from generated concept images: creature/boss/character modeling, bone rigs, shaped geometry, UV layout, spawn eggs, Bedrock geometry/attachables and Java entity/item models. Anti-boxy quality standard.
---

# Model Geometry 3D

Read the repository AGENTS.md and docs/3d-models-images-and-spawn-eggs.md
first. This skill is one of 25; combine it with texture-pixel-art,
animations-particles-vfx, the platform skill (bedrock-addon / java-mod) and
mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC
(Java) from one spec.

## The rule

No mob, boss, character or hero item ships without: (1) a generated concept
image, (2) a real multi-bone 3D model built from that image, (3) a painted
texture on planned UVs, (4) animations, and (5) for mobs, a spawn egg with
its own image. A boxy placeholder model is a failed deliverable, not a
starting point to ship.

## Workflow

1. **Image first.** Generate a reference sheet (front/side/back, neutral
   pose, plain background, exact palette, head close-up) plus the spawn egg
   image and item icons. Inspect the image; regenerate until the creature
   looks right. No image generation available: say so and write a detailed
   visual spec instead — never skip design silently.
2. **Bones and pivots.** Root, body, head, jaw, ears/horns, jointed legs/arms
   (upper + lower + paw/hand), segmented tail, wing bones, fins, spikes.
   Pivots where joints bend; names the animator can use.
3. **Shaped geometry.** Tapered torso, head with snout/muzzle and brow,
   angled cubes for ears, fins, claws, spikes, membranes, blade edges.
   Minimum 6 bones / 12 cubes for a normal mob (validator-enforced);
   bosses and heroes far more. Match the concept image proportions.
4. **Silhouette test.** Recognizable from outline alone, front/side/back,
   at gameplay distance on a phone screen. If not, reshape before texturing.
5. **UV plan with the geometry.** Face, body, belly, limbs, tail, wings get
   deliberate texture space; 64x64 minimum, 128x128 for bosses/heroes.
6. **Spawn egg.** Egg image in the creature's colors/pattern; Bedrock client
   entity spawn_egg base/overlay colors + egg PNG in item_texture.json +
   is_spawnable; Java spawn egg item with the painted texture.
7. **Fit checks.** Visible bounds set; attachables checked in first person,
   third person, sneak, swim, elytra; entity checked spawned from its egg.
8. **Performance.** Mobile budget: lean cubes, one texture per entity,
   detail from shape + painting, not cube count.

## Quality gates

- Model matches the approved concept image; art-director sign-off.
- No single-box bodies, no flat single-color textures, no unreadable faces.
- No z-fighting faces, inverted cubes or UV seams on hero parts.
- Spawn egg recognizable as that creature; egg actually spawns it.
- Animations (idle/walk/attack) reference real bone names and play.

## Validate

Run tools/validate_bedrock.py (it checks the mob chain: behavior entity,
client entity, geometry minimums, texture, animations, spawn egg), check
every reference resolves, and ship an in-game test checklist including
spawning from the egg. Never claim in-game testing you did not run.
