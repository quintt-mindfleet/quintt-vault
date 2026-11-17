#!/usr/bin/env python3
"""Source-isolated verifier for the FDE assessment-binding manifest.

This verifier validates deterministic technical metadata only. It never emits or
loads assessment question text, options, answer keys, rationales, marking notes,
canonical answers, learner data, environment/configuration, or a service.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = Path(__file__).with_name("build_fde_assessment_bindings.py")
MANIFEST = ROOT / "04_Learner-Pack" / "05_Assessment-Pack" / "fde-assessment-binding-manifest-v1.0.json"
KNOWN_GAPS = {"F1-U1-MCQ-02", "F1-U1-MCQ-05"}
ITEM_FIELDS_FORBIDDEN = {"stem", "options", "key", "rationale", "canonical_answer", "marking_note"}


def stop(message: str) -> int:
    print(f"FDE_ASSESSMENT_BINDING_STATIC_VALIDATION_STOP: {message}", file=sys.stderr)
    return 1


def normalise_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def source_body(path: Path) -> str:
    text = path.read_text()
    if not text.startswith("---\n"):
        raise ValueError(f"source pack has no frontmatter: {path}")
    return text.split("---", 2)[2]


def expected_density(chapter_id: str) -> tuple[int, int]:
    return (9, 3) if chapter_id.startswith(("F3.", "F4.")) else (6, 2)


def load_builder():
    spec = importlib.util.spec_from_file_location("fde_assessment_bindings", TOOL)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load binding builder")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    if not MANIFEST.is_file():
        return stop("manifest missing")

    builder = load_builder()
    rendered = builder.render(builder.build_manifest())
    if MANIFEST.read_text() != rendered:
        return stop("manifest is not the current deterministic derivation")

    manifest = json.loads(rendered)
    bindings = manifest.get("bindings")
    if not isinstance(bindings, list) or len(bindings) != 336:
        return stop("expected exactly 336 bindings")
    if len({record.get("item_id") for record in bindings}) != 336:
        return stop("item identifiers are not unique")
    chapters = {record.get("chapter_id") for record in bindings}
    if len(chapters) != 36:
        return stop("expected exactly 36 bound chapters")

    item_types = Counter(record.get("item_type") for record in bindings)
    if item_types != Counter({"mcq": 252, "sa": 84}):
        return stop(f"unexpected item-type totals: {dict(item_types)}")

    by_chapter: dict[str, Counter[str]] = {}
    gap_ids: set[str] = set()
    for record in bindings:
        if set(record) & ITEM_FIELDS_FORBIDDEN:
            return stop(f"assessment content leaked into manifest: {record.get('item_id')}")
        item_id = record.get("item_id")
        chapter_id = record.get("chapter_id")
        item_type = record.get("item_type")
        if not isinstance(item_id, str) or not re.fullmatch(r"F[1-5]-U\d+-(MCQ|SA)-\d{2}", item_id):
            return stop(f"invalid item id: {item_id}")
        if not isinstance(chapter_id, str) or not re.fullmatch(r"F[1-5]\.[1-3]\.[1-3]", chapter_id):
            return stop(f"invalid chapter id for {item_id}: {chapter_id}")
        if item_type not in {"mcq", "sa"}:
            return stop(f"invalid item type: {item_id}")
        by_chapter.setdefault(chapter_id, Counter())[item_type] += 1

        source_document = record.get("source_document")
        if not isinstance(source_document, str) or not source_document.startswith("04_Learner-Pack/"):
            return stop(f"invalid source document for {item_id}")
        source_path = ROOT / source_document
        if not source_path.is_file():
            return stop(f"source document missing for {item_id}")
        if hashlib.sha256(source_path.read_bytes()).hexdigest() != record.get("source_document_sha256"):
            return stop(f"source document digest mismatch for {item_id}")

        quote = record.get("source_quote")
        if quote is None:
            gap_ids.add(item_id)
            if record.get("source_quote_validation") != "known-gap-no-exact-chapter-contained-source-quote":
                return stop(f"missing quote lacks explicit gap disposition: {item_id}")
            if record.get("loader_disposition") != "hold-not-approvable":
                return stop(f"missing quote is not held: {item_id}")
        else:
            if not isinstance(quote, str) or normalise_whitespace(quote) not in normalise_whitespace(source_body(source_path)):
                return stop(f"N-60 quote containment failed: {item_id}")
            if hashlib.sha256(quote.encode()).hexdigest() != record.get("source_quote_sha256"):
                return stop(f"source quote digest mismatch: {item_id}")
            if record.get("source_quote_validation") != "N-60 whitespace-normalised contiguous containment":
                return stop(f"unexpected quote-validation method: {item_id}")
            if record.get("loader_disposition") != "eligible-for-platform-integrity-check":
                return stop(f"unexpected eligible disposition: {item_id}")

    if gap_ids != KNOWN_GAPS:
        return stop(f"unexpected known quote gaps: {sorted(gap_ids)}")
    if manifest.get("summary", {}).get("quote_complete_items") != 334:
        return stop("quote-complete summary does not equal 334")
    if manifest.get("summary", {}).get("quote_gap_items") != 2:
        return stop("quote-gap summary does not equal 2")

    for chapter_id, density in by_chapter.items():
        expected_mcq, expected_sa = expected_density(chapter_id)
        if density != Counter({"mcq": expected_mcq, "sa": expected_sa}):
            return stop(f"unexpected density for {chapter_id}: {dict(density)}")

    print("FDE_ASSESSMENT_BINDING_MANIFEST_CURRENT_PASS")
    print("FDE_ASSESSMENT_BINDING_COVERAGE_PASS chapters=36 units=12 items=336 mcq=252 sa=84")
    print("FDE_ASSESSMENT_BINDING_KEY_ISOLATION_PASS manifest_assessment_content_fields=0")
    print("FDE_ASSESSMENT_BINDING_QUOTE_INTEGRITY_PASS quote_complete=334 quote_gaps=2")
    print("FDE_ASSESSMENT_BINDING_HOLD_PASS items=F1-U1-MCQ-02,F1-U1-MCQ-05")
    print("FDE_ASSESSMENT_BINDING_STATIC_VALIDATION_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
