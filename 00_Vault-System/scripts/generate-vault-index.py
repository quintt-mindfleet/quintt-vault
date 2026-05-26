#!/usr/bin/env python3
"""
generate-vault-index.py — Quintuple-KB Vault Index Generator

Walks the Quintuple-KB vault, parses YAML frontmatter from every .md file,
and emits a single state manifest at 00_Vault-System/Vault-Index-v1.0.md.

GOVERNANCE
----------
This index is GENERATED, never hand-edited. It is a projection of each file's
frontmatter — the source of truth. Hand-editing reintroduces the drift it
exists to eliminate. Regenerate at session close; commit as the session's
final commit. The git history of the index file IS the build-state history.

USAGE
-----
    # from anywhere, pass the vault root explicitly (recommended):
    python3 generate-vault-index.py /path/to/Quintuple-KB

    # or, if the script lives at 00_Vault-System/scripts/, run with no args
    # and it infers the vault root from its own location:
    python3 00_Vault-System/scripts/generate-vault-index.py

Dependencies: PyYAML  (pip install pyyaml)
"""

import os
import sys
import datetime
from pathlib import Path
from collections import defaultdict

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required: pip install pyyaml")

INDEX_FORMAT_VERSION = "v1.0"
SKIP_DIRS = {".git", ".obsidian", "node_modules", ".trash", ".DS_Store"}


def resolve_vault_root() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).resolve()
    # script expected at <vault>/00_Vault-System/scripts/generate-vault-index.py
    return Path(__file__).resolve().parents[2]


def parse_frontmatter(text):
    """Return (frontmatter_dict_or_None, error_or_None)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "no-frontmatter"
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None, "malformed-fence"
    try:
        fm = yaml.safe_load("\n".join(lines[1:end]))
    except yaml.YAMLError as e:
        first = str(e).splitlines()[0] if str(e) else "yaml-error"
        return None, f"yaml-error: {first}"
    if fm is None:
        return None, "empty-frontmatter"
    if not isinstance(fm, dict):
        return None, "frontmatter-not-mapping"
    return fm, None


def main():
    vault_root = resolve_vault_root()
    index_path = vault_root / "00_Vault-System" / "Vault-Index-v1.0.md"

    def rel(p: Path) -> str:
        return str(p.relative_to(vault_root))

    files, exceptions = [], []
    for dirpath, dirnames, filenames in os.walk(vault_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in sorted(filenames):
            if not fn.endswith(".md"):
                continue
            fp = Path(dirpath) / fn
            try:
                text = fp.read_text(encoding="utf-8")
            except Exception as e:
                exceptions.append((rel(fp), f"read-error: {e}"))
                continue
            fm, err = parse_frontmatter(text)
            if err:
                exceptions.append((rel(fp), err))
                files.append({"path": rel(fp), "name": fn, "fm": {}, "flag": err})
            else:
                files.append({"path": rel(fp), "name": fn, "fm": fm, "flag": None})

    files.sort(key=lambda f: f["path"])

    by_status, by_type = defaultdict(int), defaultdict(int)
    for f in files:
        by_status[str(f["fm"].get("status", "—"))] += 1
        by_type[str(f["fm"].get("type", "—"))] += 1

    by_folder = defaultdict(list)
    for f in files:
        top = f["path"].split(os.sep)[0] if os.sep in f["path"] else "(root)"
        by_folder[top].append(f)

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    total = len(files)
    out = []
    out += [
        "---",
        f"title: Vault Index {INDEX_FORMAT_VERSION}",
        "type: vault-index",
        "status: generated",
        f"index_format_version: {INDEX_FORMAT_VERSION}",
        f"generated: {now}",
        f"file_count: {total}",
        "owner: Anand Ganesan (Founder & MD)",
        "vault_path: Quintuple-KB/00_Vault-System/Vault-Index-v1.0.md",
        "tags: [vault-system, vault-index, generated, live-tracker]",
        "---",
        "",
        f"# Vault Index {INDEX_FORMAT_VERSION}",
        "",
        "> **GENERATED FILE — DO NOT HAND-EDIT.** A projection of every file's "
        "frontmatter (the source of truth). Regenerated at session close by "
        "`generate-vault-index.py`; the git history of this file is the build-state "
        "history. Hand-editing reintroduces the drift this index exists to eliminate.",
        "",
        f"**Generated:** {now}  ·  **Files:** {total}",
        "",
        "**By status:** " + " · ".join(f"`{k}` {v}" for k, v in sorted(by_status.items())),
        "",
        "**By type:** " + " · ".join(f"`{k}` {v}" for k, v in sorted(by_type.items())),
        "",
    ]
    if exceptions:
        out += [f"**Frontmatter exceptions:** {len(exceptions)} "
                "(flagged inline below and listed in the Exceptions section)", ""]
    out += ["---", ""]

    for folder in sorted(by_folder.keys()):
        out += [f"## {folder}", "",
                "| File | Type | Status | Version | Updated | Class | Flag |",
                "|---|---|---|---|---|---|---|"]
        for f in by_folder[folder]:
            fm = f["fm"]
            out.append("| " + " | ".join([
                f["name"],
                str(fm.get("type", "—")),
                str(fm.get("status", "—")),
                str(fm.get("canon_version", "—")),
                str(fm.get("last_updated", "—")),
                str(fm.get("classification", "—")),
                f["flag"] or "",
            ]) + " |")
        out.append("")

    if exceptions:
        out += ["---", "", "## Frontmatter Exceptions", "",
                "Files whose frontmatter could not be parsed cleanly. Each is a "
                "VMA §8 compliance defect — remediate before the next promotion.",
                "", "| File | Issue |", "|---|---|"]
        out += [f"| {p} | {e} |" for p, e in exceptions]
        out.append("")

    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {rel(index_path)} — {total} files, {len(exceptions)} exceptions.")


if __name__ == "__main__":
    main()
