---
name: bedrock-addon
description: Build Minecraft Bedrock addons (.mcaddon) for mobile/console/Windows — BP+RP, Script API abilities, attachables, geometries, animations, particles, fog, PBR emissive textures, touch controls, performance budgets for phones.
---

# Bedrock Addon

## Package shape
One `.mcaddon` = Behavior Pack + Resource Pack zipped together, each with its
own `manifest.json` (fresh UUIDs, BP depends on RP). `min_engine_version`
`[1,21,0]` unless the user runs older. Script API: `@minecraft/server` stable
(1.16.0 line) — no Beta APIs unless the user explicitly opts in.

## Controls that work on touch
- Use item (hold screen) = cast selected ability.
- Sneak + use = cycle Normal 1 → Normal 2 → Ultimate; actionbar shows the
  current selection with color codes.
- Chat-command fallback always: `!<ns> help`, `!<ns> give`, `!<ns> list`,
  plus `!n1` / `!n2` / `!ult` with item in hand.
- No custom on-screen buttons on stock mobile — say so, don't fake it.

## Content rules
- Items: BP item JSON + RP attachable + geometry + texture + animations.
  Hero weapons get shaped multi-part geometry and layered 64×64 textures.
- Powers in Script API: raycast/direction math for projectiles and dashes,
  `spawnParticle` bursts, `applyDamage`, effects, `camera.shake` via
  `camerashake` command, sounds via `playsound`. Cooldowns configurable;
  zero-cooldown only when the user asks.
- Ultimates: 3 phases on a tick timeline (buildup 0–30t, climax 30–70t,
  detonation 70–100t) with escalating particles.
- Dimension checks: `execute in <dimension>` SWITCHES dimension in Bedrock —
  it does not test the player's dimension. Gate dimension VFX by nearby
  signature blocks or script dimension id instead.
- Emotes/one-shot animations must auto-clear (tags + tick driver), never loop
  forever because a property was never reset.
- Handheld light / aura ticks: fire every few ticks, both hands, all relevant
  items — not once on entry, not blinking 2s on / 8s off.
- Glow: PBR emissive via `pbr` capability + `.texture_set.json` + MER maps;
  tell the user Vibrant Visuals must be ON. Fog per biome/weather in RP `fogs/`.

## Performance (mobile default)
≤ 300 live particles per burst, script tick < 2 ms avg, no per-tick world
scans, quality presets Low/Medium/High/Ultra via `/function <ns>/quality_*`.
Medium is the default for mid-range phones.

## Validate
`tools/validate_bedrock.py <dir-or-mcaddon>` must PASS; `node --check` every
script; zip-test the `.mcaddon`. Ship an in-game checklist; never claim you
tested inside Minecraft when you didn't.
