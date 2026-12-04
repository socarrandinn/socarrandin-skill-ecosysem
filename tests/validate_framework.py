#!/usr/bin/env python3
"""Structural preflight for the skills framework; uses only the standard library."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_ROOT = ROOT / "plugins"
MARKETPLACE_PATH = ROOT / ".agents" / "plugins" / "marketplace.json"
PLUGINS = {
    "architecture-clone-plugins": "architecture-clone",
    "ebook-studio-plugins": "ebook-studio",
    "socarrandin-expo-plugins": "socarrandin-expo",
    "vida-en-historias-plugins": "vida-en-historias",
}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def fail(errors: list[str], path: Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def frontmatter(path: Path, errors: list[str]) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.DOTALL)
    if not match:
        fail(errors, path, "missing YAML frontmatter")
        return {}

    values: dict[str, str] = {}
    for key in ("name", "description"):
        field = re.search(rf"(?m)^{key}:\s*(.+)$", match.group(1))
        if not field or not field.group(1).strip():
            fail(errors, path, f"missing {key}")
        else:
            values[key] = field.group(1).strip()
    return values


def main() -> int:
    errors: list[str] = []
    seen: dict[str, Path] = {}

    try:
        marketplace = json.loads(MARKETPLACE_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(errors, MARKETPLACE_PATH, "missing marketplace")
        marketplace = {}
    except json.JSONDecodeError as exc:
        fail(errors, MARKETPLACE_PATH, f"invalid JSON: {exc}")
        marketplace = {}

    if marketplace.get("name") != "socarrandin-skills":
        fail(errors, MARKETPLACE_PATH, "name must be 'socarrandin-skills'")

    entries = marketplace.get("plugins", [])
    if not isinstance(entries, list):
        fail(errors, MARKETPLACE_PATH, "plugins must be an array")
        entries = []

    marketplace_plugins: dict[str, dict] = {}
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("name"), str):
            fail(errors, MARKETPLACE_PATH, "every plugin entry must have a name")
            continue
        name = entry["name"]
        if name in marketplace_plugins:
            fail(errors, MARKETPLACE_PATH, f"duplicate marketplace entry: {name}")
        marketplace_plugins[name] = entry

        expected_path = f"./plugins/{name}"
        if entry.get("source") != {"source": "local", "path": expected_path}:
            fail(errors, MARKETPLACE_PATH, f"{name} source must point to {expected_path}")
        policy = entry.get("policy", {})
        if policy.get("installation") not in {"NOT_AVAILABLE", "AVAILABLE", "INSTALLED_BY_DEFAULT"}:
            fail(errors, MARKETPLACE_PATH, f"{name} has invalid installation policy")
        if policy.get("authentication") not in {"ON_INSTALL", "ON_USE"}:
            fail(errors, MARKETPLACE_PATH, f"{name} has invalid authentication policy")
        if not entry.get("category"):
            fail(errors, MARKETPLACE_PATH, f"{name} is missing category")

    if set(marketplace_plugins) != set(PLUGINS):
        fail(errors, MARKETPLACE_PATH, "entries must match the declared plugin folders")

    for folder, orchestrator in PLUGINS.items():
        plugin = PLUGIN_ROOT / folder
        manifest_path = plugin / ".codex-plugin" / "plugin.json"
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            fail(errors, manifest_path, "missing manifest")
            continue
        except json.JSONDecodeError as exc:
            fail(errors, manifest_path, f"invalid JSON: {exc}")
            continue

        if manifest.get("name") != folder:
            fail(errors, manifest_path, "name must match the plugin directory")
        if manifest.get("skills") != "./skills/":
            fail(errors, manifest_path, "skills must be './skills/'")
        if not re.fullmatch(r"\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?", manifest.get("version", "")):
            fail(errors, manifest_path, "version must be semver")

        skill_root = plugin / "skills"
        found_names: set[str] = set()
        for skill_file in sorted(skill_root.glob("*/SKILL.md")):
            values = frontmatter(skill_file, errors)
            name = values.get("name")
            if not name:
                continue
            found_names.add(name)
            if not NAME_RE.fullmatch(name):
                fail(errors, skill_file, "name must be lowercase kebab-case")
            if skill_file.parent.name != name:
                fail(errors, skill_file, "folder must match frontmatter name")
            if name in seen:
                fail(errors, skill_file, f"duplicate skill name; first seen in {seen[name].relative_to(ROOT)}")
            seen[name] = skill_file

            text = skill_file.read_text(encoding="utf-8")
            for relative in re.findall(r"(?:references|scripts|assets)/[A-Za-z0-9_./-]+", text):
                relative = relative.rstrip("`'\"),.:")
                if "<" not in relative and not (skill_file.parent / relative).exists():
                    fail(errors, skill_file, f"referenced resource does not exist: {relative}")

        if orchestrator not in found_names:
            fail(errors, skill_root, f"missing orchestrator skill {orchestrator}")

    if errors:
        print("Framework validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"OK: marketplace, {len(PLUGINS)} plugins, {len(seen)} unique skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
