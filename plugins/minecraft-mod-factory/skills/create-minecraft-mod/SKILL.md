---
name: create-minecraft-mod
description: Umbrella skill — turn a plain-language mod description into a complete, installable Minecraft mod (Bedrock .mcaddon or Java Fabric/NeoForge) with animations, particles, powers, items and mobs. Use whenever the user asks to create, convert or upgrade a Minecraft mod/addon.
---

# Create Minecraft Mod

Read the repository `AGENTS.md` first and follow it. Workflow:

1. **Intake** — platform (Bedrock/Java), version, device, scope. Defaults in
   AGENTS.md §1. Inspect any uploaded `.jar`/`.mcaddon`/image before planning.
2. **Plan** — content list; per power item: Normal 1 / Normal 2 / Ultimate
   (3-phase cinematic); VFX per power; performance budget; controls.
3. **Route** — Bedrock → `bedrock-addon` skill; Java → `java-mod` skill;
   always apply `animations-particles-vfx`; finish with `mod-qa-validator`.
4. **Build** — scaffold with the repo tools (`tools/scaffold_bedrock.py`,
   `tools/scaffold_java.py`) or the MCP tools (`scaffold_bedrock`,
   `scaffold_java`), then write the real content on top. Original assets only.
5. **Validate & deliver** — validator PASS, package integrity, install steps,
   controls, honest limits, in-game test checklist. Never claim in-game tests
   you did not run.

Quality gates (AGENTS.md §3) are mandatory: hero items/characters look great
(never boxy placeholders), every power has cast animation + particles + impact,
animations referenced actually exist and play.
