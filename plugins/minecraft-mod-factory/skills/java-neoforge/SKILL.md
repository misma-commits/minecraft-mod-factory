---
name: java-neoforge
description: Minecraft Java NeoForge development: ModDevGradle, DeferredRegister, event bus, data attachments, networking payloads and building the jar.
---

# Java Neoforge

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Verify NeoForge/Minecraft versions against neoforged.net for the target version.
2. DeferredRegister for items/blocks/entities/particles/sounds; mod constructor wires the event bus.
3. Game events vs mod events kept straight; sidedness checked on every handler.
4. Data attachments for player state (mana, cooldowns) with sync to client.
5. Custom payloads for ability casting and VFX broadcast; server validates everything.
6. ./gradlew build and report the real result; dedicated server run when possible.

## Quality gates

- No client-only class loading on the server thread.
- Payloads versioned and registered in one place.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
