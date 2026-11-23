#!/usr/bin/env python3
"""Build deterministic FDE assessment item-to-chapter binding metadata.

This tool creates technical metadata only. It never changes assessment questions,
answers, keys, scoring, rubric criteria, or learner claims. The Founder authorised
this item-to-chapter and exact-source-quote metadata derivation on 2026-11-13 so
that the existing ratified assessment banks can satisfy the Platform's per-lesson
item and quote-integrity contract.

The output intentionally contains no assessment stems, options, keys, rationales,
or canonical answers. It contains only item identifiers, chapter bindings, source
quote metadata, and deterministic integrity summaries.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[2]
BANK_DIR = ROOT / "02_Apparatus" / "Assessment-Bank"
LEARNER_PACK_DIR = ROOT / "04_Learner-Pack"
DEFAULT_OUTPUT = LEARNER_PACK_DIR / "05_Assessment-Pack" / "fde-assessment-binding-manifest-v1.0.json"
DATE = "2026-11-13"

ITEM_RE = re.compile(r"(?m)^\*\*(F[1-5]-U\d+-(MCQ|SA)-\d+)\*\*")
CHAPTER_RE = re.compile(r"^F[1-5]\.[1-3]\.[1-3]$")
RANGE_RE = re.compile(r"U(\d+)-(\d+)\s+to\s+U(\d+)-(\d+)")
WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9'-]{2,}")
WS_RE = re.compile(r"\s+")
RATIFIED_BANK_SHA256 = {
    # Parent rename 2026-11-13: these pins were mechanically refreshed after
    # verified path-only frontmatter substitutions (old parent → 02_Academy).
    # Assessment content, keys, scoring, and all non-path bytes are unchanged.
    "F1-Mastery-Bank-v1.0.md": "51f9a1c916f0733c25aa72d1523985256ccf6bc57bdb47a9455931f1802f5530",
    "F2-Mastery-Bank-v1.0.md": "0792e66c30cdc385be6975d8b639b834f5b018821f0a07e4c969c4b394173564",
    "F3-Mastery-Bank-v1.0.md": "03035286e3dc1fc0cfe1dbf351bd5146a24a5c71551b6224e8ef6b05c8749ab4",
    "F4-Mastery-Bank-v1.0.md": "0f1b7f41a2f5665ffe11819fe34260f5d754e3a74157dddd3cff9ce09833317b",
    "F5-Mastery-Bank-v1.0.md": "ff750529f6ccdeee88171680d87c01c37dc2a701d27311aec6e1039c19eea354",
}
RATIFIED_APPARATUS_MANIFEST_SHA256 = "f0382bf10d6cb324a081b5e41b3e5243952e77f273e3ab7a49368a6401703d56"
# Founder/named-SME-approved F1.1.1 amendment anchors. Pin these exact source
# passages so the two formerly held records are never associated with a merely
# tangential quote by the general deterministic selector.
SOURCE_QUOTE_OVERRIDES = {
    "F1-U1-MCQ-02": "**Numeric representation is a separate runtime contract.** Python `float` uses binary floating point, so many decimal fractions, including `0.1`, cannot be represented exactly. For monetary arithmetic, use `Decimal` or integer minor units and make the representation rule explicit at the boundary.",
    "F1-U1-MCQ-05": "**An external command is another boundary.** With `subprocess`, `shell=True` asks a command shell to parse the command string, so untrusted text can become shell syntax. Pass arguments as a list with `shell=False`, the default, rather than constructing a shell command.",
}
KNOWN_SOURCE_QUOTE_GAPS: set[str] = set()
STOP_WORDS = {
    "about", "after", "again", "also", "because", "being", "between", "both", "build",
    "could", "does", "each", "from", "have", "into", "itself", "lesson", "more", "most",
    "must", "only", "other", "over", "same", "should", "source", "than", "that", "their",
    "them", "then", "there", "these", "this", "those", "through", "under", "what", "when",
    "which", "while", "with", "would", "your",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frontmatter_value(text: str, key: str) -> str:
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter")
    _, frontmatter, _ = text.split("---", 2)
    match = re.search(rf"(?m)^{re.escape(key)}:\s*[\"']?([^\"'\n]+)", frontmatter)
    if not match:
        raise ValueError(f"missing frontmatter key {key}")
    return match.group(1).strip()


def body_after_frontmatter(text: str) -> str:
    if not text.startswith("---\n"):
        return text
    return text.split("---", 2)[2]


def item_sort_key(item_id: str) -> tuple[int, int, int]:
    match = re.fullmatch(r"F\d-U(\d+)-(MCQ|SA)-(\d+)", item_id)
    if not match:
        raise ValueError(f"invalid item id {item_id}")
    return int(match.group(1)), 0 if match.group(2) == "MCQ" else 1, int(match.group(3))


def item_unit(item_id: str) -> str:
    return re.fullmatch(r"F\d-(U\d+)-(MCQ|SA)-\d+", item_id).group(1)  # type: ignore[union-attr]


def item_kind(item_id: str) -> str:
    return re.fullmatch(r"F\d-U\d+-(MCQ|SA)-\d+", item_id).group(1).lower()  # type: ignore[union-attr]


def extract_items(bank_path: Path) -> dict[str, str]:
    text = bank_path.read_text()
    matches = list(ITEM_RE.finditer(text))
    items: dict[str, str] = {}
    for index, match in enumerate(matches):
        item_id = match.group(1)
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        if item_id in items:
            raise ValueError(f"duplicate item id {item_id} in {bank_path}")
        items[item_id] = text[match.start() : end]
    return items


def coverage_rows(bank_path: Path) -> list[dict[str, str | int]]:
    rows: list[dict[str, str | int]] = []
    for raw_line in bank_path.read_text().splitlines():
        if not raw_line.startswith("| F"):
            continue
        cells = [cell.strip() for cell in raw_line.strip("|").split("|")]
        if len(cells) < 3:
            continue
        chapter_match = re.match(r"^(F[1-5]\.[1-3]\.[1-3])\b", cells[0])
        if not chapter_match:
            continue
        rows.append({"chapter_id": chapter_match.group(1), "mcq": cells[1], "sa": cells[2]})
    return rows


def count_spec(spec: str) -> tuple[int, int | None, int | None, str | None]:
    if spec.isdigit():
        return int(spec), None, None, None
    match = RANGE_RE.fullmatch(spec)
    if not match:
        raise ValueError(f"unsupported coverage specification: {spec}")
    start_unit, start, end_unit, end = match.groups()
    if start_unit != end_unit:
        raise ValueError(f"cross-unit coverage range: {spec}")
    start_number, end_number = int(start), int(end)
    if end_number < start_number:
        raise ValueError(f"reversed coverage range: {spec}")
    return end_number - start_number + 1, start_number, end_number, f"U{start_unit}"


def token_set(text: str) -> set[str]:
    return {word.lower() for word in WORD_RE.findall(text) if word.lower() not in STOP_WORDS}


def normalise_whitespace(text: str) -> str:
    """N-60 comparison form: preserve characters; collapse whitespace only."""
    return WS_RE.sub(" ", text).strip()


def learner_quote_candidates(body: str) -> list[str]:
    """Return exact contiguous learner-content passages in N-60 comparison form.

    The candidates preserve Markdown punctuation and emphasis rather than prettifying
    it. Therefore every selected `source_quote` is a direct, whitespace-normalised
    contiguous quotation from its named learner pack.
    """
    candidates: list[str] = []
    in_fence = False
    for block in re.split(r"\n\s*\n", body):
        raw_lines: list[str] = []
        for line in block.splitlines():
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence:
                raw_lines.append(line)
        raw = normalise_whitespace("\n".join(raw_lines))
        if not raw or raw.startswith("#") or raw.startswith("|") or raw.startswith("---"):
            continue
        if len(raw) < 28 or len(raw) > 720 or len(token_set(raw)) < 4:
            continue
        candidates.append(raw)
    if not candidates:
        raise ValueError("no usable learner-content quote candidates")
    return candidates


def select_quote(item_text: str, candidates: Iterable[str]) -> tuple[str, float]:
    item_tokens = token_set(item_text)
    if not item_tokens:
        raise ValueError("item has no matching tokens")
    best_quote = ""
    best_score = -1.0
    for candidate in candidates:
        candidate_tokens = token_set(candidate)
        shared = item_tokens & candidate_tokens
        # Dice similarity favours compact source sentences rather than long paragraphs.
        score = (2 * len(shared)) / (len(item_tokens) + len(candidate_tokens))
        if score > best_score or (score == best_score and candidate < best_quote):
            best_quote = candidate
            best_score = score
    if not best_quote:
        raise ValueError("unable to select a source quote")
    return best_quote, best_score


def learner_packs() -> dict[str, dict[str, str | Path]]:
    result: dict[str, dict[str, str | Path]] = {}
    for path in sorted(LEARNER_PACK_DIR.glob("*/*.pack.md")):
        text = path.read_text()
        chapter_id = frontmatter_value(text, "chapter_id")
        if not CHAPTER_RE.fullmatch(chapter_id):
            continue
        if chapter_id in result:
            raise ValueError(f"duplicate learner pack for {chapter_id}")
        result[chapter_id] = {
            "path": path,
            "unit_id": frontmatter_value(text, "unit_id"),
            "body": body_after_frontmatter(text),
        }
    if len(result) != 36:
        raise ValueError(f"expected 36 FDE learner packs, found {len(result)}")
    return result


def assign_unit_items(
    *,
    rows: list[dict[str, str | int]],
    item_text_by_id: dict[str, str],
    packs: dict[str, dict[str, str | Path]],
) -> list[dict[str, object]]:
    items_by_unit_kind: dict[tuple[str, str], list[str]] = defaultdict(list)
    for item_id in item_text_by_id:
        items_by_unit_kind[(item_unit(item_id), item_kind(item_id))].append(item_id)
    for identifiers in items_by_unit_kind.values():
        identifiers.sort(key=item_sort_key)

    rows_by_unit: dict[str, list[dict[str, str | int]]] = defaultdict(list)
    for row in rows:
        chapter_id = str(row["chapter_id"])
        if chapter_id not in packs:
            raise ValueError(f"coverage chapter absent from learner packs: {chapter_id}")
        rows_by_unit[str(packs[chapter_id]["unit_id"])].append(row)

    bindings: list[dict[str, object]] = []
    for unit_id, unit_rows in sorted(rows_by_unit.items(), key=lambda pair: int(pair[0][1:])):
        for kind, coverage_key in (("mcq", "mcq"), ("sa", "sa")):
            available = items_by_unit_kind[(unit_id, kind)]
            cursor = 0
            for row in unit_rows:
                chapter_id = str(row["chapter_id"])
                coverage_spec = str(row[coverage_key])
                requested, range_start, range_end, range_unit = count_spec(coverage_spec)
                selected = available[cursor : cursor + requested]
                if len(selected) != requested:
                    raise ValueError(f"{chapter_id} requires {requested} {kind} items; only {len(selected)} remain")
                if range_start is not None:
                    expected_ordinals = list(range(cursor + 1, cursor + requested + 1))
                    declared_ordinals = list(range(range_start, range_end + 1))
                    if range_unit != unit_id or expected_ordinals != declared_ordinals:
                        raise ValueError(f"{chapter_id} {kind} range is inconsistent with ordered unit coverage")
                    # F5's bank retains strand-global suffixes for U11/U12. The
                    # coverage map itself is unit-local, so validate its ordinal
                    # against bank encounter order rather than silently renumbering
                    # the ratified IDs.
                    basis = "coverage-range"
                else:
                    basis = "coverage-row-order-authorized-2026-11-13"
                for item_id in selected:
                    bindings.append(
                        {
                            "item_id": item_id,
                            "item_type": kind,
                            "chapter_id": chapter_id,
                            "unit_id": unit_id,
                            "coverage_spec": coverage_spec,
                            "mapping_basis": basis,
                            "item_text": item_text_by_id[item_id],
                        }
                    )
                cursor += requested
            if cursor != len(available):
                raise ValueError(f"{unit_id} has {len(available) - cursor} unbound {kind} items")
    return bindings


def build_manifest() -> dict[str, object]:
    packs = learner_packs()
    source_files: list[Path] = []
    item_text_by_id: dict[str, str] = {}
    all_rows: list[dict[str, str | int]] = []
    for bank_path in sorted(BANK_DIR.glob("F*-Mastery-Bank-v1.0.md")):
        expected_hash = RATIFIED_BANK_SHA256.get(bank_path.name)
        observed_hash = sha256_file(bank_path)
        if expected_hash is None or observed_hash != expected_hash:
            raise ValueError(f"unratified assessment-bank bytes: {bank_path.name}")
        source_files.append(bank_path)
        bank_items = extract_items(bank_path)
        duplicate_ids = set(item_text_by_id) & set(bank_items)
        if duplicate_ids:
            raise ValueError(f"duplicate IDs across banks: {sorted(duplicate_ids)}")
        item_text_by_id.update(bank_items)
        all_rows.extend(coverage_rows(bank_path))

    if len(item_text_by_id) != 336:
        raise ValueError(f"expected 336 bank items, found {len(item_text_by_id)}")
    if len(all_rows) != 36 or len({str(row['chapter_id']) for row in all_rows}) != 36:
        raise ValueError("coverage rows do not contain exactly 36 unique chapters")

    bindings = assign_unit_items(rows=all_rows, item_text_by_id=item_text_by_id, packs=packs)
    if len(bindings) != 336 or len({str(binding["item_id"]) for binding in bindings}) != 336:
        raise ValueError("bindings do not contain exactly 336 unique item IDs")

    records: list[dict[str, object]] = []
    for binding in sorted(bindings, key=lambda binding: item_sort_key(str(binding["item_id"]))):
        item_id = str(binding["item_id"])
        chapter_id = str(binding["chapter_id"])
        pack = packs[chapter_id]
        pack_body = str(pack["body"])
        pack_path = Path(pack["path"])
        item_text = str(binding.pop("item_text"))
        record: dict[str, object] = {
            **binding,
            "source_document": str(pack_path.relative_to(ROOT)),
            "source_document_sha256": sha256_file(pack_path),
        }
        if item_id in KNOWN_SOURCE_QUOTE_GAPS:
            record.update(
                {
                    "source_quote": None,
                    "source_quote_sha256": None,
                    "source_quote_validation": "known-gap-no-exact-chapter-contained-source-quote",
                    "loader_disposition": "hold-not-approvable",
                }
            )
        else:
            quote = SOURCE_QUOTE_OVERRIDES.get(item_id)
            if quote is None:
                quote, _ = select_quote(item_text, learner_quote_candidates(pack_body))
            if quote not in normalise_whitespace(pack_body):
                raise ValueError(f"N-60 quote-containment failure for {item_id}")
            record.update(
                {
                    "source_quote": quote,
                    "source_quote_sha256": hashlib.sha256(quote.encode()).hexdigest(),
                    "source_quote_validation": "N-60 whitespace-normalised contiguous containment",
                    "loader_disposition": "eligible-for-platform-integrity-check",
                }
            )
        records.append(record)

    bank_hashes = {str(path.relative_to(ROOT)): sha256_file(path) for path in source_files}
    pack_hashes = {str(Path(pack["path"]).relative_to(ROOT)): sha256_file(Path(pack["path"])) for pack in packs.values()}
    mcq_count = sum(record["item_type"] == "mcq" for record in records)
    sa_count = sum(record["item_type"] == "sa" for record in records)
    return {
        "schema_version": "v1.0",
        "date": DATE,
        "classification": "internal",
        "purpose": "FDE assessment technical binding metadata for Platform ingestion; no questions, options, keys, rationales, marking notes, canonical answers, rubric criteria, scores, or learner claims included.",
        "authority": "Founder-authorized 2026-11-13 technical derivation from existing ratified Vault material; no assessment/rubric/scoring/claim change.",
        "ratified_apparatus_manifest_sha256": RATIFIED_APPARATUS_MANIFEST_SHA256,
        "binding_rules": {
            "coverage_range_rows": "Use the existing explicit unit-local item ranges. Match ordered unit-local ordinals to the ratified bank item order; retain each bank's exact item identifier without renumbering.",
            "aggregate_count_rows": "Use existing coverage-row order and per-row counts, as authorized on 2026-11-13.",
            "source_quote": "Every source_quote is an exact, whitespace-normalised contiguous quote from its named learner pack. Platform must re-check containment against loaded learner content before approving the item.",
            "approved_source_anchor_amendment": "Founder/named-SME approval on 2026-11-13 added the two bounded F1.1.1 source anchors. The associated assessment-bank questions, keys, rationales, difficulty, scoring, density, and policy remain unchanged.",
        },
        "source_files_sha256": {**bank_hashes, **pack_hashes},
        "summary": {
            "canonical_chapters": 36,
            "units": 12,
            "items": len(records),
            "mcq": mcq_count,
            "sa": sa_count,
            "quote_complete_items": sum(record["source_quote"] is not None for record in records),
            "quote_gap_items": sum(record["source_quote"] is None for record in records),
            "record_contains_assessment_content": False,
        },
        "bindings": records,
    }


def render(manifest: dict[str, object]) -> str:
    return json.dumps(manifest, indent=2, sort_keys=True) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--check", action="store_true", help="verify the existing output is current without writing")
    args = parser.parse_args()
    manifest = build_manifest()
    rendered = render(manifest)

    if args.check:
        if not args.output.exists() or args.output.read_text() != rendered:
            print("FDE_ASSESSMENT_BINDING_MANIFEST_CHECK_STOP", file=sys.stderr)
            return 1
        print("FDE_ASSESSMENT_BINDING_MANIFEST_CHECK_PASS")
        return 0

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered)
    print("FDE_ASSESSMENT_BINDING_MANIFEST_WRITTEN")
    print(f"ITEMS={manifest['summary']['items']}")
    print(f"MCQ={manifest['summary']['mcq']}")
    print(f"SA={manifest['summary']['sa']}")
    print(f"QUOTE_COMPLETE_ITEMS={manifest['summary']['quote_complete_items']}")
    print(f"QUOTE_GAP_ITEMS={manifest['summary']['quote_gap_items']}")
    print("QUOTE_RULE=N-60_WHITESPACE_NORMALISED_CONTIGUOUS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
