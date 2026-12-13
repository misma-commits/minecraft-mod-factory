# Example spec — Cosmic boss + Domain expansion

> Original design inspired by the spectacle style of viral Minecraft mod
> showcases (cosmic bosses, domain expansions, black-hole events).
> All assets original; no copied models, textures, music or names.

## The prompt (copy-paste)

```text
Using Minecraft Mod Factory (read AGENTS.md and docs/cinematic-spectacle.md),
create a cosmic boss mod: a giant hovering boss with rotating rings and a
glowing core, 3 named phases, planet-cracking attacks, title cards, and a
player domain-expansion ultimate that transforms the arena into a crystalline
ice dimension. Bedrock .mcaddon for mobile, quality presets, animations and
particles on everything.
```

## Design the agent should produce

### The boss — "The Net of Stars" (original)
- 24-block hovering entity, purple/blue mechanical rings rotating on
  independent bones, red glowing core, golden mandala particle rings.
- **Phase I — Arrival**: spawn title card, sky darkens (fog), meteor rain
  telegraphed by ground circles, ring shockwaves.
- **Phase II — Shattering**: glass-shard volleys, gravity wells that pull
  the player, arena floor cracks glow, core exposed after each volley.
- **Phase III — Last Rite**: enrage — beam sweeps, black-hole pull toward
  the core, mandala barrage, planet-crack backdrop VFX, final detonation
  with crater aftermath and loot shower.
- Boss bar, phase title cards, sound design: charge → silence → impact.

### Player ultimate — Crystalline Domain
- Cast: summon circle + flash + title card; arena becomes dark-blue crystal
  domain (fog swap, translucent crystal/flower structures, floating
  particles, ambient chime loop).
- Inside: ice spells guaranteed-hit, movement speed +, Warden-like guardians
  can be summoned. Exit: sneak + use, shatter outro.
- Bedrock: script-placed structure + fog + particles in a 24-block radius,
  cleaned up on exit. Java: dimension or sky/fog override + generated arena.

### Cosmic event item — Singularity Core
- Use: sky darkens, orange accretion ring ignites above the arena, entities
  and debris spiral in for 6 s, then detonation + crater (terrain damage
  optional toggle), embers rain for 60 s.

### Budgets
Medium (mid-range phone): ≤300 particles/burst, boss timeline on tick
schedule, quality presets scale meteor/shard counts. Ultra adds denser
mandalas and longer aftermath.
