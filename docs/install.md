# Install Minecraft Mod Factory in your AI agent

One repo, every agent. After installing, just describe your mod in plain
language — the agent reads `AGENTS.md`, uses the skills, and builds it.

## Claude Code (recommended)

```bash
claude plugin marketplace add misma-commits/minecraft-mod-factory
claude plugin install minecraft-mod-factory@minecraft-mod-factory
```

You get 5 skills (create-minecraft-mod, bedrock-addon, java-mod,
animations-particles-vfx, mod-qa-validator), 3 specialist agents
(mod-architect, vfx-artist, qa-lead) and the MCP tools.

Try: *"Create a Black Clover mod with Asta's swords and every grimoire from
seasons 1–2. Bedrock, for mobile."*

## Codex / ChatGPT

```bash
git clone https://github.com/misma-commits/minecraft-mod-factory.git
cd minecraft-mod-factory
```

Codex reads `AGENTS.md` and `.codex/config.toml` (MCP server) automatically.
For ChatGPT with MCP/connectors, add the server command:
`node /path/to/minecraft-mod-factory/mcp-server/server.mjs`

## Cursor

Clone the repo and open it — `.cursor/rules/minecraft-mod-factory.mdc` and
`.cursor/mcp.json` are picked up automatically. Or copy those two files into
your own project and fix the server path.

## VS Code (Copilot / MCP)

Clone and open — `.vscode/mcp.json` registers the MCP server and
`.github/muse-instructions.md` carries the playbook.

## Antigravity, Manus and other agents

Clone the repo, point the agent at the folder, and tell it:
*"Read AGENTS.md and follow it. Build me: <your mod description>."*
If the agent supports MCP, register:
`node /path/to/minecraft-mod-factory/mcp-server/server.mjs`
(tools: `plan_mod`, `scaffold_bedrock`, `scaffold_java`, `validate_bedrock`).

## No agent — just the tools

```bash
python3 tools/scaffold_bedrock.py --name "My Mod" --namespace mymod \
  --items fire_blade,ice_grimoire --out ./my-mod
python3 tools/validate_bedrock.py ./my-mod
python3 tools/scaffold_java.py --name "My Mod" --modid mymod \
  --loader fabric --out ./my-mod-java
```

Requirements: Python 3.9+ for the tools; Node 18+ for the MCP server.
No pip installs, no npm installs — everything is stdlib/zero-dependency.
