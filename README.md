# Minecraft Mod Factory

![Minecraft Mod Factory — cosmic boss, black hole and crystalline domain](assets/banner.jpg)

**Describe any Minecraft mod. Your AI agent builds it.**

Install this repository into your AI coding agent — Claude Code, Codex/ChatGPT,
Cursor, VS Code, Antigravity, Manus or any MCP-capable agent — then just say
what you want:

> *"Create a Black Clover mod with Asta's swords and every grimoire from
> seasons 1 and 2 — Asta, both of Yuno's grimoires, Yami and the other
> captains. For phone AND computer."*

The agent plans the mod, scaffolds it, writes the code, designs the
**animations, particles and VFX**, validates everything, and hands you a
ready-to-install files for **both platforms**: a `.mcaddon` for **Bedrock**
(phone, console, Windows) AND a Java project (Fabric / NeoForge) for
**computer** — one spec, two builds, feature parity. A mod that only works
on one platform loses half its players, so dual-target is the default.
See [docs/dual-target.md](docs/dual-target.md).

No modding experience needed. No Java or JSON knowledge needed. Just describe it.

## What it can build

It can also **recreate an existing mod from its file**: send a `.jar`,
`.mcaddon` or `.mcpack`, say phone, computer or both, and the agent
inspects it, catalogs every feature, and rebuilds it as faithfully as the
platform allows — models, textures, spawn eggs, animations, powers and
numbers — with a fidelity table showing what was recreated, simulated or
cut. See [docs/recreate-a-mod.md](docs/recreate-a-mod.md).

Every mod ships **both builds together**: the phone build (Bedrock
`.mcaddon`) and the computer build (Java Fabric / NeoForge). The table below
compares what each build uses under the hood — it is not a choice between
phone or computer.

| | Bedrock (`.mcaddon`) | Java (Fabric / NeoForge) |
|---|---|---|
| Custom items, weapons, armor | 3D attachables | models + textures |
| Powers & abilities | Script API, touch-friendly | keybinds, networking |
| Animations | entity/item animations + controllers | GeckoLib-style / vanilla |
| Particles & VFX | custom particle effects | custom particle types |
| Mobs & bosses | behavior + geometry + animations | entities + AI goals |
| Blocks, ores, biomes | Yes | Yes |
| HUD / actionbar systems | actionbar + forms | screens & overlays |
| Phone build included | Yes — install the `.mcaddon` | Phone players use the Bedrock build |
| Computer build included | Yes — Bedrock on Windows | Yes — Java on computer |

Every power ships with the full package: **cast animation, particle burst,
trail, impact effect, sound hooks and a cinematic ultimate** — not just a
damage number. Quality gates in `AGENTS.md` forbid placeholder-looking main
items and boxy characters: if it looks cheap, the agent must redo it.

And the spectacle bar is the viral stuff: **cosmic multi-phase bosses with
rotating rings and title cards, domain expansions that replace the arena,
black-hole events that pull the world in** — see the
[cinematic spectacle standard](docs/cinematic-spectacle.md) and the
[cosmic boss + domain example](examples/cosmic-boss-and-domain.md).

## Install

### Claude Code (recommended)

```bash
claude plugin marketplace add misma-commits/minecraft-mod-factory
claude plugin install minecraft-mod-factory@minecraft-mod-factory
```

Then open Claude Code anywhere and describe your mod.

### Codex / ChatGPT, Cursor, VS Code, Antigravity, Manus & others

Clone the repo and point your agent at it — it reads `AGENTS.md` and the MCP
server automatically through the bundled configs (`.codex/`, `.cursor/`,
`.vscode/`):

```bash
git clone https://github.com/misma-commits/minecraft-mod-factory.git
```

Full per-agent instructions: [docs/install.md](docs/install.md)

### Just the tools (no agent)

```bash
# Bedrock addon with 3 power items, ready to import on mobile
python3 tools/scaffold_bedrock.py --name "Black Clover Grimoires" \
 --namespace bcg --items demon_slayer,wind_grimoire,dark_grimoire \
 --out ./black-clover

# Java mod project (Fabric or NeoForge)
python3 tools/scaffold_java.py --name "Black Clover Grimoires" \
 --modid bcg --loader fabric --out ./black-clover-java

# BOTH platforms from one spec (phone + computer)
python3 tools/dual_target.py --name "Black Clover Grimoires" \
  --namespace bcg --items demon_slayer,wind_grimoire,dark_grimoire \
  --out ./black-clover-dual

# Validate any Bedrock addon before shipping
python3 tools/validate_bedrock.py ./black-clover
```

## Example prompts

Copy, paste, adapt — full gallery in [examples/prompt-gallery.md](examples/prompt-gallery.md):

- *"A Black Clover mod: Asta's five swords, Yuno's wind and star grimoires,
 Yami's dark magic, every captain's grimoire from seasons 1–2. Each grimoire
 has 2 normal spells and 1 ultimate, with animations and particles."*
 → worked example: [examples/black-clover-grimoires.md](examples/black-clover-grimoires.md)
- *"A Solo Leveling mod: shadow extraction, arise, dagger skills, a monarch
 transformation with a purple aura."*
- *"Convert this Java mod .jar I uploaded into a Bedrock addon for my phone."*
- *"A dragon boss with 3 phases, fire breath particles and a custom arena."*
- *"Make Minecraft look like a shader pack: glowing ores, fireflies, aurora,
 falling leaves, boat wakes — Bedrock, optimized for a mid-range phone."*

## What's inside

- **`AGENTS.md`** — the master playbook every agent follows: intake, planning,
 quality gates, performance budgets, validation, honest limits.
- **`plugins/minecraft-mod-factory/`** — Claude Code plugin with **25 skills**
  and **100 specialist agents** (direction/design, Bedrock phone team, Java PC
  team, art/animation/VFX, gameplay systems, QA/performance/release). The lead
  agent activates the specialists a mod needs, in parallel, with review gates.
  Full lists: [docs/skills-index.md](docs/skills-index.md) and
  [docs/agents-roster.md](docs/agents-roster.md).
- **`mcp-server/`** — zero-dependency MCP server: `plan_mod`,
 `scaffold_bedrock`, `scaffold_java`, `scaffold_dual`, `validate_bedrock`,
  `list_skills`.
- **`tools/`** — standalone Python generators + validator (stdlib only).
- **`docs/`** — install guides, Bedrock guide, Java guide, and a
 [VFX cookbook](docs/vfx-cookbook.md) and the
  [3D models, images and spawn eggs standard](docs/3d-models-images-and-spawn-eggs.md):
  every mob starts from a generated concept image, gets a real multi-bone
  3D model, painted texture, animations and its own spawn egg image — no
  boxy placeholder creatures. Plus auras, slash arcs, beams, summon
 circles, transformations, domain-style ultimates, trails, impact bursts.
- **`examples/`** — full mod specs you can hand to any agent.

## How it works

1. **Describe** — one paragraph is enough. The agent asks only what matters:
 Bedrock or Java, Minecraft version, device.
2. **Plan** — items, powers (Normal 1 / Normal 2 / Ultimate), animations,
 particles, performance budget.
3. **Build** — scaffold + code + original textures/models generated for you.
4. **Validate** — every JSON parsed, every reference checked, scripts syntax-checked.
5. **Deliver** — `.mcaddon` you tap to import, or a Java project that builds
 with `./gradlew build`. Plus a test checklist for in-game verification.

## Honest limits

- Bedrock on stock mobile cannot do true GLSL shaders, real reflections or
 custom on-screen buttons without Beta APIs — the agent simulates with
 particles, fog, PBR emissive textures and touch controls, and tells you so.
- Fan mods (anime, games, movies) are built with **original assets only** —
 no ripped textures, models or music. Unofficial fan projects; not affiliated
 with Mojang, Microsoft or any anime studio.
- Always test in-game: validation proves files are correct, not that a power
 *feels* right. The agent ships a checklist for that.

## Resumo em português

Instala este repositório no teu agente de IA (Claude Code, Codex/ChatGPT,
Cursor, VS Code e outros) e só descreve o mod que tu quer — tipo *"cria um mod
de Black Clover com as espadas do Asta e todos os grimórios da 1ª e 2ª
temporada"*. O agente planeja, cria os itens, poderes, animações e partículas,
valida tudo e te entrega os arquivos prontos pros dois: `.mcaddon` pro Bedrock
(celular) E projeto Java (Fabric/NeoForge) pro computador. São 25 skills e
100 agentes especialistas trabalhando no teu mod. Sem precisar saber programar.

## Star this repo

If your agent built you a mod you love, star the repo so more people find it —
and open an issue with your prompt so it can join the gallery.

MIT License · Made by [Aurélio de Lara Silva](https://github.com/misma-commits)
