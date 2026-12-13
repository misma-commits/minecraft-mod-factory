---
name: animations-particles-vfx
description: Design and implement Minecraft animations, particles and VFX for Bedrock and Java — auras, slash arcs, beams, summon circles, transformations, trails, impact bursts, cinematic ultimates, with mobile performance budgets.
---

# Animations, Particles & VFX

Use `docs/vfx-cookbook.md` for recipes. Core rules:

## Every power, full package
Cast animation (wind-up → strike → recover, 0.3–0.8 s) + particle burst at
cast + trail/aura while active + impact effect + sound hook. Ultimates add a
3-phase timeline: buildup (gathering particles, rising sound, FOV/shake),
climax (the effect at full scale), detonation/finale (burst, ring, fade).

## Animation craft
- Ease in/out; never linear limb motion. Anticipation before big swings.
- Idle = slow breathing (life_time is in SECONDS — scale frequencies to
  breathing rates, not 15 Hz vibration). Legs not splayed at rest.
- First-person and third-person both checked; attachable animations must not
  clip through the camera.
- One-shot animations auto-clear; toggles must turn back ON as reliably as off.

## Particle craft
- Layer: core glow + sparks + smoke/embers + ring. One flat sprite = cheap.
- Color story per power (e.g. anti-magic = black/red, wind = green/white,
  dark = purple/black). Consistent palette across item, aura and impact.
- Motion: initial velocity + drag + gravity sign chosen per effect; spirals
  and orbits via emitter math, not hundreds of manual spawns.
- Budgets: Bedrock mobile ≤ 300 live particles/burst (Medium), Java ≤ 1000.
  Quality presets scale counts, never remove the effect's identity.

## Honest platform limits
Bedrock stock mobile: no GLSL bloom/reflections/motion blur — simulate glow
with emissive PBR textures + additive particles + fog. Java: real shaders are
the user's shader pack's job; the mod provides emissive/particle hooks.
