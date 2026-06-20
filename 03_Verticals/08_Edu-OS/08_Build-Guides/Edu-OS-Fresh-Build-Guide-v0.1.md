---
title: "Edu OS — Fresh-Build Guide"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-06-20
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-Refactor-Plan-v0.1]]"
  - "[[Edu-OS-Migration-and-Drift-Reconciliation-Plan-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-Consent-and-Guardian-Authorization-v0.1]]"
  - "[[Edu-OS-Audit-Observability-and-Risk-Governance-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Fresh-Build-Guide-v0.1.md
tags: [edu-os, build-guide, fresh-build, ddl, coverage-check, schema]
---

# Edu OS — Fresh-Build Guide

> The physical DDL for all net-new (FRESH) tables. BUILT-code disposition is R28; the migration
> sequence is R23; logical entity models are R21 (foundational) and R16–R19 (persona-domain). R29
> physicalises the FRESH entities and cross-references R23 for the M-step that builds each.
> Executable migrations are generated from R23+R28+R29 into the code repo, not duplicated here.
> **Built across three packets: (1) coverage check + conventions [this], (2) core FRESH DDL,
> (3) persona-domain FRESH DDL.**

## §1 — Scope & Placement
R29 owns the physical schema of FRESH tables only. It depends on R21 (logical model + FRESH
additions §4–§7), R16–R19 (persona-domain entities), R22 (RLS shapes), R26 (consent), R27 (audit/
governance), and R23 (migration ordering). It does not own BUILT-code disposition (R28), the
migration sequence (R23), model infra (R30), or deployment (R31).

## §2 — KEEP / FRESH Coverage Check (joint R28/R29 completeness gate)
Every target table is classified to exactly one owner; the union equals the full R21 + R16–R19
target with no gap and no overlap.

**R28-owned (existing deployed code — KEEP/WIRE/EXTEND/REBUILD):**
| Table | Disposition | Step |
|---|---|---|
| tenants, enrollments, assessor_certifications | KEEP | — |
| users (`.role` removed) | REBUILD/EXTEND | M2 |
| modules, lessons, assessment_items, rubrics | KEEP | — |
| progress (regrain) | REBUILD | M5 |
| certificates | KEEP | — |
| sessions, escalation_queue, system_errors | KEEP | — |
| audit_log (hash-chain extension) | EXTEND | M6 |
| chunks | KEEP | — |
| gamification_events | KEEP | — |
| capstone_submissions, viva_records, assessor_assignments | KEEP | — |
| placement_outcomes (assessor post-enrollment placement, C7) | KEEP | — |
| profiles (`dob` added) | EXTEND | M7 |
| payments | KEEP | — |
| command_read_log (command-plane read log, C6; distinct from audit_log C4) | WIRE | M6 |
| signals (comprehension-signal store, C8; R11 remediation depends on it) | KEEP, access-restricted; WIRE to R26 consent + **write-time behavioural-exclusion gate** | M4/M6 |

**R29-owned (FRESH net-new tables):**
| Table | Source | Packet | Step |
|---|---|---|---|
| memberships, skill_grants, org_units, scope_bindings, guardianships, teaching_assignments | R21 §4 / ADR-P002 | 2 | M2 |
| reachable_scope_mv (MV) | R21 §4 / R22 | 2 | M2 |
| consent_purposes, consent_events, guardianship_verifications | R26 / R21 §5 | 2 | M4 |
| assessment_attempts, completions | R21 C3 | 2 | M5 |
| framework_crosswalk, ai_risk_register | R27 | 2 | M6 |
| govt_release_log, dp_budget, above-RLS aggregate views | R21 §6 | 2 | M8 |
| P2: curriculum_maps, content_authoring, assessment_authoring, faculty_workload, faculty_ops_analytics_mv | R16 | 3 | — |
| P3: compliance_obligations, compliance_assessments, compliance_exceptions, regulatory_reports | R17 | 3 | — |
| P4: kpi_aggregates, decision_criteria, decision_evaluations, management_views | R18 | 3 | — |
| P5: applications, applicant_profiles, lifecycle_states, admission_decisions, eligibility_checks | R19 | 3 | — |

**Coverage assertion:** every R21 class (C1–C8) table and every R16–R19 persona table is owned by
exactly one of R28 or R29 above — no gap, no overlap. (`command_read_log`/`placement_outcomes`/
`signals` resolved to R28; R28's §3 inventory to be amended to list them — §4.)

## §3 — Standard Column & RLS Convention (all FRESH tables unless noted)
- **PK:** `id uuid PRIMARY KEY DEFAULT gen_random_uuid()`.
- **Tenant isolation:** `tenant_id uuid NOT NULL REFERENCES tenants(id)` on every tenant-scoped
  table; indexed; the base RLS predicate.
- **Timestamps:** `created_at timestamptz NOT NULL DEFAULT now()`; `updated_at timestamptz` on
  mutable tables. **Append-only ledgers** (consent_events, assessment_attempts, compliance_assessments,
  decision_evaluations) omit `updated_at`, no UPDATE/DELETE grant.
- **RLS:** enabled on every table; the R22 shape (S1/S2/S3/S4) attached per table and named in
  packets 2–3.
- **Indexing:** every RLS-predicate column and every FK column indexed (R22).
- **Naming:** snake_case; FKs `<entity>_id`.

## §4 — Open Flags (resolve before/with packet 2)
- **R28 inventory completeness (follow-up packet):** `command_read_log` (WIRE), `placement_outcomes`
  (KEEP), `signals` (KEEP-restricted) are classified here but absent from R28 §3's delta-focused
  inventory — amend R28 to list them so the two docs agree.
- **`signals` write-time gate:** a Locked #2 enforcement control — write-time validation that no
  behavioural payload enters the comprehension-signal store (implemented in R28's `signals` WIRE,
  not by deprecation).
- MV refresh cadence (`reachable_scope_mv`, `faculty_ops_analytics_mv`, `kpi_aggregates`) → R23/R30.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial Fresh-Build Guide, packet 1 of 3: scope, joint R28/R29 KEEP/FRESH coverage check (full target classification, no gap/overlap), standard column/RLS convention. Three previously-flagged dispositions resolved to R28 (command_read_log WIRE, placement_outcomes KEEP, signals KEEP-restricted + write-time behavioural-exclusion gate). R28 inventory-completeness amendment flagged. Core + persona DDL in packets 2–3. | Founder (AG) — drafted with Chief Product Architect |
