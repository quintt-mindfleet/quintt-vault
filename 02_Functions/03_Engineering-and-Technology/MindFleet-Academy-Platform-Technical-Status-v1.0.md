---
title: MindFleet Academy Platform — Technical Status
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
  - "[[Academy-Platform-Master-KB-v1.0]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Production-Release-and-Observability-Baseline-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
vault_path: 02_Functions/03_Engineering-and-Technology/MindFleet-Academy-Platform-Technical-Status-v1.0.md
tags: [engineering, academy-platform, technical-status, function-summary]
---

# MindFleet Academy Platform — Technical Status

## Intent

This is the Engineering function's own summary of the Academy Platform's technical
state. Unlike Distributor OS and AgriFly, Academy Platform is a live commercial
product with real enrolled students — this document reflects that directly rather
than applying pre-launch framing.

## Build Status

**Live in production.** MindFleet Academy Platform serves paying, enrolled students
at `https://learn.quintt.co.in`. The learner path — Dashboard → Module → Lesson,
including full lesson-completion (S03) — has been validated in production.

Current deployment: frontend (`mindfleet-academy-frontend`) and API
(`mindfleet-academy-api`) run on Fly.io. Supabase is the application database and
migration authority. Auth includes Google OAuth, Forgot/Reset Password, and
transactional email via Supabase Custom SMTP through Zoho ZeptoMail. The lesson
player is metadata-driven, rendering curriculum-defined Hook/Block/Activity/Session-
Closer sequences rather than a fixed structure.

**Known open incident:** `GET /v1/admin/students` returns HTTP 500
([[INC-001-admin-students-500]]). This is isolated from the learner path — student
enrollment, dashboard, and lesson delivery are unaffected. Remediation is in progress
via controlled migration 0024 verification.

Release governance follows exact-commit-SHA verification, coordinated frontend/API
deploys where contracts change, canary smoke tests, and verified rollback targets
([[Production-Release-and-Observability-Baseline-v1.0]]) — a `git push` is never
treated as evidence of production deployment.

## Architecture

Full topology, the Tutor's RAG architecture, and the curriculum corpus boundary are
documented in [[Academy-Platform-System-Architecture-v1.0]],
[[Academy-Platform-Tutor-Architecture-v1.0]], and
[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]. The Tutor grounds only
on `agent_scope: tutor` curriculum documents — it does not ground on operational vault
content (HR, Finance, Legal, PMO, personas).

Platform-wide ADRs govern inference-model portability, vector store choice, RAG
pipeline design, repo topology, assessment integrity, and API-contract discipline
(`03_Verticals/03_MindFleet-Academy-Platform/03_ADR/`, 6 ADRs).

## Technical Documentation Corpus

This corpus was authored fresh in the vault (not migrated from an external export)
and requires no vertical-parity migration:

| Domain | Location | Count |
|---|---|---|
| Architecture | `01_Architecture/` | 4 |
| Specifications | `02_Specs/` | 8 specs + 1 registry = 9 |
| ADRs | `03_ADR/` | 6 |
| Build guides | `04_Build-Guides/` | 5 (per-repo: API, frontend, infra, platform, tutor) |
| Design | `05_Design/` | 5 docs (+ 10 HTML prototypes, counted separately below) |
| Release records | `05_Release-Records/` | 1 |
| Reconnaissance | `00_Recon/` | 1 |
| Root-level | (Master-KB, Blueprint, research report) | 3 |

**Total: 34 documents** (excluding the 10 HTML prototypes under
`05_Design/Prototypes/`, which are UI mockups, not documentation). Note this is
separate from `03_Verticals/02_MindFleet-Academy/` (132 files), which is curriculum
canon — student-facing course content — not engineering scope.

Live-operation state is tracked separately from architecture in
`07_Operations/Vertical-Operations/MindFleet-Academy-Platform/` (Programme Charter,
RAID log, sprint packs) and in dated operational records
(`MindFleet-Academy-Session-AP-S12-2026-08-20`, and successive AP-S session records)
— the architecture folder is the design source of truth; these records are the
operating log and are updated far more frequently than this document.

## Cross-Reference Note

This document is a point-in-time summary (2026-09-17). Given the pace of release
activity in this vertical (multiple dated feature releases per week, e.g. AP-S7
onboarding/support/entitlement work), Engineering should re-verify this document's
Build Status section against the live corpus before citing it in any external or
investor-facing context rather than assuming it stays current.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-17 | Initial function-level technical status for Academy Platform. | ctopod (Engineering) |