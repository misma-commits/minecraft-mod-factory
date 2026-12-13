# Example spec — Black Clover: Grimoires (fan mod)

> Unofficial fan project spec. All textures, models, animations and sounds
> must be original creations inspired by the series — no ripped assets.
> Not affiliated with Mojang, Microsoft, Shueisha or Studio Pierrot.

## The prompt (copy-paste this to your agent)

```text
Using Minecraft Mod Factory (read AGENTS.md), create a Black Clover mod with
Asta's swords and every grimoire from seasons 1 and 2 — Asta, both of Yuno's
grimoires, Yami, and the other captains. Bedrock .mcaddon for mobile,
touch controls, animations and particles on every spell. Each grimoire:
Normal 1, Normal 2 and a cinematic Ultimate. Original assets only.
```

## Design the agent should produce

### Core system — Grimoires
- Each character = one grimoire item (3D attachable book that levitates and
  opens with a summon-circle VFX when equipped/used).
- Use = cast selected spell; sneak+use = cycle Normal 1 → Normal 2 → Ultimate;
  actionbar shows spell name; mana bar on actionbar, regen over time
  (Asta has no mana — anti-magic instead).
- Grimoire tower event / `!bc give` command to obtain grimoires in creative;
  survival: craft with book + magic crystal ore added by the mod.

### Asta — Anti-Magic (five-leaf grimoire)
- Swords as separate items, summoned from the grimoire: Demon-Slayer (huge
  broadsword, shaped geometry), Demon-Dweller (absorbs and fires back magic),
  Demon-Destroyer (erases effects/buffs), Demon-Slasher (katana, long-range
  anti-magic slash).
- Normal 1: Black Slash — black/red arc projectile. Normal 2: sword dash
  with afterimage trail. Ultimate: Black Asta transformation — one wing,
  black/red aura spiral, flight, massive slash finisher (3-phase cinematic).

### Yuno — Wind + Star (two grimoires)
- Wind grimoire: Normal 1 wind blades (green/white arcs), Normal 2 tornado
  that lifts enemies, Ultimate: Spirit Dive — Sylph fusion, wind aura,
  flight, Spirit Storm beam.
- Second grimoire (star magic): teleport markers (place star, blink to it),
  star rain ultimate with summon circles in the sky.

### Yami — Dark Magic
- Katana + dark grimoire. Normal 1: dark slash wave (purple/black).
  Normal 2: Black Hole — pulls enemies in. Ultimate: Dimension Slash —
  screen-wide cut line, huge damage, slow-motion buildup.

### Captains & season 1–2 grimoires (phase 2)
Nozel (mercury), Fuegoleon (fire/lion), Charlotte (briars), Jack (severing),
Dorothy (dream world), Rill (paint), Kaiser (vortex), William (world tree),
Julius (time — freeze simulation), plus Noelle (water dragon), Luck
(lightning boots/gloves), Magna (fireballs), Vanessa (thread/fate cat),
Finral (portals), Gauche (mirror), Charmy (cotton/food), Gordon (poison),
Grey (transformation), Henry (base control). Each: Normal 1 / Normal 2 /
Ultimate with signature color story and particles.

### VFX identity per character
Anti-magic black/red · wind green/white · dark purple/black · water blue ·
lightning yellow · fire orange · time gold. Summon circle + pillar on
grimoire open; aura spiral on transformations; slash arcs on sword skills.

### Bedrock budgets
Medium default for mid-range phones: ≤300 particles/burst, mana/actionbar
updates throttled, quality presets via `/function bc/quality_*`.

### Java variant
Same content, keybinds (R/F/V), mana HUD bar, GeckoLib-style grimoire and
sword animations, server-authoritative spells.
