#!/usr/bin/env python3
"""
generate-vault-index.py — Quintuple-KB Vault Index Generator

Projects the tracked Quintuple-KB file set, parses YAML frontmatter from every
tracked .md file, and emits a single state manifest at
00_Vault-System/Vault-Index-v1.0.md.

GOVERNANCE
----------
This index is GENERATED, never hand-edited. It is a projection of each file's
frontmatter — the source of truth. Hand-editing reintroduces the drift it
exists to eliminate. Regenerate at session close; commit as the session's
final commit. The git history of the index file IS the build-state history.

Scope is the TRACKED FILE SET, not the filesystem: the generator enumerates via
`git ls-files`, so `.gitignore` is the single source of truth for what belongs in
the vault. Untracked/ignored directories are never projected. There is no
in-script deny-list to duplicate or drift from.

GENERATOR v1.2 (2026-10-29) — scope now comes from `git ls-files` (tracked files only):
  * Replaced filesystem `os.walk` + hardcoded `SKIP_DIRS` with git's tracked-file set.
    `SKIP_DIRS` was a duplicated deny-list; AGENTS.md makes `.gitignore` the SSOT.
  * NUL-delimited parsing (filenames contain spaces and em-dashes).
  * `git ls-files` failure is fatal — no silent os.walk fallback.

GENERATOR v1.1 (2026-05-27) — aligned to Vault-Master-Architecture v1.1 / Vault-Architecture-ADR-v1.0:
  * Version column now reads the MANDATORY `version` field (§8.1), not the optional
    `canon_version` (§8.2). A locked/living doc with no `version` shows "—" — the gap is now visible.
  * Self-policing compliance flags added for the v1.1 controlled vocabularies:
      - missing-version      : status ∈ {living, locked, superseded, archived} but no `version` field
      - non-canonical-status : status not in the v1.1 five-state set (or the exempt own-lifecycle set)
      - non-canonical-type   : type not in the v1.1 §8.1 curated enum
    Counts are summarised near the top; in-scope violators are listed in a Compliance section.
    Academy (parked, out of scope) violations are tallied separately so the in-scope signal stays clean.
  Filename and table format are unchanged — all `[[Vault-Index-v1.0]]` references remain intact.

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
import subprocess
from pathlib import Path
from collections import defaultdict

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required: pip install pyyaml")

INDEX_FORMAT_VERSION = "v1.0"          # the index filename/handle — kept stable to preserve references
GENERATOR_VERSION = "v1.2"             # this script's version — emitted in the index frontmatter

# --- VMA v1.1 controlled vocabularies (Vault-Architecture-ADR-v1.0 §5.1 / §6.2) -------------------
CANONICAL_STATUS = {"draft", "living", "locked", "superseded", "archived"}
# own-lifecycle statuses that are legitimate and NOT canonical-document statuses (ADR §5.4):
EXEMPT_STATUS = {"generated", "pending-application"}
# statuses for which `version` is mandatory (ADR §5.1; draft is optional):
VERSION_REQUIRED_STATUS = {"living", "locked", "superseded", "archived"}

CANONICAL_TYPES = {
    # canonical / architecture
    "canonical-document", "canonical-identity-document", "canonical-architecture-document",
    "canonical-framework-document", "canonical-facts", "architectural-decision-record",
    # function & persona doctrine
    "function-blueprint", "persona-charter", "persona-prompt", "persona-kb-routing", "role-charter",
    # operational doctrine (blueprint children)
    "policy", "sop", "framework", "playbook", "handbook", "protocol", "child-document",
    "operational-runbook",
    # research
    "research-briefing", "standing-index", "registry", "strategic-intel", "brief",
    # operational / system
    "meeting-notes", "decision-log", "retrospective", "project-tracking", "plan", "audit",
    "map-of-content", "system-document", "template", "vault-index", "vault-patch", "session-recap",
    # vertical
    "vertical-kb", "brand-design", "personal-record", "narrative", "vertical-adr",
}

# Project-scope convenience: paths under these prefixes are PARKED (out of scope per the
# Academy-defer decision). Their compliance violations are tallied separately, not hidden.
PARKED_PREFIXES = (
    "03_Verticals/02_MindFleet-Academy",
    "03_Verticals/03_MindFleet-Academy-Platform",
    "07_Operations/Vertical-Operations/MindFleet-Academy-Platform",
)


def resolve_vault_root() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).resolve()
    # script expected at <vault>/00_Vault-System/scripts/generate-vault-index.py
    return Path(__file__).resolve().parents[2]


def tracked_md_files(vault_root: Path) -> list:
    """Return vault-relative paths of tracked .md files, per `git ls-files`.

    Git is the scope authority: `.gitignore` is the single source of truth for
    what belongs in the vault. Failure is fatal — never fall back to os.walk.
    """
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=str(vault_root),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
    except FileNotFoundError:
        sys.exit("git not found on PATH — cannot determine the tracked file set")
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", "replace").strip()
        sys.exit(f"git ls-files failed in {vault_root}: {detail or 'unknown error'}")
    rels = [p for p in result.stdout.decode("utf-8").split("\x00") if p.endswith(".md")]
    return sorted(rels)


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


def compliance_flags(fm: dict) -> list:
    """Return v1.1 compliance violations for a cleanly-parsed file (empty list if compliant)."""
    flags = []
    status = str(fm.get("status", "")) if fm.get("status") is not None else ""
    typ = str(fm.get("type", "")) if fm.get("type") is not None else ""

    if status and status not in CANONICAL_STATUS and status not in EXEMPT_STATUS:
        flags.append("non-canonical-status")
    if typ and typ not in CANONICAL_TYPES:
        flags.append("non-canonical-type")
    if status in VERSION_REQUIRED_STATUS and not fm.get("version"):
        flags.append("missing-version")
    return flags


def is_parked(path: str) -> bool:
    return any(path.replace(os.sep, "/").startswith(p) for p in PARKED_PREFIXES)


def main():
    vault_root = resolve_vault_root()
    index_path = vault_root / "00_Vault-System" / "Vault-Index-v1.0.md"

    def rel(p: Path) -> str:
        return str(p.relative_to(vault_root))

    files, exceptions = [], []
    for relpath in tracked_md_files(vault_root):
        fp = vault_root / relpath
        name = Path(relpath).name
        try:
            text = fp.read_text(encoding="utf-8")
        except Exception as e:
            exceptions.append((relpath, f"read-error: {e}"))
            continue
        fm, err = parse_frontmatter(text)
        if err:
            exceptions.append((relpath, err))
            files.append({"path": relpath, "name": name, "fm": {}, "flag": err, "compliance": []})
        else:
            cflags = compliance_flags(fm)
            files.append({"path": relpath, "name": name, "fm": fm,
                          "flag": "; ".join(cflags), "compliance": cflags})

    files.sort(key=lambda f: f["path"])

    by_status, by_type = defaultdict(int), defaultdict(int)
    for f in files:
        by_status[str(f["fm"].get("status", "—"))] += 1
        by_type[str(f["fm"].get("type", "—"))] += 1

    # compliance tallies — in-scope vs parked
    comp_inscope, comp_parked = defaultdict(int), defaultdict(int)
    inscope_violators = []
    for f in files:
        if not f["compliance"]:
            continue
        target = comp_parked if is_parked(f["path"]) else comp_inscope
        for c in f["compliance"]:
            target[c] += 1
        if not is_parked(f["path"]):
            inscope_violators.append((f["path"], "; ".join(f["compliance"])))

    by_folder = defaultdict(list)
    for f in files:
        top = f["path"].split(os.sep)[0] if os.sep in f["path"] else "(root)"
        by_folder[top].append(f)

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    total = len(files)

    def comp_line(d):
        return " · ".join(f"`{k}` {d[k]}" for k in sorted(d)) if d else "none"

    parked_total = sum(comp_parked.values())

    out = []
    out += [
        "---",
        f"title: Vault Index {INDEX_FORMAT_VERSION}",
        "type: vault-index",
        "status: generated",
        f"index_format_version: {INDEX_FORMAT_VERSION}",
        f"generator_version: {GENERATOR_VERSION}",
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
        f"**Generated:** {now}  ·  **Files:** {total}  ·  **Generator:** {GENERATOR_VERSION}",
        "",
        "**By status:** " + " · ".join(f"`{k}` {v}" for k, v in sorted(by_status.items())),
        "",
        "**By type:** " + " · ".join(f"`{k}` {v}" for k, v in sorted(by_type.items())),
        "",
        "**Compliance (v1.1, in-scope):** " + comp_line(comp_inscope)
        + (f"  ·  (+{parked_total} parked Academy violations, out of scope)" if parked_total else ""),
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
                str(fm.get("version", "—")),          # v1.1: mandatory field, not canon_version
                str(fm.get("last_updated", "—")),
                str(fm.get("classification", "—")),
                f["flag"] or "",
            ]) + " |")
        out.append("")

    if inscope_violators:
        out += ["---", "", "## Compliance Flags (VMA v1.1)", "",
                "In-scope files that parse cleanly but violate v1.1 canon (status/type vocabulary "
                "or mandatory `version`). Remediate before the next corpus query. Parked Academy "
                "violations are excluded here and counted in the summary above.",
                "", "| File | Flag |", "|---|---|"]
        out += [f"| {p} | {c} |" for p, c in inscope_violators]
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
    print(f"Wrote {rel(index_path)} — {total} files, {len(exceptions)} exceptions, "
          f"{sum(comp_inscope.values())} in-scope compliance flags "
          f"({parked_total} parked).")


if __name__ == "__main__":
    main()
