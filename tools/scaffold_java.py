#!/usr/bin/env python3
"""Scaffold a Minecraft Java mod project (Fabric or NeoForge) — stdlib only.

Version numbers are clearly-marked placeholders: the agent (or you) must
verify current Minecraft/loader versions against official docs before
building. Never ship invented version strings.

Example:
  python3 tools/scaffold_java.py --name "Black Clover Grimoires" \
    --modid bcg --loader fabric --out ./black-clover-java
"""
import argparse, json, re, sys
from pathlib import Path


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_") or "mod"


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, (dict, list)):
        content = json.dumps(content, indent=2) + "\n"
    path.write_text(content, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--name", required=True)
    ap.add_argument("--modid", required=True)
    ap.add_argument("--loader", choices=["fabric", "neoforge"], required=True)
    ap.add_argument("--items", default="power_blade")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    modid = slug(args.modid)
    items = [slug(i) for i in args.items.split(",") if i.strip()]
    if not items:
        sys.exit("error: at least one item is required")
    out = Path(args.out)
    pkg = f"com.example.{modid}"
    pkg_dir = out / "src/main/java" / Path(*pkg.split("."))
    cls = "".join(w.title() for w in modid.split("_")) + "Mod"
    consts = "\n".join(
        f'    public static final String {i.upper()} = "{i}";' for i in items)

    write(out / "gradle.properties",
          "# TODO(agent): verify every version against official docs for the\n"
          "# target Minecraft version before building. Placeholders below.\n"
          "minecraft_version=REPLACE_ME\n"
          + ("yarn_mappings=REPLACE_ME\nloader_version=REPLACE_ME\n"
             "fabric_version=REPLACE_ME\n" if args.loader == "fabric"
             else "neoforge_version=REPLACE_ME\n")
          + f"mod_id={modid}\nmod_name={args.name}\nmod_version=1.0.0\n")
    write(out / "settings.gradle",
          "pluginManagement {\n    repositories {\n"
          + ("        maven { url = 'https://maven.fabricmc.net/' }\n"
             if args.loader == "fabric"
             else "        maven { url = 'https://maven.neoforged.net/releases' }\n")
          + "        gradlePluginPortal()\n    }\n}\n"
          f"rootProject.name = '{modid}'\n")
    if args.loader == "fabric":
        write(out / "build.gradle",
              "plugins {\n    id 'fabric-loom' version 'REPLACE_ME' // verify\n"
              "    id 'java'\n}\n\n"
              "dependencies {\n"
              "    minecraft \"com.mojang:minecraft:${project.minecraft_version}\"\n"
              "    mappings \"net.fabricmc:yarn:${project.yarn_mappings}:v2\"\n"
              "    modImplementation \"net.fabricmc:fabric-loader:${project.loader_version}\"\n"
              "    modImplementation \"net.fabricmc:fabric-api:${project.fabric_version}\"\n"
              "}\n")
        write(out / "src/main/resources/fabric.mod.json", {
            "schemaVersion": 1, "id": modid, "version": "1.0.0",
            "name": args.name,
            "description": f"{args.name} — built with Minecraft Mod Factory.",
            "environment": "*",
            "entrypoints": {"main": [f"{pkg}.{cls}"],
                            "client": [f"{pkg}.{cls}Client"]},
            "depends": {"fabricloader": ">=0.15.0", "minecraft": "*",
                        "java": ">=21", "fabric-api": "*"}})
        write(pkg_dir / f"{cls}.java",
              f"package {pkg};\n\n"
              "import net.fabricmc.api.ModInitializer;\n"
              "import net.minecraft.item.Item;\n"
              "import net.minecraft.registry.Registries;\n"
              "import net.minecraft.registry.Registry;\n"
              "import net.minecraft.util.Identifier;\n\n"
              f"public class {cls} implements ModInitializer {{\n"
              f'    public static final String MOD_ID = "{modid}";\n{consts}\n\n'
              "    @Override\n    public void onInitialize() {\n"
              + "".join(
                  f'        Registry.register(Registries.ITEM, '
                  f'Identifier.of(MOD_ID, {i.upper()}), '
                  f'new Item(new Item.Settings().maxCount(1)));\n'
                  for i in items)
              + "        // TODO(agent): abilities, particles, keybind packets.\n"
                "    }\n}\n")
        write(pkg_dir / f"{cls}Client.java",
              f"package {pkg};\n\n"
              "import net.fabricmc.api.ClientModInitializer;\n\n"
              f"public class {cls}Client implements ClientModInitializer {{\n"
              "    @Override\n    public void onInitializeClient() {\n"
              "        // TODO(agent): particle factories, keybinds, renderers.\n"
              "    }\n}\n")
    else:
        write(out / "build.gradle",
              "plugins {\n    id 'java-library'\n"
              "    id 'net.neoforged.moddev' version 'REPLACE_ME' // verify\n}\n\n"
              "neoForge {\n    version = project.neoforge_version\n"
              "    runs {\n        client { client() }\n"
              "        server { server() }\n    }\n"
              f"    mods {{\n        {modid} {{\n"
              "            sourceSet sourceSets.main\n        }\n    }\n}\n")
        write(out / "src/main/resources/META-INF/neoforge.mods.toml",
              'modLoader="javafml"\nloaderVersion="[1,)"\nlicense="MIT"\n'
              f'[[mods]]\nmodId="{modid}"\nversion="1.0.0"\n'
              f'displayName="{args.name}"\n'
              f'description="{args.name} — built with Minecraft Mod Factory."\n')
        write(pkg_dir / f"{cls}.java",
              f"package {pkg};\n\n"
              "import net.minecraft.world.item.Item;\n"
              "import net.neoforged.bus.api.IEventBus;\n"
              "import net.neoforged.fml.common.Mod;\n"
              "import net.neoforged.neoforge.registries.DeferredItem;\n"
              "import net.neoforged.neoforge.registries.DeferredRegister;\n\n"
              f'@Mod({cls}.MOD_ID)\npublic class {cls} {{\n'
              f'    public static final String MOD_ID = "{modid}";\n'
              "    public static final DeferredRegister.Items ITEMS =\n"
              "        DeferredRegister.createItems(MOD_ID);\n"
              + "".join(
                  f'    public static final DeferredItem<Item> {i.upper()} =\n'
                  f'        ITEMS.registerSimpleItem("{i}", '
                  f'new Item.Properties().stacksTo(1));\n' for i in items)
              + f"\n    public {cls}(IEventBus modEventBus) {{\n"
                "        ITEMS.register(modEventBus);\n"
                "        // TODO(agent): abilities, particles, networking.\n"
                "    }\n}\n")

    assets = out / f"src/main/resources/assets/{modid}"
    write(assets / "lang/en_us.json",
          {f"item.{modid}.{i}": i.replace("_", " ").title() for i in items})
    for i in items:
        write(assets / f"models/item/{i}.json",
              {"parent": "minecraft:item/handheld",
               "textures": {"layer0": f"{modid}:item/{i}"}})
    write(out / "README.md",
          f"# {args.name} ({args.loader})\n\nScaffolded by Minecraft Mod Factory.\n\n"
          "1. Verify versions in `gradle.properties` / `build.gradle` against "
          "official docs for your Minecraft version.\n"
          "2. Add item textures under "
          f"`src/main/resources/assets/{modid}/textures/item/`.\n"
          "3. Build: `./gradlew build` → jar in `build/libs/`.\n"
          f"4. Install: put the jar in your `mods/` folder with the "
          f"{args.loader} loader.\n")
    print(f"OK  {args.name} ({args.loader}): {len(items)} item(s) -> {out}")
    print("NOTE versions are placeholders — verify before building.")


if __name__ == "__main__":
    main()
