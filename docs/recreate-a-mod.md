# Recreate an existing mod from its file

Yes: send the mod file (`.jar`, `.mcaddon`, `.mcpack`, `.zip`) and say which
version you want — phone (Bedrock), computer (Java), or both (the default).
The agent recreates it as faithfully as the target platform allows, using
every relevant skill, including all the 3D and image skills.

## Workflow (mandatory)

1. **Inspect the file first.** Unzip it. Catalog everything before writing
   code: items, blocks, entities/bosses, powers/abilities, recipes, loot,
   worldgen, particles, sounds, screens/HUD, commands, config, lang entries,
   models and textures. Count files and classes; a 3,000-file mod is a
   phased recreation, not a one-message copy. Never guess contents.
2. **Fidelity map.** For every cataloged feature, mark: native equivalent on
   the target, simulation (closest honest equivalent), or impossible with
   the reason. This table ships with the delivery — no silent cuts.
3. **Images and 3D, all skills.** Follow
   docs/3d-models-images-and-spawn-eggs.md and activate model-geometry-3d,
   texture-pixel-art, animations-particles-vfx, bedrock-entities-bosses /
   java entity skills, weapon-item-design, armor-equipment-design,
   boss-fight-design, sound-music-design and performance-optimization:
   - Generate a concept/reference image for every creature, boss, character
     and hero item, matching the original's look (silhouette, palette,
     markings) from its textures/models/screenshots.
   - Rebuild each 3D model part by part: bones, pivots, shaped geometry,
     proportions and silhouette faithful to the original; minimum 6 bones /
     12 cubes per mob, bosses far more. Boxy stand-ins are rejected.
   - Paint textures onto planned UVs in the original color story; face,
     eyes, markings, glow/emissive parts.
   - Every mob gets its spawn egg with its own image in the creature's
     colors and pattern, on phone and computer.
   - Animations matched to the original's timing and poses (idle, walk,
     attack, hurt, death, phase changes), particles and sounds recreated
     with the same identity, scaled to the device budget.
4. **Behavior fidelity.** Same names, numbers and rules where the platform
   allows: damage, health, cooldowns, energy, mastery/progression, recipes,
   drops, spawn rules, boss phases and telegraphs. Controls remapped
   honestly: Java keybinds become touch-friendly Bedrock controls (use item,
   sneak+use to cycle, actionbar, chat fallback) and vice versa.
5. **Honest impossibles.** GLSL shaders, custom GUIs, mixins and other
   platform-locked systems cannot convert 1:1 to stock Bedrock mobile;
   simulate with particles, fog, PBR emissive, camera shake, forms and
   actionbar, and say exactly what changed. On Java, most systems can be
   rebuilt natively.
6. **Assets and rights.** Recreate assets originally in the same style for
   public releases. Reusing the source mod's own textures/models/sounds is
   only for the owner's private use or with the original author's
   permission; label fan recreations unofficial.
7. **Validate and report fidelity.** Run the validators, check every
   reference (item, attachable, geometry, texture, animation, particle,
   spawn egg), and deliver: the installable file(s), the fidelity table
   (recreated / simulated / cut, with percentages per system), known
   limits, and an in-game test checklist. Never claim in-game testing that
   did not happen, and never claim 100% fidelity for a phased recreation.

## Phases for big mods

Large mods recreate in phases, each phase installable and playable:
core loop and powers first, then items/armor/ores, then mobs/bosses/quests,
then polish (screens, sounds, worldgen). State the phase and what remains
in every delivery.
