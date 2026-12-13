---
name: java-fabric
description: Minecraft Java Fabric development: Loom setup, entrypoints, registries, Fabric API events, data generation and building the jar.
---

# Java Fabric

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Verify Minecraft/Yarn/loader/API versions against fabricmc.net/develop for the target version.
2. Main + client entrypoints separated; client classes never referenced from common code.
3. Registry helper classes per type; creative tab with all content.
4. Fabric API events for ticks, entity load, commands; mixins only when no event exists, documented why.
5. Datagen for models/lang/recipes/loot where practical; generated files committed.
6. ./gradlew build and report the real result; runClient smoke test when possible.

## Quality gates

- Dedicated server starts without client-class crashes.
- No invented version strings anywhere in gradle files.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
