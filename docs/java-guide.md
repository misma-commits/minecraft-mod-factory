# Java guide (Fabric / NeoForge, PC)

## Choose a loader
- **Fabric** — lightweight, fast updates, huge mod ecosystem. Default choice.
- **NeoForge** — successor to Forge; many big content mods. Choose when the
  user names it or needs its ecosystem.

Verify every version (Minecraft, mappings, loader, API) against official docs
for the exact target version — fabricmc.net/develop, neoforged.net. Version
numbers from memory are how builds break.

## Architecture rules
- Server-authoritative gameplay; client-only code (renderers, particles,
  screens, keybinds) never referenced from common code.
- Abilities: keybind → packet → server validates/executes → VFX packet →
  clients render. Cooldowns and energy tracked server-side, synced to HUD.
- Registration via `Registry.register` (Fabric) / `DeferredRegister`
  (NeoForge); datagen for recipes/loot/tags/lang where supported.
- Every item: model JSON + texture + lang entry + creative tab placement.

## Animations & particles
- Mobs: vanilla keyframe animation in entity models; hero items/bosses:
  GeckoLib-style animations if the user accepts the dependency (say so).
- Custom `ParticleType` + client factory for signature effects; tinted
  vanilla particles for generic sparks/smoke.
- Budget: ≤ 1000 live particles per burst on PC; scale with the user's
  particle setting.

## Build & deliver
`./gradlew build` → `build/libs/<modid>-<version>.jar`. Deliver the jar (when
a JDK was available to build it) plus the project, install steps (loader +
`mods/` folder), keybind list, and an in-game test checklist. If no JDK was
available, say the project is uncompiled — never fake a build result.
