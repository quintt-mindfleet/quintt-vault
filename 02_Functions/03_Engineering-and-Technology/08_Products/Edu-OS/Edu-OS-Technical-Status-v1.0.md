---
title: Edu OS — Technical Status
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-17
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-Positioning-and-Narrative-Spine-v0.1]]"
  - "[[Quintuple-Narrative-Hierarchy-v0.1]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
vault_path: 02_Functions/03_Engineering-and-Technology/Edu-OS-Technical-Status-v1.0.md
tags: [engineering, edu-os, technical-status, function-summary]
---

# Edu OS — Technical Status

## Intent

This is the Engineering function's own summary of Edu OS's technical state. Edu OS
sits in a third register, distinct from Distributor OS (production-ready, no active
tenant) and Academy Platform (live, paying students): it is built partly by
inheritance, partly fresh, and demonstrated to government stakeholders without a
signed institutional pilot. This document states that plainly rather than reaching
for either of the other two templates.

## Build Status

**Not greenfield — built by refactored inheritance, partly fresh.** Per Edu OS's own
scope-and-build-status map: **P1 (Student Learning) is BUILT** — it is the MindFleet
Academy Platform's Phase-1-complete substrate, absorbed into Edu OS and refactored,
not built from zero. **P2–P5 (faculty operations, institutional compliance,
management intelligence, admissions/student-lifecycle) and the Master Orchestrator
are FRESH** — specified, not yet built.

The governance spine is mixed: tenant isolation and the audit substrate exist in
built form (RLS, hash-chainable audit) and are being hardened/extended for Edu OS's
requirements; guardian consent, age-gating, the four-layer authorization model, and
the government aggregate-reporting channel are fresh, specified but not yet built.

**Commercial/demonstration status** is governed by
[[Quintuple-Narrative-Hierarchy-v0.1]] and [[Edu-OS-Positioning-and-Narrative-Spine-v0.1]],
cited here only for context: as of the most recent narrative doctrine, Edu OS has
been demonstrated to Ministers, the Chief Secretariat, DPI Directors, and StartupTN;
pilot discussion is in progress and not yet signed. This document does not restate
or update that status independently — see those documents for current commercial
state.

## Architecture

Full topology (the 8-Layer mapping), the AI/RAG tutor architecture, data
architecture, and governance architecture are documented in
`03_Verticals/08_Edu-OS/04_Architecture/` (5 documents). Six platform-wide ADRs
(`03_ADR/`) govern data governance and fiduciary duty, tenancy/role model,
coordination and the Master Orchestrator, B2C-surface excision (Edu OS is
institutional-only, not a consumer product), institution provisioning and student
identity, and deployment topologies/custody.

A hard architectural boundary, stated in Edu OS's own product definition, is worth
carrying into this summary verbatim: the system does not infer behaviour, motivation,
or psychological state about any minor; does not expose individual student records to
the government reporting channel (aggregate-only); does not score individual faculty
or surface individuals in management views (cohort/programme level only); and takes
no autonomous action on any recommendation (human-in-the-loop throughout). These are
design commitments, not aspirations — they are load-bearing for the DPDP (data
protection) posture the whole product depends on.

## Technical Documentation Corpus

This corpus was authored fresh in the vault (not migrated from an external export).
Counts below cover the technical tracks only — Edu OS's vertical folder also contains
substantial commercial/narrative material (`00_PMO`'s commercial register,
`01_Vision-and-Scope`, `09_Commercial`, `09_Website-Dev`, `10_Narrative-and-Proposal`)
which is out of scope for this Engineering summary; see
[[Edu-OS-Positioning-and-Narrative-Spine-v0.1]] for that material.

| Domain | Location | Count |
|---|---|---|
| Specifications | `02_Specs/` | 10 (SPEC-P001 through P010) |
| ADRs | `03_ADR/` | 6 (ADR-P001 through P006) |
| Architecture | `04_Architecture/` | 5 |
| Data model | `05_Data-Model/` | 4 |
| Contracts | `06_Contracts/` | 1 |
| Governance & compliance | `07_Governance-and-Compliance/` | 2 |
| Build guides | `08_Build-Guides/` | 11 |
| Programme index | `00_PMO/Edu-OS-PMO-and-Master-Index-v0.1.md` | 1 |

**Total: 40 documents** across the technical tracks. The programme index
([[Edu-OS-PMO-and-Master-Index-v0.1]]) is the authoritative register of every Edu OS
document (technical and commercial) with a `Stage`/status column per document — it is
the single source of truth for what's locked, living, or draft, and this summary
defers to it rather than duplicating its detail.

## Cross-Reference Note

This document is a point-in-time summary (2026-09-17). Edu OS's build-guides track
includes a 128KB Tech-PMO-and-Execution-Register and a 97KB Lessons-Learned-Register
— both far more detailed and far more frequently updated than this summary.
Engineering should treat those, not this document, as the operational source of
truth for day-to-day build status; this document exists to answer "what exists and
where" at the function level, not to replace the PMO register.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-17 | Initial function-level technical status for Edu OS. | ctopod (Engineering) |