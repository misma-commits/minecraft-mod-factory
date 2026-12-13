---
name: performance-optimization
description: Performance budgets and optimization for phone and PC: particle counts, script tick, entity caps, quality presets and FPS testing.
---

# Performance Optimization

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Budgets: Bedrock mobile Medium <=300 particles/burst, script tick <2 ms; Java <=1000/burst.
2. Quality presets Low/Medium/High/Ultra scale counts, never remove effect identity.
3. Profile before optimizing: which system eats the tick (queries, particles, entities)?
4. Bounded queries, throttled loops, object reuse in hot paths.
5. Entity/particle caps with graceful degradation under load.
6. FPS checklist on the target device class; report measured numbers, not vibes.

## Quality gates

- Mid-range phone holds playable FPS during the biggest ultimate.
- Presets switchable in-game without restart where possible.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
