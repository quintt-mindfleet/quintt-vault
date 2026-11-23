#!/usr/bin/env python3
"""balance-mcq-key.py — rebalance and verify the answer key of an FDE mastery bank.

Why this exists
---------------
The answer-clustering defect has occurred three times in this programme:

  * F1 — 31 of 36 correct answers on option B.
  * F2 — 51 of 54 on option B, found only after the file was written.
  * F3 — 47 of 54 on option B, found only after the file was written.

None was visible by reading. Each was found by counting, and each cost a
manual repair pass that then broke something else: the F2 repair left one
rationale referring to option positions ("the first two ... the third"),
and the F3 repair silently dropped the blank lines between stems, options
and key lines.

That is three failures of the same authoring method, so the method is the
defect. This script replaces it: it captures each item's correct answer
text from its existing key, moves that text to a position dictated by a
balanced deterministic sequence, restores block spacing, and verifies the
result against the captured ground truth.

It never rewrites answer text. It never changes which option is correct.

Usage
-----
    balance-mcq-key.py <bank.md> [--dry-run] [--seed N]
    balance-mcq-key.py --self-test

Exit codes: 0 success, 1 any verification failure, 2 usage or parse error.

Author: masterpod (Strategy & Capital), FDE Programme. Agent tooling, not
canon and not learner-facing.
"""

from __future__ import annotations

import argparse
import collections
import random
import re
import sys
import tempfile
from pathlib import Path

LETTERS = "ABCD"

ITEM_RE = re.compile(r"^\*\*([A-Z0-9]+-U\d+-MCQ-(\d\d))\*\*")
UNIT_RE = re.compile(r"-U(\d+)-MCQ-")
OPT_RE = re.compile(r"^- ([A-D])\. (.*)$")
KEY_RE = re.compile(r"`correct_option: ([A-D])`")

# Phrases that would become false if an option moved. The F2 repair found
# exactly one of these after a permutation had already falsified it.
POSITIONAL_PATTERNS = [
    r"\bthe (first|second|third|fourth) (option|answer|choice)\b",
    r"\bfirst (two|three) options?\b",
    r"\boption [A-D]\b",
    r"\b(the )?(above|below) option\b",
]


class ParseError(Exception):
    pass


def parse_blocks(lines: list[str]) -> list[dict]:
    """Locate every MCQ block and its components."""
    blocks: list[dict] = []
    i = 0
    while i < len(lines):
        m = ITEM_RE.match(lines[i])
        if not m:
            i += 1
            continue
        item_id = m.group(1)
        j = i + 1
        while j < len(lines) and not OPT_RE.match(lines[j]):
            j += 1
        opt_start = j
        opts: list[str] = []
        while j < len(lines) and OPT_RE.match(lines[j]):
            opts.append(OPT_RE.match(lines[j]).group(2))
            j += 1
        k = j
        while k < len(lines) and "correct_option:" not in lines[k]:
            k += 1
        if k >= len(lines):
            raise ParseError(f"{item_id}: no correct_option line")
        if len(opts) != 4:
            raise ParseError(f"{item_id}: {len(opts)} options, expected 4")
        if len(set(opts)) != 4:
            raise ParseError(f"{item_id}: duplicate option text")
        km = KEY_RE.search(lines[k])
        if not km:
            raise ParseError(f"{item_id}: correct_option not A-D")
        blocks.append({
            "item_id": item_id,
            "start": i,
            "opt_start": opt_start,
            "key_line": k,
            "opts": opts,
            "old_key": km.group(1),
            "text_before_opts": lines[i + 1:opt_start],
            "text_between": lines[j:k],
        })
        i = k + 1
    return blocks


def balanced_sequence(n: int, seed: int) -> list[str]:
    """A balanced letter sequence, deterministic for a given n and seed.

    Counts differ by at most one across letters. Shuffled rather than
    cycled, so repeated blocks do not produce a guessable pattern.
    """
    base, extra = divmod(n, 4)
    seq = []
    for idx, letter in enumerate(LETTERS):
        seq.extend([letter] * (base + (1 if idx < extra else 0)))
    random.Random(seed).shuffle(seq)
    return seq


def permute(lines: list[str], blocks: list[dict], seq: list[str]) -> list[str]:
    """Return new lines with each item's correct answer moved to seq[i]."""
    if len(seq) != len(blocks):
        raise ParseError(f"sequence length {len(seq)} != {len(blocks)} items")

    truth = {
        b["item_id"]: b["opts"][LETTERS.index(b["old_key"])]
        for b in blocks
    }

    out: list[str] = []
    cursor = 0
    for b, target in zip(blocks, seq):
        out.extend(lines[cursor:b["start"]])
        out.append(lines[b["start"]])

        correct = truth[b["item_id"]]
        distractors = [o for o in b["opts"] if o != correct]
        if len(distractors) != 3:
            raise ParseError(f"{b['item_id']}: could not isolate correct option")

        arrangement: list[str | None] = [None] * 4
        arrangement[LETTERS.index(target)] = correct
        d = iter(distractors)
        for s in range(4):
            if arrangement[s] is None:
                arrangement[s] = next(d)

        # Preserve the original spacing between the stem and the options,
        # which the F3 repair destroyed.
        if b["text_before_opts"]:
            out.extend(b["text_before_opts"])
        else:
            out.append("")
        for s in range(4):
            out.append(f"- {LETTERS[s]}. {arrangement[s]}")
        for line in b["text_between"]:
            out.append(line)
        out.append(KEY_RE.sub(f"`correct_option: {target}`", lines[b["key_line"]], count=1))
        cursor = b["key_line"] + 1

    out.extend(lines[cursor:])
    return out


def verify(text: str, truth: dict[str, str]) -> tuple[list[str], dict]:
    """Independent re-parse of the written text. Returns (problems, stats)."""
    problems: list[str] = []
    lines = text.split("\n")
    try:
        blocks = parse_blocks(lines)
    except ParseError as exc:
        return [f"re-parse failed: {exc}"], {}

    if len(blocks) != len(truth):
        problems.append(f"block count {len(blocks)} != {len(truth)}")

    per_unit: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for b in blocks:
        iid = b["item_id"]
        key = b["old_key"]
        if iid not in truth:
            problems.append(f"{iid}: unexpected item")
            continue
        if b["opts"][LETTERS.index(key)] != truth[iid]:
            problems.append(f"{iid}: keyed option is not the captured correct answer")
        unit = UNIT_RE.search(iid)
        per_unit["U" + unit.group(1) if unit else "?"][key] += 1
        # spacing
        if b["text_before_opts"] and b["text_before_opts"][0].strip() != "":
            problems.append(f"{iid}: no blank line after stem")
        if not b["text_between"] or b["text_between"][-1].strip() != "":
            problems.append(f"{iid}: no blank line before key line")
        after = lines[b["key_line"] + 1] if b["key_line"] + 1 < len(lines) else ""
        if after.strip() != "":
            problems.append(f"{iid}: no blank line after key line")
        rationale = lines[b["key_line"]].split("`", 2)[-1]
        for pat in POSITIONAL_PATTERNS:
            if re.search(pat, rationale, re.I):
                problems.append(f"{iid}: positional language in rationale ({pat})")

    total = collections.Counter()
    for c in per_unit.values():
        total.update(c)
    stats = {
        "items": len(blocks),
        "per_unit": {u: dict(sorted(c.items())) for u, c in sorted(per_unit.items())},
        "total": dict(sorted(total.items())),
    }
    return problems, stats


def run(path: Path, seed: int, dry_run: bool) -> int:
    lines = path.read_text(encoding="utf-8").split("\n")
    try:
        blocks = parse_blocks(lines)
    except ParseError as exc:
        print(f"PARSE ERROR: {exc}", file=sys.stderr)
        return 2
    if not blocks:
        print("no MCQ items found", file=sys.stderr)
        return 2

    truth = {b["item_id"]: b["opts"][LETTERS.index(b["old_key"])] for b in blocks}
    before = collections.Counter(b["old_key"] for b in blocks)
    print(f"items: {len(blocks)}")
    print(f"before: {dict(sorted(before.items()))}")

    seq = balanced_sequence(len(blocks), seed)
    new_lines = permute(lines, blocks, seq)
    new_text = "\n".join(new_lines)

    problems, stats = verify(new_text, truth)
    if stats:
        print(f"after:  {stats['total']} (per unit: {stats['per_unit']})")

    if problems:
        print(f"VERIFICATION FAILED ({len(problems)} problems):", file=sys.stderr)
        for p in problems[:20]:
            print(f"  - {p}", file=sys.stderr)
        return 1

    if dry_run:
        print("dry run: file not written; verification passed")
        return 0

    path.write_text(new_text, encoding="utf-8")
    print(f"written: {path} — verification passed")
    return 0


def self_test() -> int:
    """Prove the tool balances, preserves truth, keeps spacing, catches positions."""
    failures: list[str] = []

    def item(n: int, correct: str, extra_note: str = "") -> str:
        return (
            f"**F4-U8-MCQ-{n:02d}** — stem {n}\n\n"
            f"- A. {correct}\n"
            f"- B. wrong-b-{n}\n"
            f"- C. wrong-c-{n}\n"
            f"- D. wrong-d-{n}\n\n"
            f"`correct_option: A` — rationale {n}.{extra_note}\n"
        )

    # Case 1: eight items, all correctly keyed A (the defect condition).
    body = "\n".join(item(i, f"correct-{i}") for i in range(1, 9))
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "bank.md"
        p.write_text(body, encoding="utf-8")
        rc = run(p, seed=7, dry_run=False)
        if rc != 0:
            failures.append(f"case1: run returned {rc}")
        text = p.read_text(encoding="utf-8")
        problems, stats = verify(
            text,
            {f"F4-U8-MCQ-{i:02d}": f"correct-{i}" for i in range(1, 9)},
        )
        if problems:
            failures.append(f"case1 verify: {problems[:3]}")
        counts = collections.Counter(stats["total"].values())
        if set(counts) != {2}:
            failures.append(f"case1: distribution not balanced: {stats['total']}")
        if text.count("- A. correct-") + text.count("- B. correct-") + \
           text.count("- C. correct-") + text.count("- D. correct-") != 8:
            failures.append("case1: correct answers not preserved")

        # Case 2: idempotence — re-running yields the same file.
        before = p.read_text(encoding="utf-8")
        run(p, seed=7, dry_run=False)
        if p.read_text(encoding="utf-8") != before:
            failures.append("case2: not idempotent for the same seed")

        # Case 3: positional language is caught by verify.
        bad = item(1, "correct-1", extra_note=" The first option is best.")
        p2 = Path(td) / "bad.md"
        p2.write_text(bad, encoding="utf-8")
        problems, _ = verify(bad, {"F4-U8-MCQ-01": "correct-1"})
        if not any("positional" in x for x in problems):
            failures.append("case3: positional language not detected")

        # Case 4: duplicate options are a parse error.
        dup = "**F4-U8-MCQ-01** — s\n\n- A. x\n- B. x\n- C. y\n- D. z\n\n`correct_option: A` — r\n"
        try:
            parse_blocks(dup.split("\n"))
            failures.append("case4: duplicate option text not rejected")
        except ParseError:
            pass

        # Case 5: a missing key line is a parse error.
        nokey = "**F4-U8-MCQ-01** — s\n\n- A. x\n- B. y\n- C. z\n- D. w\n"
        try:
            parse_blocks(nokey.split("\n"))
            failures.append("case5: missing key line not rejected")
        except ParseError:
            pass

    if failures:
        print("SELF-TEST FAILED")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("SELF-TEST PASSED (5 cases: balance, idempotence, positional detection, duplicate rejection, missing-key rejection)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("bank", nargs="?", type=Path)
    ap.add_argument("--seed", type=int, default=20261030)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.bank:
        ap.print_help()
        return 2
    if not args.bank.exists():
        print(f"not found: {args.bank}", file=sys.stderr)
        return 2
    return run(args.bank, args.seed, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
