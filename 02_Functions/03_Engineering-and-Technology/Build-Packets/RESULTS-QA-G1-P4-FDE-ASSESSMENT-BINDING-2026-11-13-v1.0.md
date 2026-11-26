---
title: "QA G1/P4 FDE Assessment Binding Result"
type: result
status: source-input-ready-platform-implementation-pending
version: v1.0
date: 2026-11-13
owner: Arena 1
implementation_owner: Arena 2 / Academy Platform
classification: internal
scope: deterministic Vault technical metadata derivation and source-isolated verification
related:
  - "[[BUILD-QA-G1-P4-P5-PLATFORM-IMPLEMENTATION-v1.0]]"
  - "[[RESULTS-QA-G1-P4-P5-FDE-APPARATUS-AUDIT-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P4-P5-FOUNDER-SME-APPROVAL-INTAKE-v1.0]]"
  - "[[PROPOSAL-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-v1.0]]"
  - "[[RESULTS-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-2026-11-13-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Programme-Blueprint-v1.0]]"
tags: [result, quintuple-academy, G1, P4, fde, assessment, binding, source-only]
---

# QA G1/P4 FDE Assessment Binding Result

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


## 1. Purpose and boundary

This result records the Founder-authorized technical derivation of item-to-chapter bindings and exact
chapter-contained source-quote metadata from the ratified FDE Vault package. It creates no assessment
questions, options, answer keys, rationales, marking notes, canonical answers, rubric criteria, scores,
capstone criteria, certificate eligibility, or learner claims. The separately approved bounded F1.1.1
learner-source amendment is recorded in
`[[RESULTS-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-2026-11-13-v1.0]]`.

The generated metadata is a Platform ingestion input, not Platform source, a migration, runtime
evidence, a delivery approval, a credential claim, or P4 `PASS`. Arena has not modified Academy
Platform source because that dedicated Founder-local worktree is not mounted in this Vault checkout.

## 2. Deterministic artefacts

| Artefact | Role |
|---|---|
| `03_Verticals/09_FDE-Programme/04_Learner-Pack/tools/build_fde_assessment_bindings.py` | Deterministically derives the binding manifest only when the five ratified assessment-bank byte hashes match. |
| `03_Verticals/09_FDE-Programme/04_Learner-Pack/05_Assessment-Pack/fde-assessment-binding-manifest-v1.0.json` | Technical metadata: stable item IDs, chapter/unit bindings, coverage provenance, exact learner-pack source quotes, and source hashes. It deliberately contains no assessment content or answer material. |
| `03_Verticals/09_FDE-Programme/04_Learner-Pack/tools/verify_fde_assessment_bindings.py` | Source-isolated verifier for regeneration, coverage, density, no-answer-material shape, and quote containment. |

```text
RATIFIED_FDE_APPARATUS_MANIFEST_SHA256=f0382bf10d6cb324a081b5e41b3e5243952e77f273e3ab7a49368a6401703d56
FDE_ASSESSMENT_BINDING_MANIFEST_SHA256=86621717af89fb3d09ed70d53decfe610a6d06766cd6e0a07407179a4aaa964f
```

## 3. Mechanical result

The source-isolated verifier passed with this bounded result:

```text
FDE_ASSESSMENT_BINDING_MANIFEST_CURRENT_PASS
FDE_ASSESSMENT_BINDING_COVERAGE_PASS chapters=36 units=12 items=336 mcq=252 sa=84
FDE_ASSESSMENT_BINDING_KEY_ISOLATION_PASS manifest_assessment_content_fields=0
FDE_ASSESSMENT_BINDING_QUOTE_INTEGRITY_PASS quote_complete=336 quote_gaps=0
FDE_ASSESSMENT_BINDING_HOLD_CLEAR_PASS items=none
FDE_ASSESSMENT_BINDING_STATIC_VALIDATION_PASS
```

Chapter density is retained exactly as ratified: F1, F2, and F5 use six MCQ plus two SA per chapter;
F3 and F4 use nine MCQ plus three SA per chapter. The generator preserves every source item identifier
without renumbering. In particular, F5 U11/U12 bank identifiers retain their strand-global suffixes,
while their existing coverage-map ranges remain unit-local; the mapping validates ordered unit-local
coverage without altering either form.

For every non-null quote, the verifier checks N-60 whitespace-normalised contiguous containment in the
named learner-pack chapter and verifies both source-document and source-quote SHA-256 values.
Exact-containment integrity is technical provenance only; it is not a new question/answer approval or
a pedagogical-content claim.

## 4. Approved F1.1.1 source anchors

The Founder/named SME approved and the Vault source-only implementation applied the two bounded
F1.1.1 source anchors documented in
`[[RESULTS-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-2026-11-13-v1.0]]`. The original assessment-bank
items `F1-U1-MCQ-02` and `F1-U1-MCQ-05` retain their exact IDs and F1.1.1 bindings, and now have exact
chapter-contained N-60 source quotes. Both are `eligible-for-platform-integrity-check`.

No item was omitted, renumbered, or changed as assessment content. The amendment affects neither the
existing 36-chapter/12-unit/336-item coverage contract nor answer-key isolation.

## 5. Direct Platform implementation input

When the dedicated Academy Platform implementation worktree is used, the smallest FDE-specific loader
and its isolated static proof must consume the manifest as a binding contract and:

1. preserve each manifest `item_id`, `chapter_id`, and `unit_id` exactly, with no inferred 15-MCQ
   per-lesson rule;
2. assert the declared 36-chapter/12-unit/336-item counts and each ratified chapter density before
   attempting item approval;
3. load learner-visible MCQ options only into `assessment_items.answer_schema`; keep correct options,
   rationales, SA canonical answers, and marking material solely in `assessment_item_keys` through the
   proven service-only path;
4. verify each binding's `source_quote` against the loaded chapter content and bind the same
   chapter-content MD5 used by the existing Platform integrity model; and
5. reject any future binding with a null/mismatched quote or a non-eligible loader disposition rather
   than silently dropping it, substituting a quote, or lowering density to make a unit pass.

The generic loaders that hard-code 15 MCQ/15 keys per lesson are therefore not FDE-safe and must not be
reused unmodified. All 336 current bindings are now eligible for the Platform's independent integrity
check, but this Vault proof remains distinct from Platform loader/delivery implementation proof.

## 6. Limits and current disposition

No migration, database/service/cloud/configuration access, deployment, broad test/build/CI rerun,
learner-data access, or production claim occurred. No Platform code changed in this Vault work.

```text
P4_FDE_BINDING_METADATA: SOURCE INPUT READY / 336 QUOTE-COMPLETE / 0 HOLDS
F1_1_1_SOURCE_ANCHOR_AMENDMENT: APPROVED / SOURCE-ONLY IMPLEMENTED
P4_PLATFORM_IMPLEMENTATION: SOURCE-ONLY IMPLEMENTATION PENDING / NOT PASS
P5_CAPSTONE_VIVA_IMPLEMENTATION: SOURCE-ONLY IMPLEMENTATION PENDING / CERTIFICATE UNAVAILABLE / NOT PASS
G1: BLOCKED — P3, P4, P5
```
