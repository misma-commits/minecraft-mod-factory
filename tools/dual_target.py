#!/usr/bin/env python3
"""Dual-target scaffold: ONE spec -> phone (Bedrock) + PC (Java) builds.

Runs scaffold_bedrock.py and scaffold_java.py (Fabric + NeoForge) from the
same name/namespace/item list, then writes a parity report. Stdlib only.

Example:
  python3 tools/dual_target.py --name "Black Clover Grimoires" \
    --namespace bcg --items demon_slayer,wind_grimoire,dark_grimoire \
    --out ./black-clover-dual
"""
import argparse, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(script, *args):
    print(f"$ {script} {' '.join(args)}")
    r = subprocess.run([sys.executable, str(HERE / script), *args],
                       capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode != 0:
        print(r.stderr.strip(), file=sys.stderr)
        sys.exit(f"FAILED: {script}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--name", required=True)
    ap.add_argument("--namespace", required=True)
    ap.add_argument("--items", default="power_blade")
    ap.add_argument("--mobs", default="", help="comma-separated mob ids")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = Path(args.out)
    items = [i.strip() for i in args.items.split(",") if i.strip()]

    run("scaffold_bedrock.py", "--name", args.name, "--namespace",
        args.namespace, "--items", args.items, "--mobs", args.mobs,
        "--out", str(out / "bedrock-phone"))
    run("validate_bedrock.py", str(out / "bedrock-phone"))
    for loader in ("fabric", "neoforge"):
        run("scaffold_java.py", "--name", args.name, "--modid",
            args.namespace, "--loader", loader, "--items", args.items,
            "--out", str(out / f"java-pc-{loader}"))

    mobs = [m.strip() for m in args.mobs.split(",") if m.strip()]
    mob_rows = "\n".join(
        f"| {m} | mob + 3D model + texture + animations + spawn egg "
        f"| entity + model + texture + spawn egg item (agent implements) "
        f"| same concept image both sides |" for m in mobs)
    rows = "\n".join(
        f"| {i} | item + attachable + animations + particles + abilities "
        f"| item + model + lang (abilities: agent implements) | same spec |"
        for i in items)
    (out / "PARITY.md").write_text(
        f"# {args.name} — dual-target parity\n\n"
        "One spec, two builds. Phone and PC are equals; any gap is written "
        "here, never hidden.\n\n"
        "| Content | Bedrock (phone) | Java (PC) | Notes |\n"
        "|---|---|---|---|\n" + rows
        + ("\n" + mob_rows if mob_rows else "") + "\n\n"
        "Controls: Bedrock use = cast, sneak+use = cycle Normal 1/2/Ultimate. "
        "Java keybinds R/F/V (agent wires packets + HUD).\n"
        "VFX: same identity both sides, counts scaled to device budget.\n",
        encoding="utf-8")
    print(f"OK  dual-target builds in {out}: bedrock-phone/, "
          "java-pc-fabric/, java-pc-neoforge/, PARITY.md")


if __name__ == "__main__":
    main()
