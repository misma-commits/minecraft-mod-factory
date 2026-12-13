---
name: boss-fight-design
description: Boss fight design that feels like a viral showcase: phases, telegraphs, arena, music/sound, loot and difficulty scaling.
---

# Boss Fight Design

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Fight script: intro title card, Phase I teach, Phase II twist, Phase III enrage, death cinematic.
2. Every attack: telegraph (glow/sound/ground marker) -> strike -> recovery window to punish.
3. Arena matters: pillars, hazards, safe zones, phase-driven arena changes.
4. Health gates per phase so burst damage cannot skip the show.
5. Difficulty scales with player count; solo is beatable with the intended gear.
6. Loot worth repeating: signature weapon/material plus cosmetic trophy.

## Quality gates

- A first-time player understands why they died.
- Phase changes are events (title, sound, color), not silent HP thresholds.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
