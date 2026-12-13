---
name: magic-grimoire-system
description: Magic systems: grimoires/spellbooks, mana, spell selection, learning/unlocking, elements and signature ultimates per book.
---

# Magic Grimoire System

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. One book = one identity: element, color story, Normal 1 / Normal 2 / Ultimate, passive.
2. Mana/energy with regen rules and HUD; anti-magic style exceptions documented.
3. Selection UX: sneak-cycle + actionbar (Bedrock), keybinds + wheel/HUD (Java).
4. Unlock path: tower/event/crafting/quest; duplicate books convert to upgrade material.
5. Element interactions: water beats fire, anti-magic erases buffs, etc., in one table.
6. Each spell: cast animation, particles, sound, cooldown, balance numbers in the spec.

## Quality gates

- Two grimoires never feel like reskins of each other.
- Ultimate of every book is a named, title-carded moment.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
