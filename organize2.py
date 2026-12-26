#!/usr/bin/env python3
"""Organize the files in a folder into subfolders named by file extension.

Interactive:
    python3 organize2.py

Non-interactive:
    python3 organize2.py ~/Downloads
    python3 organize2.py ~/Downloads --dry-run

Safety rules:
- Only files directly inside the chosen folder are moved (no recursion).
- Hidden files (names starting with "."), this script, and organize2.exe are left alone.
- Files with no extension are left where they are.
- An existing file is never overwritten; a numbered name is used instead.
- Symbolic links are left alone.
"""

import argparse
import os
import shutil
import sys

SKIP_NAMES = {"organize2.py", "organize2.exe"}


def clean_path(text):
    value = str(text).strip().strip('"').strip("'")
    return os.path.abspath(os.path.expanduser(value))


def unique_destination(folder, filename):
    candidate = os.path.join(folder, filename)
    if not os.path.lexists(candidate):
        return candidate
    stem, ext = os.path.splitext(filename)
    n = 1
    while True:
        candidate = os.path.join(folder, f"{stem} ({n}){ext}")
        if not os.path.lexists(candidate):
            return candidate
        n += 1


def organize(path, dry_run=False):
    """Move files in path into extension subfolders. Returns (moved, skipped, errors)."""
    moved = []
    skipped = []
    errors = []

    try:
        names = sorted(os.listdir(path))
    except OSError as exc:
        errors.append(f"Could not read folder: {exc}")
        return moved, skipped, errors

    script_path = os.path.abspath(__file__)

    for name in names:
        source = os.path.join(path, name)

        if name.startswith("."):
            skipped.append((name, "hidden file"))
            continue
        if name in SKIP_NAMES or os.path.abspath(source) == script_path:
            skipped.append((name, "organizer program"))
            continue
        if os.path.islink(source):
            skipped.append((name, "symbolic link"))
            continue
        if not os.path.isfile(source):
            continue

        _stem, extension = os.path.splitext(name)
        extension = extension[1:].lower()
        if not extension:
            skipped.append((name, "no extension"))
            continue

        destination_folder = os.path.join(path, extension)
        if os.path.lexists(destination_folder) and not os.path.isdir(destination_folder):
            errors.append(f"{name}: '{extension}' exists and is not a folder")
            continue

        destination = unique_destination(destination_folder, name)
        renamed = os.path.basename(destination) != name
        label = f"{name} -> {extension}/{os.path.basename(destination)}"
        if renamed:
            label += " (name already taken)"

        if dry_run:
            moved.append(label)
            continue

        try:
            if not os.path.isdir(destination_folder):
                os.makedirs(destination_folder)
            # Re-check right before moving so an existing file is not replaced.
            if os.path.lexists(destination):
                destination = unique_destination(destination_folder, name)
            shutil.move(source, destination)
            moved.append(label)
        except OSError as exc:
            errors.append(f"{name}: {exc}")

    return moved, skipped, errors


def print_report(moved, skipped, errors, dry_run):
    verb = "Would move" if dry_run else "Moved"
    if moved:
        print(f"{verb} {len(moved)} file(s):")
        for item in moved:
            print(f"  {item}")
    else:
        print("No files to organize.")
    if skipped:
        print(f"Left in place {len(skipped)} item(s):")
        for name, reason in skipped:
            print(f"  {name} ({reason})")
    if errors:
        print(f"{len(errors)} problem(s):")
        for item in errors:
            print(f"  {item}")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Organize a folder's files by file extension.")
    parser.add_argument("path", nargs="?", help="folder to organize (prompted if omitted)")
    parser.add_argument("--dry-run", action="store_true", help="show what would move without moving anything")
    args = parser.parse_args(argv)

    raw = args.path
    if raw is None:
        try:
            raw = input("Enter Path:\n")
        except EOFError:
            print()
            print("No folder given.", file=sys.stderr)
            return 1

    path = clean_path(raw)
    if not os.path.isdir(path):
        print(f"Error: '{raw}' is not a folder.", file=sys.stderr)
        return 2

    moved, skipped, errors = organize(path, dry_run=args.dry_run)
    print_report(moved, skipped, errors, args.dry_run)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
