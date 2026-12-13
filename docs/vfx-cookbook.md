# VFX cookbook — animations & particles that look expensive

Recipes for Bedrock (particle JSON + Script API) with Java equivalents.
Counts are Medium preset (mid-range phone); Low = ×0.4, High = ×1.6, Ultra = ×2.5.

## Layering rule
Every effect = **core glow + sparks + smoke/embers + ring**. One flat sprite
always looks cheap. Color story per power, consistent across item, aura,
trail and impact.

## Aura (transformation / power-up)
- Rising spiral: emitter at feet, particles orbit radius 0.8→0.3 while
  rising 2.2 blocks, lifetime 0.8 s, 60/s. Additive material.
- Ground ring pulsing every 0.5 s + occasional lightning-ish spark bursts.
- Java: custom particle with orbital motion in the particle tick.

## Slash arc (sword skills)
- Fan of 24 particles along a 120° arc in the view plane over 0.15 s,
  stretched billboards, white core → colored edge, fast fade.
- Pair with cast animation (wind-up 0.18 s, strike 0.16 s, recover 0.2 s)
  and a whoosh sound hook.

## Beam (kamehameha-style / magic cannon)
- Core cylinder of dense glow particles along the ray (every 0.5 blocks),
  outer spiral wrapping it, charge sphere growing at the hands during
  buildup, impact burst + ring + camera shake at the end point.
- Damage ticks while active; blocks optionally destroyed only if user asks.

## Summon circle (grimoires, rituals)
- Flat ring particles on the ground (radius 2), rotating rune ticks
  (short-lived bright points on the ring), vertical light pillar of rising
  particles, book/item levitates with idle bob animation.
- Perfect for grimoire opening: circle → pillar → burst → item appears.

## Transformation
- Phase 1 buildup: aura spiral accelerates, ground cracks glow (dark
  particles), rising sound. Phase 2 flash: white burst + FOV kick.
  Phase 3 reveal: new aura color, slow ring pulses, title text.

## Domain / Ultimate (3-phase cinematic)
- 0–30 t buildup: gathering particles converge on the caster, sky/fog tint
  where possible, sound rises.
- 30–70 t climax: the effect at full scale (explosion, beam, summon,
  time-freeze simulation via slowness + desaturated fog).
- 70–100 t detonation: final burst, expanding ring, debris/embers fall,
  camera shake decays, title/actionbar shows the technique name.

## Trails (projectiles, dashes, flight)
- Spawn every tick at the moving point, lifetime 0.4 s, size shrinking,
  color fading to transparent. Dash = afterimage ghosts (attachable copies
  are expensive — particle silhouettes read better on mobile).

## Impact burst
- 40 particles radial + 12 sparks with gravity + ring flat on ground +
  brief light flash (emissive particle, additive). Screen shake scaled by
  distance on Bedrock via `camerashake`.

## Ambient life (shader-pack feel on Bedrock)
Fireflies (slow drifting glow, night), falling leaves (sway + spin, land
flat on water), boat wake V-trail, waterfall spray + foam, lava bubbles with
pops throwing droplets, double rainbow, aurora curtains, geese in V.
All timer-driven with quality presets; ambient ≤ 80 particles around player.

## Performance guardrails
- Reuse particle definitions; tint via emitter parameters where possible.
- No per-tick world scans to place ambient effects — sample around players.
- If FPS drops, cut counts before cutting layers: identity survives at Low.
