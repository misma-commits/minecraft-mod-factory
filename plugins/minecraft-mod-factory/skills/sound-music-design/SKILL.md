---
name: sound-music-design
description: Sound design for mods: cast/impact/ambient layers, boss music hooks, silence beats, volume mixing and original audio only.
---

# Sound Music Design

Read the repository AGENTS.md first. This skill is one of 25; combine it with the platform skill (bedrock-addon / java-mod), animations-particles-vfx and mod-qa-validator. Default delivery is dual-target: phone (Bedrock) and PC (Java) from one spec.

## Workflow

1. Layer per power: charge rise, cast whoosh, impact thump, aftermath ambience.
2. Silence beat before ultimates and boss phase changes.
3. Vanilla sound reuse with pitch/volume variation before adding custom files.
4. Custom sounds: original or properly licensed only; file size budget for mobile packs.
5. Distance attenuation so other players hear spectacle without ear damage.
6. Music hooks for boss/domain with fade in/out, never abrupt cuts.

## Quality gates

- Eyes closed, you can still tell which power was cast.
- No sound clips or distorts at full volume.

## Validate

Run the repo validator/build for the target platform, check every reference resolves, and ship an in-game test checklist. Never claim in-game testing you did not run.
