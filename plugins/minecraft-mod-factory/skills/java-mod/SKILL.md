---
name: java-mod
description: Build Minecraft Java mods with Fabric or NeoForge — Gradle project, items/blocks/entities registration, abilities with keybinds and networking, custom particles, animations, data generation, building the .jar.
---

# Java Mod (Fabric / NeoForge)

## Start
Scaffold with `tools/scaffold_java.py --loader fabric|neoforge`, then replace
every version placeholder by verifying current versions against official docs
(Fabric: fabricmc.net/develop; NeoForge: neoforged.net) for the user's exact
Minecraft version. Never invent version strings from memory.

## Architecture
- Common logic server-authoritative; client code (rendering, particles,
  screens, keybinds) in client entrypoints/packages only. Never reference
  client classes from common code — it crashes dedicated servers.
- Registration: Fabric `Registry.register` / NeoForge `DeferredRegister`.
  One registry class per type (items, blocks, entities, particles, sounds).
- Abilities: keybind (client) → packet → server validates + executes →
  broadcast VFX packet → clients spawn particles/play animations.
- Data: recipes, loot tables, tags, lang via datagen where the loader supports
  it; hand-written JSON otherwise. Every item gets model + texture + lang entry.
- Animations: vanilla entity animation for mobs; GeckoLib-style keyframe
  animations for hero items/bosses when the user accepts the dependency —
  state the dependency plainly.
- Particles: custom `ParticleType` + client factory; reuse vanilla types with
  tint/scale when they already look right.

## Quality gates
Hero items: shaped models (Blockbench-style JSON), layered textures, idle +
swing + cast animations. Powers: cast animation, particle trail, impact,
sound. Bosses: phases, telegraphed attacks, boss bar.

## Build & validate
`./gradlew build` when a JDK is available; report the real result. No JDK →
say the project is uncompiled and give exact build steps. Deliver the project
zip (and `.jar` when built), install steps (mods folder + loader), controls,
and an in-game test checklist.
