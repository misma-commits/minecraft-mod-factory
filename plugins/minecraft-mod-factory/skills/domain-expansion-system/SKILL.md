---
name: domain-expansion-system
description: Domain expansion / arena-replacement ultimates: activation cinematic, transformed arena, guaranteed-hit rules, exit conditions, Bedrock simulation and Java implementation.
---

# Domain Expansion System

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Activation: cast animation, summon circle, flash, title card with the domain name.
2. Arena transform: fog/sky tint, giant translucent structures, floating particles, ambient loop.
3. Rules inside: caster buffs, enemy debuffs, guaranteed-hit or homing spells, domain clash handling.
4. Duration, mana cost, cooldown and exit (sneak+use / keybind) with shatter outro.
5. Bedrock: script-placed structure + fog + particles in a radius, full cleanup on exit.
6. Java: dimension or sky/fog override + generated arena; multiplayer visibility handled.

## Quality gates

- Domain reads instantly from a screenshot: this place is not the overworld.
- Cleanup restores the arena exactly; no leftover blocks or fog.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
