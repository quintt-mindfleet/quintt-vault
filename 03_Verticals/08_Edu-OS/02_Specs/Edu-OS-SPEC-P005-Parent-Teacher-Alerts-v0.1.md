---
title: "Edu OS — P1 Parent–Teacher Alerts (SPEC-P005)"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P005-Parent-Teacher-Alerts-v0.1.md
tags: [edu-os, spec, p1, parent, teacher, alerts, comprehension-only, guardian]
---

# Edu OS — P1 Parent–Teacher Alerts (SPEC-P005)

> The teacher and parent/guardian surfaces and the alert system for Persona 1. Almost entirely
> `FRESH` (B2C Academy had no parent surface and deferred admin), but the communication boundary
> it instantiates is already locked. Its defining rule: everything a parent or teacher sees about
> a minor is a comprehension/operational **fact**, never a behavioural or predictive judgment.

## §1 — Scope & Placement
R15 governs the teacher surface, the parent/guardian surface, and the alert system. It **inherits**
comprehension-only (ADR-P001 / Locked #2), teacher-in-the-loop (Locked #3), the guardian
comprehension-only read scope + `teaching_assignments` scope (ADR-P002 §8), concept-escalation +
teacher override (R11), completion (R13), certificate (R14), the `guardianships /
teaching_assignments / progress / completions / certificates` schema (R21), and guardian consent
(R26). It does **not** own the mastery model (R11), the authorization model (ADR-P002), or DDL (R21).

## §2 — The Communication Boundary (load-bearing — Locked #2)
Everything surfaced to a parent or teacher is a comprehension/operational **fact**: concept-mastery
state, module completion, certificate issuance, a concept escalated after exhausting its
remediation cap. **Forbidden by construction:** any behavioural or predictive characterization of a
child — "at-risk", "disengaged", "likely to fail", any inference, and any exposure of `signals` or
time-on-task. The data model enforces it: the parent/teacher read scope reaches `progress`,
`mastery`, and `certificates` only — never `signals`, and **no inference column exists** to surface
(comprehension-only-by-construction, R10/ADR-P002). This is the moat made concrete at the most
sensitive surface: a parent view that reports facts, not judgments about their child.

## §3 — Teacher Surface (`FRESH`)
Scoped by `teaching_assignments → org_unit` (ADR-P002 SBAC; `teaches()` / `in_scope()`): a roster
view of concept-mastery and completion (comprehension), and the **concept-escalation queue** —
concepts that hit `remediation_cycle_cap` and were escalated (R11 AR-D4). Actions: intervene, and a
**concept-mastery override** that is audit-logged (R11 AR-D5; teacher-in-the-loop, Locked #3). No
behavioural dashboards, no engagement scoring.

## §4 — Parent / Guardian Surface (`FRESH`)
The `guardian` role (ADR-P002), gated by `guardianships.verified` **and** an active guardian
consent (R26), gets a **read-only** view of their own child's `progress`, `mastery`, and
`certificates` — and nothing else (ADR-P002 §8). Row scope is `is_guardian_of(student)` (RLS).
Never `signals`, never inference.

## §5 — Alert System (`FRESH`)
Event-driven, **comprehension/operational events only**: module completed, certificate issued,
concept escalated (to the teacher), enrollment milestones. Each alert is a fact with a
curriculum-scoped reference ("Concept *X* not yet mastered after N attempts"), not a judgment
("falling behind"). Delivery is in-portal plus opt-in, consent-gated notification (R26). Every
alert is **audit-logged** (who was notified of what, when). No behavioural or predictive alert may
exist in this system.

## §6 — RLS & Scope Enforcement
Teacher reads resolve through `teaching_assignments` + `in_scope()`; guardian reads through
`is_guardian_of()` + `guardianships.verified`; both carry the **comprehension-only column
allow-list** as an S2 overlay (R22). Deny-by-default; a column outside the allow-list is
unreachable, not merely hidden.

## §7 — Comprehension-Only Alignment
The within-tenant parent/teacher views are comprehension facts about that institution's students;
they are entirely separate from — and never a backdoor to — the de-identified, aggregate-only
cross-institutional government channel (ADR-P001). Individual records never leave the tenant.

## §8 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| Concept-escalation queue; teacher override (audit-logged) | R11 | teacher portal surface |
| Guardian comprehension-only read scope | ADR-P002 §8 (designed) | parent portal surface |
| Notification/event emit pattern | gamification fire-and-forget precedent | comprehension-only alert system |
| Communication boundary | locked principle (#2) | instantiated allow-list + audit |

## §9 — Cross-References
Depends on: R11 (escalation/override), R13 (completion), R14 (certificate), ADR-P001/P002 (§8),
R21 (relationship tables), R22 (RLS overlay), R26 (guardian consent + notification consent).
Closes Persona 1 (R11–R15).

## §10 — Open Flags
- Notification delivery channel (email/SMS/push) and notification-consent capture → R26 / Phase detail.
- The exact comprehension-only column allow-list for guardian/teacher reads is pinned with R22 and R26.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial P1 Parent–Teacher Alerts spec. Defines the comprehension-only communication boundary (facts not judgments; no behavioural/predictive characterization of minors; read scope reaches progress/mastery/certificates only, enforced by construction). FRESH teacher surface (teaching_assignments-scoped roster + concept-escalation queue + audit-logged override), parent/guardian surface (verified-consent-gated, own-child comprehension-only read), and event-driven comprehension-only alert system (audit-logged). Closes Persona 1. | Founder (AG) — drafted with Chief Product Architect |
