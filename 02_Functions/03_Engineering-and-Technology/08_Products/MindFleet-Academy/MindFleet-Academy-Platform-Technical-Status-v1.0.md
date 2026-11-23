---
title: MindFleet Academy Platform — Technical Status
type: vertical-kb
status: living
version: v1.1
canon_version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Academy-Platform-Master-KB-v1.0]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Production-Release-and-Observability-Baseline-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
vault_path: 02_Functions/03_Engineering-and-Technology/MindFleet-Academy-Platform-Technical-Status-v1.0.md
tags: [engineering, academy-platform, technical-status, function-summary]
---

# MindFleet Academy Platform — Technical Status

## Intent

This is Engineering's short technical-status and navigation summary for the live
Academy product. It is **not** the release authority: MVP-cutover and full
production-live decisions are governed by
[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]. The former Fly.io
summary below was a point-in-time record and must not be used to infer the current
runtime, launch status, or release authorization.

## Current delivery status — 2026-11-13

| Lens | Current status |
|---|---|
| Existing product baseline | The Academy remains a live product with paying/enrolled learners. The verified operational baseline is AWS EC2/Docker Compose with Aurora PostgreSQL/RDS; the tracker holds the governing runtime and release facts. |
| Identity and service replacement | Supabase Auth remains the live identity baseline pending a controlled AWS-only Cognito cutover. The target has no active Supabase/Resend runtime, configuration, CI, deploy, credential, endpoint, package or environment dependency; Razorpay is the sole intended external production exception. |
| Platform source foundation | Platform PR #33, including the stacked PR #34 safety amendment, merged to `academy-platform/main` at `d15dcba2ff3bd477d099fea540ca5d2566600245`. It establishes the canonical schema-1 execution/safety contract in source only. |
| MVP readiness | **Not ready.** The outstanding gates include a corrected schema-1-consuming Infra runner, estate-wide Supabase/Resend removal proof, AWS-path API/frontend integration, Cognito/SES/private-S3 acceptance, controlled FDE delivery, release provenance, observability/backups/restore/rollback and restricted QA evidence. |
| Full production-live readiness | **Not ready.** It additionally requires all G1–G7 acceptance boundaries: integrated runtime proof, Founder browser acceptance, named learner pilot, observation and rollback readiness, then a separate Founder broader-rollout decision. |

**Source-only boundary.** The Platform merge did **not** deploy anything, run a migration or
bootstrap, grant AWS/production/database/secrets access, mutate data, or authorize a cutover. Infra
PR #7 remains unmergeable until it is corrected from its incompatible schema-2/`entries[]` model to the
merged Platform schema-1 contract and independently reviewed.

**Operating constraints.** Cognito is invite/password-reset only; there is no dual-auth launch path.
Certificates regenerate on demand to private S3 rather than through a bulk Supabase Storage copy. FDE is
AWS-hosted browser-local Pyodide plus a separate TypeScript Worker, never server code execution or
grading; its QA write exception is dedicated-learner, QA-tenant and exact-activity only. Optional
frontend redesign and non-gate Analytics/Insights work remain frozen until the AWS MVP launch.

Release governance still requires exact source/image provenance, changed-flow tests, an explicitly
approved release target, health checks, a rollback target, and Founder approval. A source merge or
`git push` is never production deployment evidence.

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
separate from `03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/` (132 files), which is curriculum
canon — student-facing course content — not engineering scope.

Live-operation state is tracked separately from architecture in
`07_Operations/Vertical-Operations/MindFleet-Academy-Platform/` (Programme Charter,
RAID log, sprint packs) and in dated operational records
(`MindFleet-Academy-Session-AP-S12-2026-08-20`, and successive AP-S session records)
— the architecture folder is the design source of truth; these records are the
operating log and are updated far more frequently than this document.

## Cross-Reference Note

This document is a concise point-in-time summary, refreshed on 2026-11-13. For any
operational, external, investor-facing, release, MVP-cutover, or production-live
statement, consult the active Production-Live Delivery Tracker first rather than
extrapolating from this page or an older vertical document.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-13 | Replaced the obsolete Fly/Supabase current-state summary with the active AWS baseline and a bounded outcome record for the Platform source-contract merge. Clearly separates source-only completion, MVP-cutover readiness, and full production-live readiness; makes the Production-Live Delivery Tracker authoritative. | Arena |
| v1.0 | 2026-09-17 | Initial function-level technical status for Academy Platform. | ctopod (Engineering) |