---
title: "RESULTS-QA-G1-P1 — FDE runtime-metadata contract reconciliation"
type: result-record
status: pass
version: v1.0
date: 2026-11-13
gate: G1
work_item: P1
owner: Arena 1 evidence review
classification: internal
source_baseline:
  repository: academy-platform
  github_main: d2dec2a
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[BUILD-B1-fde-learner-content-pack-v1.0]]"
  - "[[BUILD-B1-Results-20261113-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|_Learner-Pack-Manifest-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Programme-Blueprint-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-CAS-Addendum-v1.0]]"
tags: [results, quintuple-academy, G1, P1, fde, runtime-metadata, evidence]
---

# RESULTS-QA-G1-P1 — FDE runtime-metadata contract reconciliation

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


## Verdict

```text
G1/P1 = PASS
NO NEW PLATFORM CODE, MIGRATION, RDS ACTION, OR DEPLOYMENT REQUIRED
```

P1 in the Quintuple Academy Completion and Production-Live Plan requires FDE lesson
source/runtime metadata to preserve only the canonical `sandbox_required` vocabulary:
`pyodide`, `browser-ts`, `false`, and `none-role-play`; it also prohibits any server-runner
contract.

The sealed FDE learner-content migration already establishes this contract in the Platform
migration chain and the live FDE content surface. This record reconciles that completed
work into the new G1 gate; it does not replay it.

## Governing contract

| Authority | Binding requirement |
|---|---|
| FDE Blueprint §8.1–§8.3 | Launch runtime is client-side: Pyodide/browser TypeScript/local Git/fixtures and explicit artefacts. Judge0/equivalent server-side code execution is deliberately out of scope. |
| FDE Blueprint §9.2 | `sandbox_required` is one of `false`, `pyodide`, `browser-ts`, or `none-role-play`. |
| FDE CAS Addendum §3 | Every FDE lesson requires `sandbox_required` using exactly that vocabulary. |
| Completion Plan G1/P1 | FDE lesson API/source records preserve the canonical vocabulary and expose no server-runner field. |

## Evidence reconciled

| Evidence artefact | Measured fact used here |
|---|---|
| `BUILD-B1-fde-learner-content-pack-v1.0.md` v1.15 | FDE pack work was closed with 12 modules, 36 lessons, 7,200 minutes; the Platform migration was committed as `9312658`; no schema/auth/Tutor scope was added. |
| `BUILD-B1-Results-20261113-v1.0.md` v1.1 | Aurora apply committed as one transaction. D4 reported 12 FDE modules, 36 FDE lessons, 7 segments and one activity for each lesson, and 36/36 `learner_content` hash matches. |
| `_Learner-Pack-Manifest-v1.0.md` v1.3 | The sealed source manifest records 36 FDE learner records and their declared sandbox values. |
| Completion Plan §3 | The later all-repository consolidation established the Platform GitHub `main` baseline as `d2dec2a`. |

The prior apply is historical evidence. It was not run again for this reconciliation.

## Reproducible read-only source check

**Measured input:**

```text
03_Verticals/09_FDE-Programme/04_Learner-Pack/migration/
20261113160000_fde_learner_content_pack.sql
SHA-256: 8ad5a3af3d81f77755352b0839b103fa2efb08e8319c6e7a17223e68a3d28360
```

The local read-only verifier parsed every `sandbox_required` occurrence in the deterministic
migration and checked the migration text for prohibited server-runner terms.

| Check | Expected | Measured result |
|---|---|---|
| Lesson insert statements | 36 | 36 |
| Runtime-metadata occurrences | 72: 36 inserts plus 36 in-transaction JSONB-equality assertions | 72 |
| Canonical values present | Values must be a subset of the four governing values | `pyodide`: 68 occurrences; `browser-ts`: 2; `false`: 2; `none-role-play`: 0 |
| Unsupported value | None | None |
| Runner/compiler markers | No `Judge0`, `server-runner`, `container runner`, or `code-runner` contract term | None found |

The occurrence count intentionally includes both the inserted JSONB payload and the matching
post-insert assertion for every lesson. Therefore the 72 occurrences correspond to 36 sealed
lesson records, not 72 lessons. `none-role-play` is a permitted vocabulary value but is not used
by the current 36-record pack; its absence is not a defect.

## Source and environment disposition

| Item | Disposition |
|---|---|
| Source repository baseline | `academy-platform` GitHub `main` is the locked `d2dec2a` baseline established by the completed mainline-consolidation gate. |
| Migration provenance | The B1 result record identifies the Platform commit carrying the pack as `9312658`; the later baseline is used as the approved successor. |
| Production state | Existing Aurora apply evidence is retained. No RDS connection, query, write, migration, or deployment was made for this result record. |
| API/frontend behaviour | Not claimed by P1. API activity/submission contracts are G2/A2; client execution is G6/F2. |
| Tutor behaviour | Not claimed by P1. Tutor code-input safety is G3/T5. |

## Decision and next safe action

P1 is marked `PASS` as a completed, evidence-backed foundation. It must not be reimplemented,
reapplied, or widened into a server execution lane.

G1 remains incomplete: P2–P5 have not passed. The next bounded Platform activity is a **read-only
P2 source-contract reconciliation** of the existing activity/evidence persistence surface. Arena 1
must issue an approved P2 packet before Arena 2 changes `academy-platform`; no source change is
authorized by this P1 result.

## Controls retained

- Academy API and Tutor never execute learner code.
- Any learner code/artefact is explicit bounded submission evidence, not server-run input.
- No server compiler, Judge0, container runner, or generic code runner may be introduced.
- No RDS rebuild, FDE pack replay, destructive local reset, Cognito action, or bulk learner
  communication is authorized.
- Any future exception requires the Founder-approved formal curriculum-and-plan amendment required
  by the Completion Plan.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Reconciles the sealed B1 FDE pack and its existing Aurora evidence into Completion Plan G1/P1. Records the source-level 36-record canonical-vocabulary validation; declares P1 pass without a new source, database, or deployment action. |

| v1.0 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
