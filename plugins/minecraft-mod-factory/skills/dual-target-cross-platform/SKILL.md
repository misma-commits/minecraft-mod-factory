---
name: dual-target-cross-platform
description: Build every mod for BOTH phone and PC from one spec: Bedrock .mcaddon (mobile/console/Windows) plus Java Fabric/NeoForge jar, with feature parity, mapped controls and scaled VFX.
---

# Dual Target Cross Platform

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Write one platform-neutral spec first: content, powers (Normal 1/Normal 2/Ultimate), VFX, balance numbers.
2. Scaffold both targets with tools/dual_target.py (Bedrock + Fabric + NeoForge) from the same item list.
3. Map controls: touch use/sneak-cycle on Bedrock <-> keybinds (R/F/V) on Java; actionbar <-> HUD bar.
4. Scale VFX per device budget, never cut effect identity: same rings, colors, title cards on both.
5. Keep a parity table in the mod README: feature | Bedrock | Java | notes. Any gap is stated plainly with the simulation used.
6. Validate both packages before delivery; ship both files, not one with a promise.

## Quality gates

- No platform is the 'real' version and the other a port afterthought.
- Balance numbers identical unless a platform limit forces a change, documented in the parity table.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
