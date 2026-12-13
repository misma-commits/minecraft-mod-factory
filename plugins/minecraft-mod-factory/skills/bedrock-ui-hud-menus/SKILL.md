---
name: bedrock-ui-hud-menus
description: Bedrock player-facing UI without Beta APIs: actionbar systems, title cards, forms (ActionForm/ModalForm), scoreboard sidebars and chat menus.
---

# Bedrock Ui Hud Menus

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Actionbar for live state (selected ability, mana, cooldown) with color codes, throttled updates.
2. Title cards for ultimates, boss phases and transformations, timed to the climax beat.
3. Server forms for shops, skill trees and settings when the Script API version supports them.
4. Scoreboard sidebar for persistent counters (kills, souls, level) with clean display names.
5. Chat commands as the universal fallback menu (!help lists everything).
6. Never promise custom on-screen buttons on stock mobile; design touch controls instead.

## Quality gates

- UI text short enough to read mid-fight on a phone screen.
- Every menu reachable by touch and by chat command.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
