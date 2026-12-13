---
name: mod-qa-validator
description: QA for Minecraft mods before delivery — JSON/reference validation, script syntax, package integrity, animation wiring, performance budget check, honest test reporting and in-game checklist.
---

# Mod QA Validator

Run before every delivery; report results verbatim, fix failures, re-run.

1. **Files**: every JSON parses; manifests have unique UUIDs and correct
   dependencies; lang keys cover every item/block/entity.
2. **References**: item ↔ attachable ↔ geometry ↔ texture ↔ animation ↔
   particle all resolve. No orphan files, no dead animations, no controller
   pointing at a missing animation.
3. **Code**: `node --check` all Bedrock scripts; Java compiles or is honestly
   reported uncompiled with build steps.
4. **Package**: zip integrity test; correct root layout (BP/RP folders at the
   top of the `.mcaddon`, not nested one level too deep).
5. **Behavior traps** (learned the hard way):
   - `execute in <dimension>` switches dimension — not a test.
   - One-shot emotes/properties must auto-clear, not loop forever.
   - Toggle effects must re-enable; periodic effects must re-fire.
   - Variables used in animations (attack_time, gliding speed…) must actually
     be assigned in pre_animation/code.
   - Idle frequencies scaled to seconds, not per-tick.
6. **Performance**: particle counts within budget; no per-tick world scans;
   quality presets present for heavy VFX.
7. **Honesty**: state what was NOT tested (in-game feel, FPS on the user's
   phone, multiplayer) and ship a numbered in-game test checklist.
