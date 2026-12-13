---
name: conversion-java-bedrock
description: Convert mods between Java and Bedrock: feature cataloging, platform mapping, honest impossibles and simulations, both directions.
---

# Conversion Java Bedrock

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Inspect the source file first (unzip jar/mcaddon, catalog every feature) — never guess contents.
2. Map each feature: native equivalent, simulation, or impossible with reason.
3. GLSL shaders -> particles/fog/PBR emissive; custom GUI -> forms/actionbar; keybinds -> touch controls.
4. Rebuild assets originally; do not redistribute the source mod's textures/models.
5. Keep names/numbers recognizable so players feel at home; document every cut.
6. Validate the target package and ship a feature-parity table.

## Quality gates

- User knows exactly what converted, what simulated, what was cut.
- No claim of 1:1 conversion where the platform cannot do it.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
