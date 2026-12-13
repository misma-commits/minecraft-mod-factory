---
name: model-geometry-3d
description: 3D models for Minecraft: Bedrock geometry/attachables and Java item/entity models, bone rigs, pivots, UV layout and animation-ready structure.
---

# Model Geometry 3D

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Blockbench-style thinking: named bones (root, blade, guard, wing_l...), sane pivots for animation.
2. Shaped multi-part geometry for hero items; cubes only where cubes belong.
3. UV layout planned before texturing; texture size matches detail (64/128/256).
4. Visible bounds set so models do not vanish at screen edges.
5. Attachable fit checked in first person, third person, sneak, swim and elytra poses.
6. Polygon budget per platform: mobile entities lean, hero items can spend more.

## Quality gates

- Model reads from silhouette alone.
- No z-fighting faces or inverted cubes.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
