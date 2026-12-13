# Bedrock guide (mobile / console / Windows)

## Deliverable
One `.mcaddon` containing a Behavior Pack (items, entities, scripts,
functions) and a Resource Pack (attachables, geometry, animations, particles,
textures, fog). Tap to import on mobile; enable both packs on a world.

## Versions
`min_engine_version [1,21,0]` covers current releases (including 26.x
numbering). Script API `@minecraft/server` 1.16.0 stable — no Beta APIs, so
the addon works without experimental toggles.

## Controls (touch-first)
| Action | Result |
|---|---|
| Use item (hold screen) | Cast selected ability |
| Sneak + use | Cycle Normal 1 → Normal 2 → Ultimate |
| `!<ns> give` / `!<ns> help` | Chat fallback (cheats on) |
| `!n1` `!n2` `!ult` | Cast directly with item in hand |

Custom on-screen buttons are not possible on stock mobile without Beta APIs.

## Known traps (all hit in real builds)
- `execute in <dimension>` **switches** dimension (Nether 1:8 scaling) — it
  does not test where the player is. Gate dimension VFX in script instead.
- One-shot emote animations loop forever if the triggering property/tag is
  never cleared — auto-clear with a tick driver.
- Animation variables (`variable.attack_time`, gliding speed…) must be
  assigned in `pre_animation`/code or combos never fire.
- `life_time` in animations is **seconds** — idle frequencies must be
  breathing-rate, not per-tick, or the model vibrates.
- Toggle effects must turn back on; periodic effects (footprints, boat
  trails, handheld light) must re-fire on a timer, both hands, all items.
- A full BP `player.json` override is dangerous — prefer attachables/scripts.

## Glow & atmosphere
PBR emissive: `pbr` capability in the RP manifest + `.texture_set.json` +
MER maps (metalness/emissive/roughness). Requires Vibrant Visuals ON.
Biome/weather fog lives in RP `fogs/`; aurora/fireflies/rainbows are particle
systems on timers with quality presets.

## Performance budgets (mid-range phone, Medium default)
- ≤ 300 live particles per burst, ≤ 80 ambient particles around the player
- Script tick < 2 ms average; no per-tick full-world entity scans
- Quality presets Low/Medium/High/Ultra via `/function <ns>/quality_*`

## Validate before shipping
`python3 tools/validate_bedrock.py <dir-or-.mcaddon>` — JSON, manifests,
item↔attachable↔geometry↔texture↔animation↔particle references.
Then test in-game with the checklist the agent ships. Validation proves the
files are correct, not that a power feels right.
