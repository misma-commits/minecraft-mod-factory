#!/usr/bin/env python3
"""Validate a Bedrock addon directory or .mcaddon — stdlib only.

Checks: every JSON parses, manifests/UUIDs, and the reference chain
item -> attachable -> geometry / texture / animation / particle.
Exit code 0 = PASS, 1 = FAIL.
"""
import json, re, sys, tempfile, zipfile
from pathlib import Path


def load_jsons(root, errors):
    docs = {}
    for f in sorted(root.rglob("*.json")):
        try:
            docs[f] = json.loads(f.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"JSON parse failed: {f.relative_to(root)} ({e})")
    return docs


def validate(root):
    errors, warnings = [], []
    docs = load_jsons(root, errors)
    manifests = [d for f, d in docs.items() if f.name == "manifest.json"]
    if len(manifests) < 2:
        errors.append(f"expected BP+RP manifests, found {len(manifests)}")
    uuids = [m.get("header", {}).get("uuid") for m in manifests]
    if len(set(uuids)) != len(uuids) or None in uuids:
        errors.append(f"manifest header UUIDs missing/duplicated: {uuids}")

    geometries, animations, particles, attachables, items = set(), set(), set(), {}, {}
    for f, d in docs.items():
        for g in d.get("minecraft:geometry", []) if isinstance(d, dict) else []:
            geometries.add(g["description"]["identifier"])
        animations.update(d.get("animations", {}) if isinstance(d, dict) else {})
        pe = d.get("particle_effect", {}) if isinstance(d, dict) else {}
        if pe:
            particles.add(pe["description"]["identifier"])
        att = d.get("minecraft:attachable", {}) if isinstance(d, dict) else {}
        if att:
            attachables[att["description"]["identifier"]] = att["description"]
        it = d.get("minecraft:item", {}) if isinstance(d, dict) else {}
        if it:
            items[it["description"]["identifier"]] = it

    if not items:
        errors.append("no items found")
    for ident in items:
        att = attachables.get(ident)
        if not att:
            errors.append(f"item {ident} has no attachable")
            continue
        geo = att.get("geometry", {}).get("default")
        if geo not in geometries:
            errors.append(f"{ident}: geometry {geo} not found")
        for name, anim in att.get("animations", {}).items():
            if anim not in animations:
                errors.append(f"{ident}: animation {name}={anim} not found")
        tex = att.get("textures", {}).get("default", "")
        if tex and not list(root.rglob(tex.split("/")[-1] + ".png")):
            errors.append(f"{ident}: texture {tex}.png not found")
        ns, short = ident.split(":", 1)
        if f"{ns}:{short}_burst" not in particles:
            warnings.append(f"{ident}: no {ns}:{short}_burst particle")

    for f in root.rglob("*.js"):
        src = f.read_text(encoding="utf-8")
        for ref in re.findall(r'"([a-z0-9_]+:[a-z0-9_]+_burst)"', src):
            if ref not in particles:
                errors.append(f"{f.name}: script references missing particle {ref}")
    return errors, warnings, len(items)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    target = Path(sys.argv[1])
    tmp = None
    if target.suffix in (".mcaddon", ".mcpack", ".zip"):
        tmp = tempfile.TemporaryDirectory()
        with zipfile.ZipFile(target) as z:
            bad = z.testzip()
            if bad:
                sys.exit(f"FAIL zip integrity: {bad}")
            z.extractall(tmp.name)
        root = Path(tmp.name)
    else:
        root = target
    errors, warnings, n_items = validate(root)
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"FAIL  {e}")
    if errors:
        print(f"RESULT: FAIL ({len(errors)} error(s), {n_items} item(s))")
        sys.exit(1)
    print(f"RESULT: PASS ({n_items} item(s), all references resolve)")


if __name__ == "__main__":
    main()
