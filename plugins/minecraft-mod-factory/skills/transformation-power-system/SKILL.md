---
name: transformation-power-system
description: Transformations and power-ups: aura spirals, form changes, flight, stat changes, timers, mastery levels and cinematic reveals.
---

# Transformation Power System

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Buildup: aura spiral accelerates, ground glow, rising sound, silence beat, flash, reveal title.
2. Form identity: silhouette change (wing, horns, armor), new color story, new particle trail.
3. Gameplay delta: speed/flight/damage/abilities change, not only visuals.
4. Timer or energy drain with HUD feedback; forced exit has a tired/debuff state.
5. Mastery levels unlock longer duration and new techniques.
6. Multiplayer: other players see the full transformation, not a pop-in.

## Quality gates

- Transformation moment is screenshot-worthy every time.
- Exit state never leaves the player falling to death without warning.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
