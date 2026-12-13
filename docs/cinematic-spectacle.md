# Cinematic spectacle standard

The bar for this factory is the mods that break the internet: cosmic-scale
bosses, domain expansions that replace the world, black holes that eat the
landscape. When a user asks for an ultimate, a boss or a transformation,
build to this standard — not a damage number with sparks.

## The three spectacle archetypes

### 1. Cosmic event (black hole / planet-scale)
- Camera language: pull-back reveal, sky replacement (fog + stars + a huge
  emissive body in the sky), world blocks/particles pulled toward the center.
- Timeline: calm → sky darkens → accretion disk ignites (orange ring
  particles + glow) → gravity pull (entities and debris spiral in) →
  detonation → crater aftermath with broken pillars and falling embers.
- Bedrock: fog color shift, giant particle ring, script gravity on entities,
  explosion with `breaksBlocks` only if the user wants terrain damage.
  Java: custom sky renderer hooks + entity gravity + block destruction pass.

### 2. Cosmic boss (multi-phase)
- Boss is HUGE (10–30 blocks), hovers, has rotating rings/mandalas (geometry
  bones or particle rings), glowing core weak point, title card on spawn.
- Phases with names on screen (Phase I/II/III + technique name), each phase:
  new attack pattern, arena changes, music/sound shift, color story change.
- Attacks are telegraphed: charge glow → beam/rain/shards → impact rings.
  Planet-crack / glass-shard VFX for reality-breaking attacks.
- Boss bar + phase announcements; enrage phase is faster and denser, never
  just "more HP".

### 3. Domain expansion (world replacement)
- Activation: cast animation + summon circle + flash + title card.
- The domain: fog + sky tint + giant translucent structures (crystals,
  flowers, pillars) + floating particles + ambient sound loop. Inside,
  the caster's spells are guaranteed-hit or massively buffed.
- Exit: sneak + use (Bedrock) / keybind (Java), with a shatter/fade outro.
- Bedrock simulation: fog swap + particle architecture + structure blocks
  placed/removed by script in an arena radius; never promise a real
  dimension swap on stock mobile. Java: real dimension or client sky/fog
  override + structure generation.

## Shared cinematic toolkit
- **Title cards**: technique/boss/phase name, big, centered, timed with the
  climax beat. Bedrock `title` command / Java HUD overlay.
- **Camera**: shake scaled by distance, FOV kick on transformation, slow
  push-in during buildup where the platform allows; always skippable.
- **Sound design**: rising charge, silence beat, impact, aftermath ambience.
  Silence before the hit is what makes it feel expensive.
- **Color story**: one dominant hue + one accent per spectacle, consistent
  across boss, particles, fog and UI.
- **Aftermath**: craters, embers, cracked ground, fading rings — the world
  should remember what happened for at least a minute.

## Performance honesty
Spectacle ≠ lag. Layer counts scale by quality preset (Low/Medium/High/
Ultra); the identity (ring, core, title, phases) survives at Low. Script
timelines on tick schedules, no per-tick world scans, particle budgets from
AGENTS.md. State plainly what stock Bedrock mobile simulates vs what Java
does natively.
