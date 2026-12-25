#!/usr/bin/env python3
"""Link selected skills into Claude Code or Codex. Never replace existing entries."""
import argparse
import os
from pathlib import Path
import sys

SKILLS = Path(__file__).resolve().parent / "skills"
HOMES = {"claude": ".claude", "codex": ".agents"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=HOMES)
    parser.add_argument("skills", nargs="*", help="folder names, default: all seven")
    parser.add_argument("--unlink", action="store_true", help="remove only links to this checkout")
    parser.add_argument("--dry-run", action="store_true", help="show changes without writing")
    args = parser.parse_args()
    available = {p.name: p for p in sorted(SKILLS.iterdir())
                 if p.is_dir() and not p.is_symlink() and (p / "SKILL.md").is_file()}
    if not available:
        parser.error("No skills found beside install.py.")
    names = list(dict.fromkeys(args.skills)) or list(available)
    if not set(names) <= set(available):
        parser.error("Choose from: " + ", ".join(available))

    base = Path.home() / HOMES[args.client] / "skills"
    changes = []
    collisions = []
    for name in names:
        src, dest = available[name], base / name
        ours = dest.is_symlink() and os.readlink(dest) == str(src)
        if ours and args.unlink:
            changes.append((src, dest))
        elif not ours and not args.unlink:
            if dest.is_symlink() or dest.exists():
                collisions.append(dest)
            else:
                changes.append((src, dest))

    if collisions:
        for path in collisions:
            print("Already in use:", path, file=sys.stderr)
        parser.error("Nothing changed. Compare existing skills or select other names.")
    if not changes:
        print("Nothing to change.")
        return
    if not args.unlink and not args.dry_run:
        base.mkdir(parents=True, exist_ok=True)
    for src, dest in changes:
        if not args.dry_run:
            if args.unlink:
                if not dest.is_symlink() or os.readlink(dest) != str(src):
                    raise OSError(f"Link changed: {dest}")
                dest.unlink()
            else:
                dest.symlink_to(src, target_is_directory=True)
        print("Unlink" if args.unlink else "Link", dest, "->", src)


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        sys.exit(f"{error}. Check the links listed above before retrying.")
