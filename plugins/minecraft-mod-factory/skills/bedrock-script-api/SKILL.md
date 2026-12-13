---
name: bedrock-script-api
description: Minecraft Bedrock Script API engineering: stable @minecraft/server, events, tick timelines, entity queries without lag, dynamic properties, scoreboards and commands.
---

# Bedrock Script Api

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Stable APIs only unless the user opts into Beta; pin the module version in the BP manifest.
2. Event-driven first (itemUse, entityHit, chatSend); tick loops only for timelines, throttled with runInterval.
3. Entity queries always bounded (location + maxDistance + type filters); never scan the whole world per tick.
4. Persist player state with dynamic properties; migrate old keys instead of breaking saves.
5. Wrap risky calls (spawnParticle, runCommandAsync) so one failure never kills the ability system.
6. node --check every script; test command fallbacks (!help/!give) exist for every system.

## Quality gates

- Script tick under 2 ms average on a mid-range phone.
- No unhandled promise rejections in chat/command paths.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
