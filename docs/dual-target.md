# Dual-target: phone AND computer, always

A mod that only works on one platform loses half its players. Minecraft Mod
Factory therefore builds **both by default**, from one spec:

- **Phone** (and console/Windows): Bedrock `.mcaddon`, touch controls,
  Script API abilities, mobile performance budgets.
- **Computer**: Java mod project (Fabric and NeoForge), keybinds, HUD,
  server-authoritative multiplayer.

The user can still ask for only one platform. If they do not specify, they
get both.

## One spec, two builds

```bash
python3 tools/dual_target.py --name "Black Clover Grimoires" \
  --namespace bcg --items demon_slayer,wind_grimoire,dark_grimoire \
  --out ./black-clover-dual
# -> bedrock-phone/  java-pc-fabric/  java-pc-neoforge/  PARITY.md
```

The spec is platform-neutral: content list, powers (Normal 1 / Normal 2 /
Ultimate), VFX identity, balance numbers. Each platform implements the spec
with its native tools; neither is a port of the other.

## Parity rules

| Aspect | Bedrock (phone) | Java (PC) |
|---|---|---|
| Controls | Use = cast, sneak+use = cycle | Keybinds R/F/V |
| Feedback | Actionbar + title cards | HUD bar + title overlay |
| VFX counts | Medium budget, presets | Higher budget, particle setting |
| Domain/ultimate | Fog + script arena simulation | Dimension or sky override |
| Multiplayer | Realms/LAN, script authority | Dedicated server, packet authority |
| Install | Tap the .mcaddon | Jar into mods/ folder |

- Same names, same numbers, same color stories on both sides.
- Any feature gap goes in `PARITY.md` with the simulation used. No silent cuts.
- Validation runs on both packages before delivery.
- The 100-agent team includes a dual-target coordinator whose only job is
  this parity table.
