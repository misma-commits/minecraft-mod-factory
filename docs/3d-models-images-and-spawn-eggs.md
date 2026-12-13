# 3D models, generated images and spawn eggs

This is a hard standard, not a suggestion. A Minecraft mod lives or dies on
how its creatures and hero items look. A boxy placeholder model with a flat
texture makes players uninstall, no matter how good the powers are. Every
creature, boss, character and hero item in a mod built by this factory goes
through the pipeline below, on BOTH targets (phone Bedrock and PC Java).

## The rule

No mob ships without all five:

1. **A generated concept image** of the creature (see image step below).
2. **A real 3D model** built from that image — multi-bone, multi-part,
   shaped silhouette, never one box with a face painted on.
3. **A painted texture** mapped to the model UVs — face, eyes, markings,
   belly, accents; never a flat single color or a raw gradient.
4. **Animations** — idle, walk/move, attack, hurt/death where the platform
   allows; wings, tails, ears and jaws move.
5. **A spawn egg** — its own image, colored and patterned after the creature,
   so players recognize the mob from the egg alone.

The same applies to hero items and characters: concept image, shaped 3D
model (attachable on Bedrock, item/entity model on Java), layered texture,
icon image, animations. A sword is blade + guard + grip + pommel + glow
details, not a colored stick.

## Step 1 — Generate the image first

Before any geometry, generate concept art for the creature/item:

- Use the image generation available to the agent (image tool, or ask the
  user to generate it in their image AI with the prompt you write). If no
  image generation is available at all, say so plainly and hand-draw the
  reference as a detailed spec (silhouette, proportions, palette, markings)
  — never silently skip the design step.
- Prompt for a **model reference sheet**: front, side and back views of the
  same creature, neutral pose, plain background, Minecraft-compatible
  proportions (blocky-friendly shapes, readable silhouette), the exact color
  palette, plus a close-up of the head/face.
- Also generate: the **spawn egg image** (egg shape, base color = creature
  body color, spots/markings = accent color, same pattern language as the
  creature), the **item icon** for hero items, and key art for the pack icon.
- Look at the generated image. If the creature looks weird, melted, or
  off-brief, regenerate with a fixed prompt. The model is built FROM the
  approved image; a bad image guarantees a bad model.
- Original art only. For fan mods, generate original designs inspired by the
  theme; never copy official art, textures or models.

## Step 2 — Build the 3D model from the image

Translate the reference sheet into geometry, part by part:

- **Bones first**: root, body, head, jaw, ears/horns, each leg/arm (upper +
  lower + paw/hand), tail segments, wings (arm + membrane bones), fins,
  spikes, accessories. Pivots where the joints really bend.
- **Shaped parts, not one box**: tapered torso (chest + belly), head with
  snout/muzzle, brow, ears or horns; legs with joints and feet; tail with
  segments. Angled cubes (rotation) for ears, fins, spikes, wing membranes,
  claws, blade edges.
- **Minimum structure** (validator-enforced for scaffolded mobs): at least
  6 bones and 12 cubes for a normal mob; bosses and hero characters need
  far more (20+ bones is normal). A single-cube or few-cube creature is a
  placeholder and must be rejected in review.
- **Silhouette test**: the creature must be recognizable from its outline
  alone, from front, side and back, at gameplay distance on a phone screen.
- **Proportions**: match the concept image. Head size, leg length, body
  mass and feature size are design decisions, not defaults.
- Bedrock: `models/entity/<mob>.geo.json` (format 1.12.0), visible bounds
  set so the mob never vanishes at screen edges, attachables for held items.
  Java: Blockbench-style entity model (GeckoLib geometry or vanilla model
  layers), item models for weapons/tools.
- **Performance**: mobile budget first — lean cube counts, one texture per
  entity, no per-face material explosion. Detail comes from shape and
  texture painting, not from thousands of cubes.

## Step 3 — Paint the texture onto the UVs

- Plan the UV layout with the geometry, not after: face region, body,
  belly, legs, tail, wings each get deliberate texture space.
- Texture size matches detail: 64x64 minimum for mobs, 128x128 for bosses
  and hero characters; item icons 64x64 so they read in hand and inventory.
- Paint: eyes with highlights, nose/mouth, markings and patterns from the
  concept image, shading (darker underside, lighter top), accent/glow parts.
  Emissive/PBR maps for glowing eyes, runes and crystals (Vibrant Visuals).
- Check seams on the model, especially head/body and leg joints. A texture
  that only looks right as a flat PNG is unfinished.
- Palette discipline: one color story across concept image, model texture,
  spawn egg, item icon and particles.

## Step 4 — Spawn egg image

Every mob gets a spawn egg players can identify:

- Generate/paint the egg image: egg silhouette, base color from the
  creature's body, spots/stripes from its markings and accent color,
  highlight for volume, transparent background.
- Bedrock: client entity `spawn_egg` with `base_color` + `overlay_color`
  matching the egg image (the game renders the egg from those colors), the
  painted egg PNG shipped in `textures/items/<mob>_spawn_egg.png` and
  registered in `item_texture.json`, `is_spawnable: true` in the behavior
  entity, and lang entries for the mob and its egg.
- Java: a real spawn egg item (or `SpawnEggItem` / deferred register) using
  the painted egg texture, in the mod's creative tab.
- The egg is part of the deliverable and of the test checklist: give the
  egg, spawn the mob, compare with the concept image.

## Step 5 — Animate and review like a studio

- Idle (breathing, tail/ear movement, head look), walk/run (leg swing,
  body bob, tail counter-sway), attack (lunge, jaw, claws, wing flare),
  hurt flash and death where supported. Animation names must match the
  controllers/client entity references — dead animations are bugs.
- Specialist review before delivery: mob-modeler / character-modeler /
  boss-modeler (shape), texture-artist / pixel-artist (painting),
  icon-artist (egg + icons), animation-director (movement), art-director
  (does it match the concept image?), QA (spawn egg works, model renders
  in first/third person, no missing textures, FPS on a mid-range phone).
- Reject and redo if: the model is boxy, the face is unreadable, the
  texture is flat, the egg does not match the creature, or the silhouette
  does not match the approved concept image. "Good enough" is how mods die.

## Scaffold support

`tools/scaffold_bedrock.py --mobs shadow_wolf,crystal_dragon` generates, per
mob: behavior entity (spawnable), client entity with spawn egg colors, a
multi-bone shaped geometry (body, head with snout/ears, jointed legs,
segmented tail, dorsal fins), painted entity texture, spawn egg PNG,
idle/walk/attack animations and lang entries. The scaffold rig is a
starting skeleton — the agent must reshape it to the approved concept image
(wings, arms, horns, proportions) before calling the mob finished.
`tools/validate_bedrock.py` fails any mob missing its client entity,
geometry, texture, animations or spawn egg, and any geometry under the
bone/cube minimums.
