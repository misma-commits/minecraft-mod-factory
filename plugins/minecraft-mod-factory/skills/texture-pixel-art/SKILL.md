---
name: texture-pixel-art
description: Minecraft texture art: item icons, entity textures, emissive maps, PBR MER maps, palette discipline and generated-art iteration.
---

# Texture Pixel Art

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Palette per item/power: dominant hue + accent + dark outline; consistent across icon/model/VFX.
2. Icons readable at 16x16 in inventory and gorgeous at 64x64 in hand.
3. Entity textures mapped to geometry UVs deliberately; seams checked on the model.
4. Emissive/PBR: texture_set + MER maps for glow under Vibrant Visuals (Bedrock).
5. Generate art, view it, iterate — never ship the first flat gradient as final hero art.
6. Original assets only for fan mods; no ripped textures.

## Quality gates

- Icon, model texture and particles share one color story.
- No visible UV seams on hero items.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
