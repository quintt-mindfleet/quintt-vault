#!/usr/bin/env python3
"""Refresh the Academy entry page's directory inventory; never reads file contents."""
from pathlib import Path
import argparse
import os
import sys

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "START-HERE.md"
START = "<!-- ACADEMY-DIRECTORY-INVENTORY:START -->"
END = "<!-- ACADEMY-DIRECTORY-INVENTORY:END -->"


def inventory():
    lines = [START, "", "### Folder inventory (generated)", "",
             "Counts include regular, non-hidden Markdown files under each folder; they do not indicate approval, access rights or completeness. Run the updater after changes. No file contents or individual filenames are listed.", "",
             "| Academy folder | Markdown files in folder and subfolders |", "|---|---:|"]
    for folder in sorted((p for p in ROOT.iterdir() if p.is_dir() and not p.is_symlink() and not p.name.startswith('.')), key=lambda p: p.name.casefold()):
        count = 0
        for _, dirs, files in os.walk(folder, followlinks=False):
            dirs[:] = [d for d in dirs if not d.startswith('.')]
            count += sum(1 for f in files if not f.startswith('.') and f.lower().endswith('.md'))
        name = folder.name.replace('\\', '\\\\').replace('|', '\\|').replace('`', '\\`')
        lines.append(f"| `{name}` | {count} |")
    lines.extend(["", END])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='report stale inventory without writing')
    args = parser.parse_args()
    text = PAGE.read_text(encoding='utf-8')
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        print('Navigation markers missing, duplicated or reversed', file=sys.stderr)
        return 2
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    updated = before + inventory() + after
    if updated == text:
        print('Academy folder inventory is current.')
        return 0
    if args.check:
        print('Academy folder inventory is stale; run the updater.', file=sys.stderr)
        return 1
    PAGE.write_text(updated, encoding='utf-8')
    print('Updated Academy folder inventory.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
