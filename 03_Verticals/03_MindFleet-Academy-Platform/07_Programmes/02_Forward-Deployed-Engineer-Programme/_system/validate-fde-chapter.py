#!/usr/bin/env python3
"""validate-fde-chapter.py — the CAS Addendum §10 eleven-point gate, executable.

Evaluated once, reused across every FDE chapter. Replaces the ad-hoc grep/awk
harnesses that produced four confirmed false failures during early authoring.

Usage
-----
    python3 validate-fde-chapter.py                     # all F1 chapters by default
    python3 validate-fde-chapter.py PATH [PATH ...]     # specific files
    python3 validate-fde-chapter.py --dir PATH          # every F*.md in a directory
    python3 validate-fde-chapter.py --self-test         # mutation-test the validator itself

Exit codes: 0 all pass, 1 any failure, 2 self-test failure.

Design notes
------------
* No dependencies beyond PyYAML.
* Layer-aware: attribution/source are REQUIRED for Layer A/B and FORBIDDEN for
  Layer C (CAS Addendum §9); trademark is Layer C only.
* Gate 8 is a real conditional, not a no-op: tool_volatility: fast requires
  durable_core.
* The self-test applies known-bad mutations to a real chapter and asserts each is
  caught. Run it after changing any check. A validator that has never failed on
  bad input is a validator that has never been tested.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML required: python3 -m pip install pyyaml (or use a venv; PEP 668)")

def _find_vault_root() -> Path:
    """Walk up until the FDE blueprint is found, so depth is not hardcoded."""
    for parent in Path(__file__).resolve().parents:
        if (parent / "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/FDE-Programme-Blueprint-v1.0.md").is_file():
            return parent
    sys.exit("FATAL: could not locate vault root containing the FDE Blueprint")


VAULT_ROOT = _find_vault_root()
CANON_ROOT = VAULT_ROOT / "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon"
DEFAULT_DIR = CANON_ROOT / "F1-Foundations-and-Core-Engineering"
BLUEPRINT = VAULT_ROOT / "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/FDE-Programme-Blueprint-v1.0.md"

APPARATUS_H2 = [
    "SMART Learning Outcomes",
    "Canonical Citation Format",
    "Canonical Definitions Glossary",
    "CHANGELOG",
]
SEGMENT_COUNT = 7
H2_COUNT = SEGMENT_COUNT + len(APPARATUS_H2)  # 11
TOTAL_MINUTES = 200
FORBIDDEN_KEYS = ("delivery_pair", "parent_chapter", "vertical", "subject")
LAYER_AB_ONLY = ("attribution", "source")
# Structural test for assessment leakage. Deliberately NOT `grep -i 'answer:'`,
# which matches prose such as "no right answer:" and produced a false failure.
LEAK_PATTERNS = (
    r"^\|\s*(Q\d+|Question|Answer)\s*\|",
    r"^>\s*\*\*Model answer",
    r"\bcorrect_option\b",
    r"\bcanonical_answer\b",
)
STRAND_WEEKS = {
    "F1": (1, 2), "F2": (3, 5), "F3": (6, 7), "F4": (8, 9), "F5": (10, 12),
}


@dataclass
class Result:
    path: Path
    failures: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.failures


def load_blueprint() -> tuple[dict[str, str], set[str]]:
    """Return (chapter_id -> slug, tracked paths) from the ratified Blueprint."""
    text = BLUEPRINT.read_text(encoding="utf-8")
    row = re.compile(r"\|\s*(F[1-5]\.\d\.\d)\s*\|\s*\d+\s*\|[^|]+\|\s*`([^`]+)`\s*\|")
    inventory = {m.group(1): m.group(2) for m in row.finditer(text)}
    if not inventory:
        sys.exit(f"FATAL: parsed 0 rows from {BLUEPRINT} — refusing to validate against an empty inventory")
    tracked = {
        p for p in subprocess.run(
            ["git", "ls-files"], cwd=VAULT_ROOT, capture_output=True, text=True
        ).stdout.split("\n") if p
    }
    return inventory, tracked


def parse(text: str) -> tuple[dict, str, list[str]]:
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("no YAML frontmatter block delimited by ---")
    return yaml.safe_load(parts[1]) or {}, parts[2], [
        ln[3:].strip() for ln in text.splitlines() if ln.startswith("## ")
    ]


def check(path: Path, inventory: dict[str, str], tracked: set[str]) -> Result:
    res = Result(path)
    text = path.read_text(encoding="utf-8")
    fname = path.name

    # --- Gate 1: frontmatter parses -------------------------------------------
    try:
        fm, body, h2 = parse(text)
    except Exception as exc:
        res.failures.append(f"1  frontmatter/parse: {exc}")
        return res
    if not isinstance(fm, dict):
        res.failures.append("1  frontmatter is not a mapping")
        return res

    segs = fm.get("segments") or []
    cid = str(fm.get("chapter_id", ""))
    layer = str(fm.get("layer", ""))
    seg_minutes = [s.get("minutes") for s in segs if isinstance(s, dict)]

    # --- Gate 2: segments sum ------------------------------------------------
    if not segs:
        res.failures.append("2  segments[] missing or empty")
    elif not all(isinstance(m, int) for m in seg_minutes):
        res.failures.append("2  a segment has a non-integer minutes value")
    elif sum(seg_minutes) != fm.get("total_minutes") or sum(seg_minutes) != TOTAL_MINUTES:
        res.failures.append(
            f"2  segments sum {sum(seg_minutes)} != total_minutes {fm.get('total_minutes')} != {TOTAL_MINUTES}"
        )

    # --- Gate 3: chapter_id form ---------------------------------------------
    if not re.fullmatch(r"F[1-5]\.[1-3]\.[1-3]", cid):
        res.failures.append(f"3  chapter_id {cid!r} does not match ^F[1-5]\\.[1-3]\\.[1-3]$")

    # --- Gate 4: in Blueprint inventory --------------------------------------
    if cid not in inventory:
        res.failures.append(f"4  chapter_id {cid!r} absent from Blueprint §2.4 inventory")

    # --- Gate 5: filename == {chapter_id}_{slug}.md --------------------------
    # The Blueprint slug column already includes the chapter_id prefix; do not
    # prepend it again (this exact mistake caused a false failure on first use).
    if cid in inventory:
        expected = f"{inventory[cid]}.md"
        if fname != expected:
            res.failures.append(f"5  filename {fname!r} != Blueprint slug {expected!r}")
        vp = str(fm.get("vault_path", ""))
        if not vp.endswith(fname):
            res.failures.append(f"5  vault_path does not end with {fname!r}")
    if str(fm.get("vault_path", "")).split("/")[-1] != fname:
        res.failures.append("5  vault_path basename disagrees with on-disk filename")

    # --- Gate 6: strand <-> week ---------------------------------------------
    weeks = STRAND_WEEKS.get(cid[:2])
    week = fm.get("week")
    if weeks and isinstance(week, int) and not (weeks[0] <= week <= weeks[1]):
        res.failures.append(f"6  week {week} outside strand {cid[:2]} range {weeks[0]}-{weeks[1]}")
    unit = str(fm.get("unit_id", ""))
    if not re.fullmatch(r"U([1-9]|1[0-2])", unit):
        res.failures.append(f"6  unit_id {unit!r} not U1..U12")
    elif weeks and isinstance(week, int) and unit != f"U{week}":
        # Convention used by the ratified chain: unit index tracks week within the strand.
        res.notes.append(f"6  note: unit_id {unit} differs from week {week} (legal, verify intent)")

    # --- Gate 7: agent_scope + no assessment leakage -------------------------
    if fm.get("agent_scope") != "tutor":
        res.failures.append(f"7  agent_scope is {fm.get('agent_scope')!r}, expected 'tutor'")
    for pat in LEAK_PATTERNS:
        if re.search(pat, body, re.MULTILINE):
            res.failures.append(f"7  assessment content leaked into body (pattern {pat!r})")

    # --- Gate 8: fast => durable_core ---------------------------------------
    vol = fm.get("tool_volatility")
    if vol not in ("durable", "fast"):
        res.failures.append(f"8  tool_volatility {vol!r} not in (durable, fast)")
    if vol == "fast" and not str(fm.get("durable_core", "")).strip():
        res.failures.append("8  tool_volatility: fast requires a non-empty durable_core")

    # --- Gate 9: headings == segments in order ------------------------------
    titles = [s.get("title") for s in segs if isinstance(s, dict)]
    if len(h2) != H2_COUNT:
        res.failures.append(f"9  {len(h2)} H2 headings, expected {H2_COUNT}")
    if h2[:SEGMENT_COUNT] != titles:
        res.failures.append(f"9  segment H2s do not match segments[] order\n     file: {h2[:SEGMENT_COUNT]}\n     segs: {titles}")
    if h2[SEGMENT_COUNT:] != APPARATUS_H2:
        res.failures.append(f"9  apparatus H2s {h2[SEGMENT_COUNT:]} != {APPARATUS_H2}")
    types = [s.get("type") for s in segs if isinstance(s, dict)]
    if types and types[0] != "hook":
        res.failures.append("9  first segment is not type 'hook'")
    if types and types[-1] != "closer":
        res.failures.append("9  last segment is not type 'closer'")
    acts = [m for s, m in zip(segs, seg_minutes) if isinstance(s, dict) and s.get("type") == "activity"]
    others = [m for s, m in zip(segs, seg_minutes) if isinstance(s, dict) and s.get("type") != "activity"]
    if acts and others and max(acts) <= max(others):
        res.failures.append(f"9  activity ({max(acts)} min) is not strictly the largest segment (max other {max(others)})")

    # --- Gate 10: wikilinks resolve -----------------------------------------
    for target in {t.strip() for t in re.findall(r"\[\[([^\]|#]+)", text)}:
        if not any(p == f"{target}.md" or p.endswith(f"/{target}.md") for p in tracked):
            res.failures.append(f"10 [[{target}]] resolves to no tracked file")

    # --- Gate 11: forbidden keys --------------------------------------------
    for key in FORBIDDEN_KEYS:
        if key in fm:
            res.failures.append(f"11 forbidden frontmatter key {key!r} present")

    # --- Layer contract (CAS Addendum §9), beyond the numbered eleven --------
    if layer not in ("A", "B", "C"):
        res.failures.append(f"L  layer {layer!r} not in (A, B, C)")
    elif layer in ("A", "B"):
        for key in LAYER_AB_ONLY:
            if not str(fm.get(key, "")).strip():
                res.failures.append(f"L  Layer {layer} requires non-empty {key!r}")
    else:  # Layer C
        for key in LAYER_AB_ONLY:
            if key in fm:
                res.failures.append(f"L  Layer C must omit {key!r} (CAS Addendum §9)")

    # --- House style / structural sanity ------------------------------------
    if "\t" in text:
        res.failures.append("S  literal tab character present")
    if text.count("\n```") % 2:
        res.failures.append("S  odd number of ``` fences (unclosed code block)")
    if fm.get("status") != "draft":
        res.failures.append(f"S  status is {fm.get('status')!r}, expected 'draft' pending ratification")
    if not re.search(r"^\|\s*v1\.0\s*\|", text, re.MULTILINE):
        res.failures.append("S  no CHANGELOG row")
    return res


# ---------------------------------------------------------------------------
# Self-test: every check must fail on deliberately broken input.
# ---------------------------------------------------------------------------
MUTATIONS: list[tuple[str, str, "callable"]] = [
    ("drop the closer H2", "9  ", lambda t: t.replace("## What You Now Know", "## Wrap Up", 1)),
    ("demote one segment H2", "9  ", lambda t: t.replace("## MindFleet Integration Map", "#### MindFleet Integration Map", 1)),
    ("shift a segment's minutes", "2  ", lambda t: re.sub(r"(minutes: )15", r"\g<1>20", t, count=1)),
    ("leave a fence open", "S  ", lambda t: t.rstrip() + "\n```text\nunclosed\n"),
    ("add a forbidden key", "11 ", lambda t: t.replace("agent_scope: tutor", "agent_scope: tutor\ndelivery_pair: x", 1)),
    ("leak an answer table", "7  ", lambda t: t.replace("## SMART Learning Outcomes", "## SMART Learning Outcomes\n\n| Question | Answer |\n|---|---|\n| q | a |", 1)),
    ("drift agent_scope", "7  ", lambda t: t.replace("agent_scope: tutor", "agent_scope: author", 1)),
    ("empty durable_core on fast", "8  ", lambda t: re.sub(r"durable_core: .*", 'durable_core: ""', t, count=1) if "tool_volatility: fast" in t else None),
    ("dead wikilink", "10 ", lambda t: t.replace("[[FDE-Programme-Blueprint-v1.0]]", "[[No-Such-Document]]", 1)),
    ("activity too small", "9  ", lambda t: t.replace("minutes: 60}", "minutes: 5}", 1)),
]


def self_test(sample: Path, inventory: dict[str, str], tracked: set[str]) -> int:
    print(f"self-test against {sample.name}\n")
    base = check(sample, inventory, tracked)
    if not base.ok:
        print("  CONTROL FAILED — the sample itself does not pass; fix it first")
        for f in base.failures:
            print(f"    {f}")
        return 2
    print("  [OK]   control: unmodified sample passes\n")

    # Filename gate needs a renamed copy.
    bad = 0
    with tempfile.TemporaryDirectory() as td:
        renamed = Path(td) / "Wrong-Filename.md"
        renamed.write_text(sample.read_text(encoding="utf-8"), encoding="utf-8")
        r = check(renamed, inventory, tracked)
        caught = any(f.startswith("5  ") for f in r.failures)
        print(f"  [{'CAUGHT' if caught else 'MISSED'}] wrong filename")
        bad += 0 if caught else 1

        for name, tag, fn in MUTATIONS:
            mutated = fn(sample.read_text(encoding="utf-8"))
            if mutated is None:
                print(f"  [SKIP  ] {name} (not applicable to this sample)")
                continue
            p = Path(td) / sample.name
            p.write_text(mutated, encoding="utf-8")
            r = check(p, inventory, tracked)
            caught = any(f.startswith(tag) for f in r.failures)
            print(f"  [{'CAUGHT' if caught else 'MISSED'}] {name}")
            bad += 0 if caught else 1

    print(f"\n{'self-test PASSED' if bad == 0 else f'self-test FAILED ({bad} missed)'}")
    return 0 if bad == 0 else 2


def main() -> int:
    ap = argparse.ArgumentParser(description="CAS Addendum §10 gate for FDE chapters")
    ap.add_argument("paths", nargs="*", type=Path)
    ap.add_argument("--dir", type=Path, default=None, help="validate every F*.md in a directory")
    ap.add_argument("--self-test", action="store_true", help="mutation-test the validator")
    args = ap.parse_args()

    inventory, tracked = load_blueprint()

    if args.self_test:
        targets = args.paths or sorted(DEFAULT_DIR.glob("F*.md"))
        if not targets:
            print("no chapters found to self-test against")
            return 2
        return self_test(targets[0], inventory, tracked)

    def expand(items):
        out = []
        for item in items:
            if item.is_dir():
                out.extend(sorted(item.glob("F*.md")))
            else:
                out.append(item)
        return sorted(set(out))

    if args.dir:
        targets = expand([args.dir])
    elif args.paths:
        targets = expand(args.paths)
    else:
        # every strand directory, so new strands are covered without edits
        targets = sorted(CANON_ROOT.glob("F*-*/*.md"))
    if not targets:
        print("no chapters matched")
        return 1

    total_fail = 0
    for path in targets:
        res = check(path, inventory, tracked)
        print(f"{'PASS' if res.ok else 'FAIL'}  {path.name}")
        for note in res.notes:
            print(f"        {note}")
        for f in res.failures:
            print(f"        {f}")
        total_fail += len(res.failures)

    print(f"\n{len(targets)} chapter(s), {total_fail} failure(s)")
    return 0 if total_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
