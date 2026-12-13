#!/usr/bin/env node
// Minecraft Mod Factory — zero-dependency MCP server (stdio, JSON-RPC 2.0).
// Tools: factory_info, list_skills, plan_mod, scaffold_bedrock,
//        scaffold_java, validate_bedrock.
import { execFile } from "node:child_process";
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import readline from "node:readline";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const TOOLS_DIR = join(ROOT, "tools");

const TOOLS = [
  { name: "factory_info",
    description: "What Minecraft Mod Factory is, platforms, and how to use it.",
    inputSchema: { type: "object", properties: {} } },
  { name: "list_skills",
    description: "List bundled skills and specialist agents with descriptions.",
    inputSchema: { type: "object", properties: {} } },
  { name: "plan_mod",
    description: "Turn a plain-language mod description into a structured build plan (platform, powers, VFX, budget, next steps).",
    inputSchema: { type: "object", required: ["description"], properties: {
      description: { type: "string" },
      platform: { type: "string", enum: ["bedrock", "java", "auto"] },
      device: { type: "string" } } } },
  { name: "scaffold_bedrock",
    description: "Generate a Bedrock addon project + .mcaddon with power items, animations, particles and Script API abilities.",
    inputSchema: { type: "object", required: ["name", "namespace", "out"], properties: {
      name: { type: "string" }, namespace: { type: "string" },
      items: { type: "string", description: "comma-separated snake_case ids" },
      out: { type: "string" } } } },
  { name: "scaffold_java",
    description: "Generate a Java mod project skeleton (Fabric or NeoForge).",
    inputSchema: { type: "object", required: ["name", "modid", "loader", "out"], properties: {
      name: { type: "string" }, modid: { type: "string" },
      loader: { type: "string", enum: ["fabric", "neoforge"] },
      items: { type: "string" }, out: { type: "string" } } } },
  { name: "scaffold_dual",
    description: "Generate BOTH builds from one spec: Bedrock .mcaddon (phone) + Java Fabric and NeoForge projects (PC), plus a parity report.",
    inputSchema: { type: "object", required: ["name", "namespace", "out"], properties: {
      name: { type: "string" }, namespace: { type: "string" },
      items: { type: "string" }, out: { type: "string" } } } },
  { name: "validate_bedrock",
    description: "Validate a Bedrock addon directory or .mcaddon (JSON + reference chain).",
    inputSchema: { type: "object", required: ["path"], properties: {
      path: { type: "string" } } } },
];

function runPython(script, args) {
  return new Promise((resolve) => {
    execFile("python3", [join(TOOLS_DIR, script), ...args],
      { timeout: 120000 }, (err, stdout, stderr) => {
        resolve((stdout || "") + (stderr || "") +
          (err ? `\n[exit ${err.code ?? "?"}]` : ""));
      });
  });
}

function frontmatter(path) {
  try {
    const text = readFileSync(path, "utf8");
    const m = text.match(/^description:\s*(.+)$/m);
    return m ? m[1].trim() : "";
  } catch { return ""; }
}

async function callTool(name, a = {}) {
  switch (name) {
    case "factory_info":
      return "Minecraft Mod Factory: describe any mod, your agent builds it for " +
        "phone AND computer: Bedrock .mcaddon (mobile/console/Windows) plus " +
        "Java Fabric/NeoForge project, one spec, feature parity. " +
        "25 skills, 100 specialist agents. Every power ships with cast animation, " +
        "particles, trail/aura, impact and a 3-phase cinematic ultimate. " +
        "Read AGENTS.md in the repo root, then plan_mod -> scaffold -> build -> validate.";
    case "list_skills": {
      const base = join(ROOT, "plugins/minecraft-mod-factory");
      const lines = [];
      const skillsDir = join(base, "skills");
      if (existsSync(skillsDir))
        for (const s of readdirSync(skillsDir))
          lines.push(`skill ${s}: ${frontmatter(join(skillsDir, s, "SKILL.md"))}`);
      const agentsDir = join(base, "agents");
      if (existsSync(agentsDir))
        for (const f of readdirSync(agentsDir))
          lines.push(`agent ${f.replace(/\.md$/, "")}: ${frontmatter(join(agentsDir, f))}`);
      return lines.join("\n") || "no skills found";
    }
    case "plan_mod": {
      const platform = a.platform && a.platform !== "auto" ? a.platform
        : (/phone|mobile|celular|bedrock|android|iphone/i.test(a.description)
           ? "bedrock" : "bedrock (default; ask user to confirm Java if PC-only)");
      return [
        `MOD PLAN`, `Description: ${a.description}`,
        `Platform: ${platform}`, `Device: ${a.device || "mid-range Android (default budget)"}`,
        ``, `Structure per power item: Normal 1 (fast) / Normal 2 (strong) / ` +
        `Ultimate (3-phase cinematic: buildup, climax, detonation).`,
        `VFX per power: cast animation + particle burst + trail/aura + impact + sound.`,
        `Budget: <=300 live particles/burst (Bedrock mobile Medium), script tick <2ms.`,
        `Controls: ${platform.startsWith("bedrock")
          ? "use item = cast, sneak+use = cycle ability, actionbar feedback, chat fallback"
          : "keybinds + server-authoritative packets"}.`,
        `Steps: 1) confirm platform/version/device 2) scaffold via ` +
        `${platform.startsWith("bedrock") ? "scaffold_bedrock" : "scaffold_java"} ` +
        `3) write real content + original assets 4) validate 5) deliver file + ` +
        `install steps + in-game test checklist. Follow AGENTS.md quality gates.`,
      ].join("\n");
    }
    case "scaffold_bedrock":
      return runPython("scaffold_bedrock.py",
        ["--name", a.name, "--namespace", a.namespace,
         "--items", a.items || "power_blade", "--out", a.out]);
    case "scaffold_java":
      return runPython("scaffold_java.py",
        ["--name", a.name, "--modid", a.modid, "--loader", a.loader,
         "--items", a.items || "power_blade", "--out", a.out]);
    case "scaffold_dual":
      return runPython("dual_target.py",
        ["--name", a.name, "--namespace", a.namespace,
         "--items", a.items || "power_blade", "--out", a.out]);
    case "validate_bedrock":
      return runPython("validate_bedrock.py", [a.path]);
    default:
      throw new Error(`unknown tool: ${name}`);
  }
}

const rl = readline.createInterface({ input: process.stdin });
rl.on("line", async (line) => {
  if (!line.trim()) return;
  let msg;
  try { msg = JSON.parse(line); } catch { return; }
  const reply = (result) =>
    process.stdout.write(JSON.stringify({ jsonrpc: "2.0", id: msg.id, result }) + "\n");
  const fail = (code, message) =>
    process.stdout.write(JSON.stringify(
      { jsonrpc: "2.0", id: msg.id, error: { code, message } }) + "\n");
  try {
    if (msg.method === "initialize") {
      reply({ protocolVersion: msg.params?.protocolVersion || "2024-11-05",
              capabilities: { tools: {} },
              serverInfo: { name: "minecraft-mod-factory", version: "2.0.0" } });
    } else if (msg.method === "tools/list") {
      reply({ tools: TOOLS });
    } else if (msg.method === "tools/call") {
      const text = await callTool(msg.params.name, msg.params.arguments || {});
      reply({ content: [{ type: "text", text }] });
    } else if (msg.method === "ping") {
      reply({});
    } else if (msg.id !== undefined) {
      fail(-32601, `method not found: ${msg.method}`);
    }
  } catch (e) {
    if (msg.id !== undefined) fail(-32000, String(e.message || e));
  }
});
