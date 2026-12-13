---
name: cosmic-events-black-holes
description: Cosmic-scale events: black holes, meteors, planet cracks, sky replacement, gravity pull, crater aftermath — spectacle within performance budgets.
---

# Cosmic Events Black Holes

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Timeline: calm -> sky darkens -> event ignites -> gravity/impact -> detonation -> aftermath.
2. Accretion ring / meteor trail / crack glow built from layered particles + emissive geometry.
3. Gravity: script pull on entities and debris with spiral motion; players can escape with effort.
4. Terrain damage is a toggle the user chooses; default off in survival worlds.
5. Aftermath persists: crater, embers, broken pillars, fading rings for at least a minute.
6. Quality presets scale debris/particle counts; identity survives at Low.

## Quality gates

- Event visible and readable from 100 blocks away.
- No permanent world damage without explicit user choice.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
