#!/usr/bin/env python3
"""
generate-review-register.py — projects the review state of the vault.

Why this exists
---------------
A revision schedule kept by hand goes stale in the same way the documents it
tracks do. So the register is generated from frontmatter, exactly like
Vault-Index-v1.0.md, and never hand-edited.

Frontmatter fields read (all optional; see the Function Branch Kit §4):
    last_reviewed:   2026-12-24          ISO date of the last review
    review_cycle:    90d                 {30d,60d,90d,180d,365d,event-only}
    review_owner:    salespod            pod or role accountable for review
    review_triggers: [price-change, ...] named events that force review

`next_review` is COMPUTED here and must never be written into a document. A
hand-written next-review date is a date that lies within a week.

Output
------
00_Vault-System/Review-Register-v1.0.md   (generated; do not hand-edit)

Buckets
-------
1. Overdue                  next_review < today
2. Due within 30 days       today <= next_review <= today+30
3. Scheduled                next_review > today+30
4. Event-triggered only     review_cycle: event-only, no calendar date
5. No cycle set             counted by top-level folder (the debt to clear)

Usage
-----
    python3 00_Vault-System/scripts/generate-review-register.py
    python3 ... --as-of 2027-03-31
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys
from collections import Counter
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML required: pip install pyyaml")

GENERATOR_VERSION = "v1.0"
OUT_REL = "00_Vault-System/Review-Register-v1.0.md"

# Documents outside a live review obligation.
EXCLUDED_STATUS = {
    "superseded", "archived", "void", "deprecated", "withdrawn",
    "session-recap", "adr-superseded",
}
# Directories that are not documents under review.
EXCLUDED_DIRS = {".git", "node_modules", ".obsidian", "09_Archive"}

CYCLE_RE = re.compile(r"^\s*(\d{1,3})\s*d\s*$", re.I)


def resolve_vault_root() -> Path:
    here = Path(__file__).resolve()
    for parent in [here.parent, *here.parents]:
        if (parent / "00_Vault-System").is_dir():
            return parent
    return Path.cwd()


def tracked_md_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDED_DIRS]
        for name in filenames:
            if name.endswith(".md"):
                yield Path(dirpath) / name


def parse_frontmatter(text: str):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    try:
        fm = yaml.safe_load(text[4:end])
    except yaml.YAMLError:
        return None
    return fm if isinstance(fm, dict) else None


def as_date(value):
    if isinstance(value, dt.date):
        return value
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%Y/%m/%d"):
            try:
                return dt.datetime.strptime(value.strip(), fmt).date()
            except ValueError:
                continue
    return None


def parse_cycle(value):
    """Return (kind, days). kind ∈ {'calendar', 'event-only', None}."""
    if value is None:
        return None, None
    s = str(value).strip().lower()
    if s in {"event-only", "event", "on-event", "trigger"}:
        return "event-only", None
    m = CYCLE_RE.match(s)
    if m:
        return "calendar", int(m.group(1))
    # bare integer, e.g. 90
    if s.isdigit():
        return "calendar", int(s)
    return None, None


def collect(root: Path, as_of: dt.date):
    rows, no_cycle, invalid = [], [], []
    for path in tracked_md_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        fm = parse_frontmatter(text)
        if not fm:
            continue
        rel = str(path.relative_to(root))
        status = str(fm.get("status", "")).strip().lower()
        if status in EXCLUDED_STATUS:
            continue

        last = as_date(fm.get("last_reviewed"))
        kind, days = parse_cycle(fm.get("review_cycle"))
        owner = str(fm.get("review_owner", "") or "").strip()
        triggers = fm.get("review_triggers") or []
        if isinstance(triggers, str):
            triggers = [t.strip() for t in triggers.split(",") if t.strip()]

        if kind is None and days is None:
            no_cycle.append(rel)
            continue
        if kind == "event-only":
            rows.append(dict(rel=rel, kind="event-only", last=last, days=None,
                             next=None, owner=owner, triggers=triggers,
                             title=str(fm.get("title", "") or ""), status=status))
            continue
        if last is None:
            invalid.append((rel, "cycle set but no last_reviewed"))
            continue
        nxt = last + dt.timedelta(days=days)
        rows.append(dict(rel=rel, kind="calendar", last=last, days=days,
                         next=nxt, owner=owner, triggers=triggers,
                         title=str(fm.get("title", "") or ""), status=status))
    return rows, no_cycle, invalid


def bucketise(rows, as_of: dt.date):
    overdue, due30, scheduled = [], [], []
    for r in rows:
        if r["kind"] == "event-only":
            continue
        delta = (r["next"] - as_of).days
        r["delta"] = delta
        if delta < 0:
            overdue.append(r)
        elif delta <= 30:
            due30.append(r)
        else:
            scheduled.append(r)
    overdue.sort(key=lambda r: r["next"])
    due30.sort(key=lambda r: r["next"])
    scheduled.sort(key=lambda r: r["next"])
    return overdue, due30, scheduled


def fmt_row(r):
    trig = ", ".join(r["triggers"]) if r["triggers"] else "—"
    if r["kind"] == "event-only":
        return f"| `{r['rel']}` | {r['title'][:52]} | {r['owner'] or '—'} | event-only | {trig} |"
    state = f"{r['delta']:+d}d" if r["delta"] < 0 else f"in {r['delta']}d"
    return (f"| `{r['rel']}` | {r['title'][:52]} | {r['owner'] or '—'} | "
            f"{r['next'].isoformat()} ({state}) | {trig} |")


def render(root: Path, as_of: dt.date, rows, no_cycle, invalid):
    overdue, due30, scheduled = bucketise(rows, as_of)
    event_only = [r for r in rows if r["kind"] == "event-only"]
    folder_counts = Counter(p.split("/")[0] for p in no_cycle)
    top_folders = folder_counts.most_common(12)

    L = []
    L.append("---")
    L.append("title: Review Register v1.0")
    L.append("type: generated-register")
    L.append("status: generated")
    L.append("version: v1.0")
    L.append(f"generator: generate-review-register.py {GENERATOR_VERSION}")
    L.append(f"as_of: {as_of.isoformat()}")
    L.append("owner: Anand Ganesan (Founder & MD)")
    L.append("generated: true")
    L.append("hand_edit: forbidden")
    L.append("vault_path: Quintuple-KB/00_Vault-System/Review-Register-v1.0.md")
    L.append("tags: [vault-system, register, generated, review]")
    L.append("---")
    L.append("")
    L.append("# Review Register v1.0")
    L.append("")
    L.append(f"**Generated {as_of.isoformat()} from frontmatter. Do not edit this file.** "
             "The source of truth is the `review_cycle`, `last_reviewed`, `review_owner` and "
             "`review_triggers` fields in each document.")
    L.append("")
    L.append("**What the states mean.** *Due* — review at the next weekly merge window. "
             "*Overdue* — the document keeps its authority but may not be quoted in a "
             "client-facing artefact. *Overdue by a full cycle* — presumed stale: it may not be "
             "executed from. *Event fired* — due immediately, regardless of calendar.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 1 — Headline")
    L.append("")
    L.append("| Measure | Count |")
    L.append("|---|---|")
    L.append(f"| Documents with a calendar cycle | {sum(1 for r in rows if r['kind']=='calendar')} |")
    L.append(f"| Event-only documents | {len(event_only)} |")
    L.append(f"| **Overdue** | **{len(overdue)}** |")
    L.append(f"| Due within 30 days | {len(due30)} |")
    L.append(f"| Scheduled beyond 30 days | {len(scheduled)} |")
    L.append(f"| Documents with no cycle set | {len(no_cycle)} |")
    L.append(f"| Malformed review fields | {len(invalid)} |")
    L.append("")
    L.append("## 2 — Overdue")
    L.append("")
    if overdue:
        L.append("| Document | Title | Owner | Next review | Triggers |")
        L.append("|---|---|---|---|---|")
        L.extend(fmt_row(r) for r in overdue)
    else:
        L.append("_Nothing overdue._")
    L.append("")
    L.append("## 3 — Due within 30 days")
    L.append("")
    if due30:
        L.append("| Document | Title | Owner | Next review | Triggers |")
        L.append("|---|---|---|---|---|")
        L.extend(fmt_row(r) for r in due30)
    else:
        L.append("_Nothing due in the next 30 days._")
    L.append("")
    L.append("## 4 — Event-triggered")
    L.append("")
    L.append("These documents are reviewed when a named event fires, not on a calendar. "
             "The merge that fires an event records what it invalidated.")
    L.append("")
    if event_only:
        L.append("| Document | Title | Owner | Cycle | Triggers |")
        L.append("|---|---|---|---|---|")
        L.extend(fmt_row(r) for r in event_only)
    else:
        L.append("_No event-only documents._")
    L.append("")
    L.append("## 5 — Scheduled")
    L.append("")
    if scheduled:
        L.append("| Document | Title | Owner | Next review | Triggers |")
        L.append("|---|---|---|---|---|")
        L.extend(fmt_row(r) for r in scheduled)
    else:
        L.append("_Nothing scheduled._")
    L.append("")
    L.append("## 6 — No cycle set (the debt)")
    L.append("")
    L.append(f"{len(no_cycle)} documents carry no review obligation. Seeding is done "
             "function by function as each branch opens, not by a vault-wide sweep.")
    L.append("")
    if top_folders:
        L.append("| Folder | Documents without a cycle |")
        L.append("|---|---|")
        for folder, count in top_folders:
            L.append(f"| `{folder}/` | {count} |")
    L.append("")
    if invalid:
        L.append("## 7 — Malformed")
        L.append("")
        L.append("| Document | Problem |")
        L.append("|---|---|")
        for rel, problem in invalid[:40]:
            L.append(f"| `{rel}` | {problem} |")
        L.append("")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--as-of", help="ISO date to compute against (default: today)")
    ap.add_argument("--out", help=f"output path (default: {OUT_REL})")
    args = ap.parse_args()

    root = resolve_vault_root()
    as_of = as_date(args.as_of) if args.as_of else dt.date.today()
    if as_of is None:
        sys.exit("--as-of must be YYYY-MM-DD")

    rows, no_cycle, invalid = collect(root, as_of)
    text = render(root, as_of, rows, no_cycle, invalid)
    out = root / (args.out or OUT_REL)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")

    overdue = sum(1 for r in rows if r["kind"] == "calendar" and (r["next"] - as_of).days < 0)
    print(f"Wrote {out.relative_to(root)} — {len(rows)} tracked, {overdue} overdue, "
          f"{len(no_cycle)} without a cycle, {len(invalid)} malformed.")


if __name__ == "__main__":
    main()
