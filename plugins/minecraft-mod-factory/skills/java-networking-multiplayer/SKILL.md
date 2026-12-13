---
name: java-networking-multiplayer
description: Java mod multiplayer correctness: client-server packets, server authority, sync, anti-cheat validation and dedicated-server testing.
---

# Java Networking Multiplayer

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Every ability: keybind (client) -> intent packet -> server validates (cooldown, mana, range) -> executes -> VFX packet to nearby clients.
2. Never trust client positions/damage; recompute on the server.
3. Sync HUD state (mana/cooldowns) with throttled update packets, not per-tick spam.
4. Test on a dedicated server with two clients when possible; single-player hides sidedness bugs.
5. Graceful behavior when a player joins mid-boss-fight or mid-domain.
6. Document required server config and whether the mod is required on both sides.

## Quality gates

- A hacked client cannot cast without cooldown/mana.
- No packet handler touches client classes on the server.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
