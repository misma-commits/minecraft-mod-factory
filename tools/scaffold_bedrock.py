#!/usr/bin/env python3
"""Scaffold a complete Minecraft Bedrock addon (.mcaddon) — stdlib only.

Generates BP + RP with power items: shaped 3D attachable geometry, idle/cast
animations, a custom particle burst per item, generated PNG textures, and a
Script API ability system (use = cast, sneak+use = cycle Normal1/Normal2/
Ultimate, actionbar feedback, chat-command fallback).

With --mobs it also generates creatures the factory way (see
docs/3d-models-images-and-spawn-eggs.md): behavior entity (spawnable),
client entity with spawn egg colors, multi-bone shaped 3D geometry (body,
head with snout/ears, jointed legs, segmented tail, dorsal fins), painted
entity texture, spawn egg PNG, idle/walk/attack animations and lang. The
rig is a starting skeleton: reshape it to the generated concept image.

Example:
  python3 tools/scaffold_bedrock.py --name "Black Clover Grimoires" \
    --namespace bcg --items demon_slayer,wind_grimoire,dark_grimoire \
    --out ./black-clover
"""
import argparse, colorsys, json, re, struct, sys, uuid, zipfile, zlib
from pathlib import Path


def png(width, height, pixel):
    """Write an RGBA PNG using only zlib/struct. pixel(x, y) -> (r, g, b, a)."""
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        for x in range(width):
            raw += bytes(pixel(x, y))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def palette(index):
    h = (index * 0.61803) % 1.0
    r, g, b = colorsys.hsv_to_rgb(h, 0.85, 1.0)
    return (int(r * 255), int(g * 255), int(b * 255))


def item_texture(color):
    def px(x, y):
        # Diagonal blade with glowing edge over a dark backdrop.
        d = abs((x + y) - 72)
        if d < 5 and 8 < x < 56:
            return (255, 255, 255, 255)
        if d < 11 and 8 < x < 56:
            return (*color, 255)
        if 10 <= x <= 18 and 44 <= y <= 54:  # guard
            return (240, 200, 80, 255)
        if 6 <= x <= 12 and 50 <= y <= 62:   # grip
            return (90, 60, 35, 255)
        glow = max(0, 60 - d)
        return (color[0] * glow // 160, color[1] * glow // 160,
                color[2] * glow // 160, 255)
    return png(64, 64, px)


def entity_texture(color):
    def px(x, y):
        band = (y // 8) % 2
        base = color if band else tuple(c // 2 for c in color)
        if x % 16 == 0 or y % 16 == 0:
            return (255, 255, 255, 255)
        return (*base, 255)
    return png(64, 64, px)


def pack_icon():
    def px(x, y):
        t = (x + y) / 256
        r, g, b = colorsys.hsv_to_rgb(0.75 - 0.55 * t, 0.8, 0.35 + 0.6 * t)
        if x < 6 or y < 6 or x > 121 or y > 121:
            return (255, 255, 255, 255)
        return (int(r * 255), int(g * 255), int(b * 255), 255)
    return png(128, 128, px)


def hex_color(color):
    return "#%02X%02X%02X" % color


def mob_texture(color, accent):
    """Painted 128x128 entity texture: shaded body, markings, face zone."""
    def px(x, y):
        shade = 1.0 - (y / 128) * 0.45
        base = tuple(int(c * shade) for c in color)
        if (x + y) % 24 < 5 or (((x // 10) + (y // 10)) % 5 == 0
                                and (x % 10) in (4, 5) and (y % 10) in (4, 5)):
            base = tuple(int(c * shade) for c in accent)
        if 88 <= y < 104:
            base = tuple(min(255, int(c * 1.35)) for c in base)
        if 7 <= x < 15 and 7 <= y < 14:
            if (x, y) in {(8, 9), (9, 9), (12, 9), (13, 9)}:
                return (20, 16, 24, 255)
            if (x, y) in {(8, 8), (12, 8)}:
                return (255, 255, 255, 255)
            if y == 12 and 9 <= x <= 12:
                return (40, 24, 28, 255)
        return (*base, 255)
    return png(128, 128, px)


def spawn_egg_texture(color, accent):
    """64x64 spawn egg image: egg silhouette, base color, accent spots."""
    def px(x, y):
        cx, cy, ry = 32, 34, 26
        taper = 1.0 - max(0, (cy - y)) / 90.0
        rx = 19 * taper
        if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 > 1.0:
            return (0, 0, 0, 0)
        shade = 0.65 + 0.5 * max(0.0, 1.0 - abs(x - 22) / 26.0)
        base = tuple(min(255, int(c * shade)) for c in color)
        spots = [(24, 22, 5), (40, 30, 6), (28, 42, 7),
                 (43, 47, 4), (20, 50, 4), (36, 16, 3)]
        for sx, sy, sr in spots:
            if (x - sx) ** 2 + (y - sy) ** 2 <= sr * sr:
                base = tuple(min(255, int(c * shade)) for c in accent)
        if (x - 23) ** 2 + (y - 20) ** 2 <= 12:
            return (255, 255, 255, 255)
        return (*base, 255)
    return png(64, 64, px)


def mob_geometry(ns, mob):
    """Multi-bone shaped creature rig: body/head/ears/jointed legs/tail/fins."""
    def cube(origin, size, uv, rotation=None, pivot=None):
        c = {"origin": origin, "size": size, "uv": uv}
        if rotation:
            c["rotation"] = rotation
            c["pivot"] = pivot
        return c
    legs = []
    for name, x, z in (("leg_fl", -4, -6), ("leg_fr", 4, -6),
                       ("leg_bl", -4, 6), ("leg_br", 4, 6)):
        legs.append({"name": name, "parent": "body", "pivot": [x, 10, z],
                     "cubes": [
                         cube([x - 1.5, 5, z - 1.5], [3, 5, 3], [64, 0]),
                         cube([x - 1, 1, z - 1], [2, 4, 2], [80, 0]),
                         cube([x - 1.5, 0, z - 2.5], [3, 1.5, 4], [96, 0])]})
    bones = [
        {"name": "root", "pivot": [0, 0, 0]},
        {"name": "body", "parent": "root", "pivot": [0, 12, 0], "cubes": [
            cube([-5, 10, -8], [10, 8, 16], [0, 32]),
            cube([-4, 11, -11], [8, 7, 4], [48, 32]),
            cube([-4, 10.5, 7], [8, 7, 3], [80, 32]),
            cube([-0.5, 18, -6], [1, 4, 3], [0, 64], [-18, 0, 0], [0, 18, -4.5]),
            cube([-0.5, 18.5, -1], [1, 4.5, 3], [8, 64], [-18, 0, 0], [0, 18.5, 0.5]),
            cube([-0.5, 18, 4], [1, 4, 3], [16, 64], [-18, 0, 0], [0, 18, 5.5]),
        ]},
        {"name": "head", "parent": "body", "pivot": [0, 16, -11], "cubes": [
            cube([-4, 13, -17], [8, 7, 7], [0, 0]),
            cube([-2.5, 13, -20], [5, 4, 3], [32, 0]),
            cube([-2, 11.5, -19.5], [4, 2, 3], [48, 0]),
            cube([-1, 16.5, -20.5], [2, 1.5, 1], [64, 16]),
            cube([-5, 19, -15], [2, 5, 2], [80, 16], [0, 0, 18], [-4, 19, -14]),
            cube([3, 19, -15], [2, 5, 2], [88, 16], [0, 0, -18], [4, 19, -14]),
            cube([-4.5, 18, -17.5], [3, 1.5, 1], [96, 16]),
            cube([1.5, 18, -17.5], [3, 1.5, 1], [104, 16]),
        ]},
        *legs,
        {"name": "tail", "parent": "body", "pivot": [0, 15, 9], "cubes": [
            cube([-1.5, 13.5, 9], [3, 3, 5], [0, 80]),
            cube([-1, 15, 13], [2, 2.5, 5], [16, 80], [-22, 0, 0], [0, 15, 13]),
            cube([-0.5, 18, 16], [1, 5, 4], [32, 80], [-30, 0, 0], [0, 18, 16]),
        ]},
    ]
    return {"format_version": "1.12.0", "minecraft:geometry": [{
        "description": {"identifier": f"geometry.{ns}_{mob}",
                        "texture_width": 128, "texture_height": 128,
                        "visible_bounds_width": 4,
                        "visible_bounds_height": 3.5,
                        "visible_bounds_offset": [0, 1.2, 0]},
        "bones": bones}]}


def mob_animations(ns, mob):
    swing = {"0.0": [28, 0, 0], "0.25": [0, 0, 0],
             "0.5": [-28, 0, 0], "0.75": [0, 0, 0], "1.0": [28, 0, 0]}
    swing_b = {"0.0": [-28, 0, 0], "0.25": [0, 0, 0],
               "0.5": [28, 0, 0], "0.75": [0, 0, 0], "1.0": [-28, 0, 0]}
    return {"format_version": "1.10.0", "animations": {
        f"animation.{ns}_{mob}.idle": {
            "loop": True, "animation_length": 2.4, "bones": {
                "body": {"position": {"0.0": [0, 0, 0], "1.2": [0, 0.35, 0],
                                      "2.4": [0, 0, 0]}},
                "head": {"rotation": {"0.0": [0, -6, 0], "1.2": [2, 6, 0],
                                      "2.4": [0, -6, 0]}},
                "tail": {"rotation": {"0.0": [0, -10, 0], "1.2": [0, 10, 0],
                                      "2.4": [0, -10, 0]}}}},
        f"animation.{ns}_{mob}.walk": {
            "loop": True, "animation_length": 1.0, "bones": {
                "leg_fl": {"rotation": swing}, "leg_br": {"rotation": swing},
                "leg_fr": {"rotation": swing_b}, "leg_bl": {"rotation": swing_b},
                "body": {"position": {"0.0": [0, 0, 0], "0.25": [0, 0.5, 0],
                                      "0.5": [0, 0, 0], "0.75": [0, 0.5, 0],
                                      "1.0": [0, 0, 0]}},
                "tail": {"rotation": {"0.0": [0, -14, 0], "0.5": [0, 14, 0],
                                      "1.0": [0, -14, 0]}}}},
        f"animation.{ns}_{mob}.attack": {
            "loop": False, "animation_length": 0.6, "bones": {
                "head": {"rotation": {"0.0": [0, 0, 0], "0.2": [-24, 0, 0],
                                      "0.38": [18, 0, 0], "0.6": [0, 0, 0]},
                         "position": {"0.0": [0, 0, 0],
                                      "0.38": [0, -0.5, -2.5],
                                      "0.6": [0, 0, 0]}},
                "body": {"rotation": {"0.0": [0, 0, 0], "0.2": [6, 0, 0],
                                      "0.6": [0, 0, 0]}}}}}}


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, bytes):
        path.write_bytes(content)
    elif isinstance(content, (dict, list)):
        path.write_text(json.dumps(content, indent=2) + "\n", encoding="utf-8")
    else:
        path.write_text(content, encoding="utf-8")


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_") or "mod"


MAIN_JS = """// __NAME__ — ability system (Script API, stable only)
// Use item = cast selected ability. Sneak + use = cycle Normal1/Normal2/Ultimate.
// Chat: !__NS__ help | !__NS__ give | !__NS__ list   (or !n1 / !n2 / !ult)
import { world, system } from "@minecraft/server";

const ITEMS = __ITEMS_JSON__;
const selection = new Map(); // playerId -> 0 | 1 | 2
const LABELS = ["Normal 1", "Normal 2", "Ultimate"];

function burst(player, particle, count, radius) {
  const c = player.location;
  for (let i = 0; i < count; i++) {
    const a = (i / count) * Math.PI * 2;
    try {
      player.dimension.spawnParticle(particle, {
        x: c.x + Math.cos(a) * radius, y: c.y + 1, z: c.z + Math.sin(a) * radius,
      });
    } catch (e) { /* particle budget / unloaded chunk: skip */ }
  }
}

function cast(player, itemId, mode) {
  const cfg = ITEMS[itemId];
  if (!cfg) return;
  const view = player.getViewDirection();
  if (mode === 0) {           // Normal 1: dash + burst
    player.applyKnockback(view.x, view.z, 2.2, 0.45);
    burst(player, cfg.particle, 24, 1.2);
    player.playSound("mob.enderdragon.flap");
  } else if (mode === 1) {    // Normal 2: projectile line + impact
    for (let d = 2; d <= 14; d += 2) {
      const p = { x: player.location.x + view.x * d,
                  y: player.location.y + 1.4 + view.y * d,
                  z: player.location.z + view.z * d };
      try { player.dimension.spawnParticle(cfg.particle, p); } catch (e) {}
      for (const e of player.dimension.getEntities({ location: p, maxDistance: 1.6 })) {
        if (e.id !== player.id) e.applyDamage(10, { damagingEntity: player });
      }
    }
    player.playSound("random.explode");
  } else {                    // Ultimate: 3 phases (buildup/climax/detonation)
    player.onScreenDisplay.setTitle("§l" + cfg.name + " — Ultimate");
    for (let t = 0; t <= 30; t += 6)
      system.runTimeout(() => burst(player, cfg.particle, 16, 2.5 - t / 20), t);
    system.runTimeout(() => {
      burst(player, cfg.particle, 64, 3.5);
      try { player.runCommandAsync("camerashake add @s 0.35 0.6 positional"); } catch (e) {}
      player.playSound("mob.enderdragon.growl");
    }, 36);
    system.runTimeout(() => {
      burst(player, cfg.particle, 96, 5);
      for (const e of player.dimension.getEntities(
          { location: player.location, maxDistance: 7 })) {
        if (e.id !== player.id) e.applyDamage(24, { damagingEntity: player });
      }
      player.playSound("random.explode");
    }, 70);
  }
  player.onScreenDisplay.setActionBar(`§e${cfg.name} §7— §b${LABELS[mode]}`);
}

world.afterEvents.itemUse.subscribe((ev) => {
  const player = ev.source;
  const itemId = ev.itemStack.typeId;
  if (!ITEMS[itemId]) return;
  const mode = selection.get(player.id) ?? 0;
  if (player.isSneaking) {
    const next = (mode + 1) % 3;
    selection.set(player.id, next);
    player.onScreenDisplay.setActionBar(
      `§e${ITEMS[itemId].name} §7— §b${LABELS[next]} §7(use to cast)`);
  } else {
    cast(player, itemId, mode);
  }
});

world.beforeEvents.chatSend.subscribe((ev) => {
  const msg = ev.message.trim().toLowerCase();
  const player = ev.sender;
  const held = player.getComponent("minecraft:equippable")
    ?.getEquipment("Mainhand")?.typeId;
  const run = (fn) => { ev.cancel = true; system.run(() => fn()); };
  if (msg === "!__NS__ help" || msg === "!__NS__ list")
    run(() => player.sendMessage(
      "§e__NAME__§r — use item: cast · sneak+use: cycle Normal1/Normal2/Ultimate\\n" +
      Object.values(ITEMS).map((i) => "· " + i.name).join("\\n")));
  else if (msg === "!__NS__ give")
    run(() => { for (const id of Object.keys(ITEMS))
      player.runCommandAsync(`give @s ${id}`); });
  else if (["!n1", "!n2", "!ult"].includes(msg) && ITEMS[held])
    run(() => cast(player, held, { "!n1": 0, "!n2": 1, "!ult": 2 }[msg]));
});
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--name", required=True)
    ap.add_argument("--namespace", required=True)
    ap.add_argument("--items", default="power_blade",
                    help="comma-separated item ids (snake_case)")
    ap.add_argument("--mobs", default="",
                    help="comma-separated mob ids (snake_case); each gets a "
                         "3D model, painted texture, animations, spawn egg")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    ns = slug(args.namespace)
    items = [slug(i) for i in args.items.split(",") if i.strip()]
    mobs = [slug(m) for m in args.mobs.split(",") if m.strip()]
    if not items:
        sys.exit("error: at least one item is required")
    out = Path(args.out)
    bp, rp = out / f"{slug(args.name)}_BP", out / f"{slug(args.name)}_RP"
    bp_uuid, rp_uuid = str(uuid.uuid4()), str(uuid.uuid4())

    write(bp / "manifest.json", {
        "format_version": 2,
        "header": {"name": f"{args.name} BP", "description": args.name,
                   "uuid": bp_uuid, "version": [1, 0, 0],
                   "min_engine_version": [1, 21, 0]},
        "modules": [
            {"type": "data", "uuid": str(uuid.uuid4()), "version": [1, 0, 0]},
            {"type": "script", "language": "javascript",
             "uuid": str(uuid.uuid4()), "version": [1, 0, 0],
             "entry": "scripts/main.js"}],
        "dependencies": [
            {"uuid": rp_uuid, "version": [1, 0, 0]},
            {"module_name": "@minecraft/server", "version": "1.16.0"}]})
    write(rp / "manifest.json", {
        "format_version": 2,
        "header": {"name": f"{args.name} RP", "description": args.name,
                   "uuid": rp_uuid, "version": [1, 0, 0],
                   "min_engine_version": [1, 21, 0]},
        "modules": [{"type": "resources", "uuid": str(uuid.uuid4()),
                     "version": [1, 0, 0]}],
        "capabilities": ["pbr"]})
    write(bp / "pack_icon.png", pack_icon())
    write(rp / "pack_icon.png", pack_icon())

    item_cfg, lang, icon_map = {}, [], {}
    for idx, item in enumerate(items):
        color = palette(idx)
        pretty = item.replace("_", " ").title()
        item_cfg[f"{ns}:{item}"] = {"name": pretty,
                                    "particle": f"{ns}:{item}_burst"}
        lang.append(f"item.{ns}:{item}={pretty}")
        icon_map[f"{ns}_{item}"] = {"textures": f"textures/items/{item}"}

        write(bp / "items" / f"{item}.json", {
            "format_version": "1.21.0",
            "minecraft:item": {
                "description": {"identifier": f"{ns}:{item}",
                                "menu_category": {"category": "equipment"}},
                "components": {
                    "minecraft:icon": {"texture": f"{ns}_{item}"},
                    "minecraft:display_name": {"value": pretty},
                    "minecraft:max_stack_size": 1,
                    "minecraft:hand_equipped": True,
                    "minecraft:damage": 9}}})
        write(rp / "attachables" / f"{item}.json", {
            "format_version": "1.10.0",
            "minecraft:attachable": {
                "description": {
                    "identifier": f"{ns}:{item}",
                    "materials": {"default": "entity_alphatest",
                                  "enchanted": "entity_alphatest_glint"},
                    "textures": {"default": f"textures/entity/{item}",
                                 "enchanted": "textures/misc/enchanted_item_glint"},
                    "geometry": {"default": f"geometry.{ns}_{item}"},
                    "animations": {"idle": f"animation.{ns}_{item}.idle",
                                   "cast": f"animation.{ns}_{item}.cast"},
                    "scripts": {"animate": ["idle",
                                            {"cast": "query.is_using_item"}]},
                    "render_controllers": [f"controller.render.{ns}_item"]}}})
        write(rp / "models" / "entity" / f"{item}.geo.json", {
            "format_version": "1.12.0",
            "minecraft:geometry": [{
                "description": {"identifier": f"geometry.{ns}_{item}",
                                "texture_width": 64, "texture_height": 64,
                                "visible_bounds_width": 3,
                                "visible_bounds_height": 3,
                                "visible_bounds_offset": [0, 1, 0]},
                "bones": [{"name": "root", "pivot": [0, 0, 0], "cubes": [
                    {"origin": [-1, 8, -1], "size": [2, 20, 2], "uv": [0, 0]},
                    {"origin": [-0.5, 28, -0.5], "size": [1, 4, 1], "uv": [16, 0]},
                    {"origin": [-5, 6, -1.5], "size": [10, 2, 3], "uv": [0, 24]},
                    {"origin": [-1, 0, -1], "size": [2, 6, 2], "uv": [24, 24]},
                    {"origin": [-1.5, -2, -1.5], "size": [3, 2, 3], "uv": [32, 24]},
                ]}]}]})
        write(rp / "animations" / f"{item}.animation.json", {
            "format_version": "1.10.0",
            "animations": {
                f"animation.{ns}_{item}.idle": {
                    "loop": True, "animation_length": 2.0,
                    "bones": {"root": {
                        "position": {"0.0": [0, 0, 0], "1.0": [0, 0.6, 0],
                                     "2.0": [0, 0, 0]},
                        "rotation": {"0.0": [0, 0, -2], "1.0": [0, 0, 2],
                                     "2.0": [0, 0, -2]}}}},
                f"animation.{ns}_{item}.cast": {
                    "loop": False, "animation_length": 0.55,
                    "bones": {"root": {
                        "rotation": {"0.0": [0, 0, 0], "0.18": [-70, 0, 25],
                                     "0.34": [55, 0, -35], "0.55": [0, 0, 0]},
                        "position": {"0.0": [0, 0, 0], "0.34": [0, 1.5, -2],
                                     "0.55": [0, 0, 0]}}}}}})
        write(rp / "particles" / f"{item}_burst.json", {
            "format_version": "1.10.0",
            "particle_effect": {
                "description": {
                    "identifier": f"{ns}:{item}_burst",
                    "basic_render_parameters": {
                        "material": "particles_alpha",
                        "texture": "textures/particle/particles"}},
                "components": {
                    "minecraft:emitter_lifetime_once": {"active_time": 0.1},
                    "minecraft:emitter_rate_instant": {"num_particles": 40},
                    "minecraft:emitter_shape_point": {},
                    "minecraft:particle_lifetime_expression": {
                        "max_lifetime": "math.random(0.6, 1.2)"},
                    "minecraft:particle_initial_speed": 4.5,
                    "minecraft:particle_motion_dynamic": {
                        "linear_drag_coefficient": 1.8,
                        "linear_acceleration": [0, 1.5, 0]},
                    "minecraft:particle_appearance_billboard": {
                        "size": [0.28, 0.28], "facing_camera_mode": "rotate_xyz",
                        "uv": {"texture_width": 128, "texture_height": 128,
                               "flipbook": {"base_UV": [56, 16],
                                            "size_UV": [8, 8], "step_UV": [8, 0],
                                            "frames_per_second": 12,
                                            "max_frame": 8}}},
                    "minecraft:particle_appearance_tinting": {
                        "color": [color[0] / 255, color[1] / 255,
                                  color[2] / 255, 1.0]}}}})
        write(rp / "textures" / "items" / f"{item}.png", item_texture(color))
        write(rp / "textures" / "entity" / f"{item}.png", entity_texture(color))


    for midx, mob in enumerate(mobs):
        color, accent = palette(midx + 3), palette(midx + 7)
        pretty = mob.replace("_", " ").title()
        lang.append(f"entity.{ns}:{mob}.name={pretty}")
        lang.append(f"item.spawn_egg.entity.{ns}:{mob}.name={pretty} Spawn Egg")
        lang.append(f"item.{ns}:{mob}_spawn_egg={pretty} Spawn Egg")
        icon_map[f"{ns}_{mob}_spawn_egg"] = {
            "textures": f"textures/items/{mob}_spawn_egg"}
        write(bp / "entities" / f"{mob}.json", {
            "format_version": "1.16.0",
            "minecraft:entity": {
                "description": {"identifier": f"{ns}:{mob}",
                                "is_spawnable": True,
                                "is_summonable": True,
                                "is_experimental": False},
                "components": {
                    "minecraft:type_family": {"family": [mob, "monster"]},
                    "minecraft:health": {"value": 40, "max": 40},
                    "minecraft:attack": {"damage": 6},
                    "minecraft:movement": {"value": 0.28},
                    "minecraft:navigation.walk": {
                        "can_path_over_water": True, "avoid_water": True},
                    "minecraft:movement.basic": {},
                    "minecraft:jump.static": {},
                    "minecraft:physics": {},
                    "minecraft:collision_box": {"width": 0.9, "height": 1.4},
                    "minecraft:behavior.melee_attack": {
                        "priority": 3, "speed_multiplier": 1.2},
                    "minecraft:behavior.random_stroll": {"priority": 6},
                    "minecraft:behavior.look_at_player": {
                        "priority": 7, "look_distance": 8},
                    "minecraft:behavior.random_look_around": {"priority": 8},
                    "minecraft:behavior.hurt_by_target": {"priority": 2}}}})
        write(rp / "entity" / f"{mob}.entity.json", {
            "format_version": "1.10.0",
            "minecraft:client_entity": {
                "description": {
                    "identifier": f"{ns}:{mob}",
                    "materials": {"default": "entity_alphatest"},
                    "textures": {"default": f"textures/entity/{mob}"},
                    "geometry": {"default": f"geometry.{ns}_{mob}"},
                    "animations": {
                        "idle": f"animation.{ns}_{mob}.idle",
                        "walk": f"animation.{ns}_{mob}.walk",
                        "attack": f"animation.{ns}_{mob}.attack"},
                    "scripts": {"animate": [
                        "idle",
                        {"walk": "query.modified_move_speed > 0.1"}]},
                    "spawn_egg": {"base_color": hex_color(color),
                                  "overlay_color": hex_color(accent)},
                    "render_controllers": [f"controller.render.{ns}_mob"]}}})
        write(rp / "models" / "entity" / f"{mob}.geo.json",
              mob_geometry(ns, mob))
        write(rp / "animations" / f"{mob}.animation.json",
              mob_animations(ns, mob))
        write(rp / "textures" / "entity" / f"{mob}.png",
              mob_texture(color, accent))
        write(rp / "textures" / "items" / f"{mob}_spawn_egg.png",
              spawn_egg_texture(color, accent))

    write(rp / "render_controllers" / f"{ns}.json", {
        "format_version": "1.10.0",
        "render_controllers": {f"controller.render.{ns}_item": {
            "geometry": "Geometry.default",
            "materials": [{"*": "Material.default"}],
            "textures": ["Texture.default"]},
            f"controller.render.{ns}_mob": {
            "geometry": "Geometry.default",
            "materials": [{"*": "Material.default"}],
            "textures": ["Texture.default"]}}})
    write(rp / "textures" / "item_texture.json", {
        "resource_pack_name": slug(args.name), "texture_name": "atlas.items",
        "texture_data": icon_map})
    write(rp / "texts" / "en_US.lang", "\n".join(lang) + "\n")
    write(bp / "scripts" / "main.js",
          MAIN_JS.replace("__NAME__", args.name).replace("__NS__", ns)
                 .replace("__ITEMS_JSON__", json.dumps(item_cfg, indent=2)))
    write(bp / "functions" / ns / "give_all.mcfunction",
          "".join(f"give @s {ns}:{i}\n" for i in items)
          + "".join(f"give @s {ns}:{m}_spawn_egg\n" for m in mobs))
    for q in ("low", "medium", "high", "ultra"):
        write(bp / "functions" / ns / f"quality_{q}.mcfunction",
              f'tellraw @s {{"rawtext":[{{"text":"§e{args.name}§r quality: {q}"}}]}}\n')
    write(out / "README.md",
          f"# {args.name}\n\nBedrock addon scaffolded by Minecraft Mod Factory.\n\n"
          f"Install: open `{slug(args.name)}.mcaddon` with Minecraft, enable BP+RP "
          f"on a world (cheats on for commands).\nControls: use item = cast · "
          f"sneak+use = cycle Normal 1/Normal 2/Ultimate · chat `!{ns} give`, "
          f"`!{ns} help`, `!n1` `!n2` `!ult`.\nItems: "
          + ", ".join(f"`{ns}:{i}`" for i in items) + "\n"
          + ("Mobs (spawn eggs included): "
             + ", ".join(f"`{ns}:{m}`" for m in mobs) + "\n" if mobs else ""))

    mcaddon = out / f"{slug(args.name)}.mcaddon"
    with zipfile.ZipFile(mcaddon, "w", zipfile.ZIP_DEFLATED) as z:
        for pack in (bp, rp):
            for f in sorted(pack.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(out))
    print(f"OK  {args.name}: {len(items)} item(s), {len(mobs)} mob(s) "
          f"with 3D model + spawn egg, BP={bp} RP={rp}")
    print(f"OK  package: {mcaddon} ({mcaddon.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
