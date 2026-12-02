#!/usr/bin/env python3
"""Inspect or install the complete skill pack without overwriting existing skills."""

import argparse
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def inventory(destination):
    rows = []
    for source in sorted((ROOT / "skills").iterdir()):
        if not (source / "SKILL.md").is_file():
            continue
        target = destination / source.name
        if target.is_symlink() and target.resolve() == source.resolve():
            state = "installed"
        elif os.path.lexists(target):
            state = "conflict"
        else:
            state = "missing"
        rows.append((source, target, state))
    return rows


def install(rows):
    conflicts = [str(target) for _, target, state in rows if state == "conflict"]
    if conflicts:
        raise ValueError("Existing paths conflict: " + ", ".join(conflicts))
    created = []
    try:
        for source, target, state in rows:
            if state == "missing":
                target.parent.mkdir(parents=True, exist_ok=True)
                target.symlink_to(source, target_is_directory=True)
                created.append(target)
    except OSError:
        for target in reversed(created):
            target.unlink()
        raise
    return len(created)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    default_root = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    parser.add_argument("--dest", type=Path, default=default_root / "skills")
    parser.add_argument("--install", action="store_true", help="link missing skills after checking conflicts")
    args = parser.parse_args(argv)
    destination = args.dest.expanduser().resolve()
    rows = inventory(destination)
    if not rows:
        print("error: No skills found. Run this script from an intact checkout.")
        return 2
    try:
        if args.install:
            added = install(rows)
            print(f"Installed {added} skills; {len(rows) - added} already installed. Destination: {destination}")
        else:
            print(f"Destination: {destination}")
            for source, _, state in rows:
                print(f"{source.name}: {state}")
        print("Help: --install links the pack; --dest selects another directory; --help shows options.")
        return 0
    except (OSError, ValueError) as error:
        print(f"error: {error}")
        print("Hint: choose a writable --dest without conflicting paths; existing files were not replaced.")
        return 2


if __name__ == "__main__":
    sys.exit(main())
