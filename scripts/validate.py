#!/usr/bin/env python3
"""Validate package structure, local links, script syntax, and JSON fixtures."""

import ast
import json
from pathlib import Path
import re
import sys

from package import sync_metadata

ROOT = Path(__file__).resolve().parents[1]


def validate():
    errors = []
    try:
        sync_metadata(ROOT)
    except (OSError, ValueError, KeyError) as error:
        errors.append(str(error))
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if len(skills) != 13:
        errors.append(f"Expected the coordinating skill and 12 companions, found {len(skills)}.")
    for path in skills:
        text = path.read_text()
        match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        if not match:
            errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
            continue
        name = re.search(r"^name: ([a-z0-9-]+)$", match[1], re.M)
        if not name or name[1] != path.parent.name:
            errors.append(f"{path.relative_to(ROOT)}: skill name must match folder")
        if not re.search(r"^description: \S", match[1], re.M):
            errors.append(f"{path.relative_to(ROOT)}: missing description")
        if not (path.parent / "agents" / "openai.yaml").is_file():
            errors.append(f"{path.relative_to(ROOT)}: missing UI metadata")
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        try:
            if path.suffix == ".py":
                ast.parse(path.read_text(), filename=str(path))
            elif path.suffix == ".json":
                json.loads(path.read_text())
            elif path.suffix == ".md":
                text = path.read_text()
                if "\u2014" in text:
                    errors.append(f"{path.relative_to(ROOT)}: use plain dashes")
                for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
                    if "://" in target or target.startswith("#"):
                        continue
                    local = target.split("#", 1)[0]
                    if not (path.parent / local).exists():
                        errors.append(f"{path.relative_to(ROOT)}: broken link {target}")
        except (OSError, ValueError, SyntaxError) as error:
            errors.append(f"{path.relative_to(ROOT)}: {error}")
    discovery = ROOT / ".agents" / "skills"
    if not discovery.is_symlink() or discovery.resolve() != (ROOT / "skills").resolve():
        errors.append(".agents/skills must link to the canonical skills directory")
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Validated {len(skills)} skills, local links, Python syntax, JSON, and workspace discovery.")
    return 0


if __name__ == "__main__":
    sys.exit(validate())
