---
title: "Academy Level 2 — Operating architecture view"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-operating-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/01_Architecture-Views/01_Operating/academy-level2-view-operating-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# Operating — Level 2 view

This navigation brings existing Level 1 and Level 2 sources together. Mappings below repeat the **draft grouped trace** as an index, not a new approved architecture, exhaustive reconciliation or proof of coverage.

**Related Level 2 architecture documents:** [[academy-l2-organisation-seats-and-entitlements-v1.0]], [[academy-l2-persona-authority-and-handoff-v1.0]], [[academy-l2-trace-pause-and-recovery-v1.0]].

**Approved architecture (D-474):** [[academy-l2-governed-learner-journey-v1.0]], [[academy-l2-support-disclosure-and-human-review-v1.0]], [[academy-l2-data-service-and-operational-boundaries-v1.0]].

**Approved action-level architecture (D-474):** [[academy-l2-platform-administration-and-sensitive-access-v1.0]], [[academy-l2-organisation-authority-and-reporting-v1.0]]. The source role cells remain authoritative.

**Approved Level 2 lifecycle architecture (D-475):** [[academy-l2-persona-denial-decision-and-recheck-v1.0]].

**Approved Level 2 architecture (D-478):** [[academy-l2-persona-tool-admission-and-action-boundary-v1.0]], [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0]].

**Approved Level 2 architecture (D-479):** [[academy-l2-sponsored-seat-reservation-and-credit-v1.0]], [[academy-l2-ag-completion-and-fde-study-gates-v1.0]].

**New Level 2 drafts:** [[academy-l2-persona-charter-change-and-review-v0.1]], [[academy-l2-trace-access-correction-and-disposal-v0.1]].

## Foundational inputs and draft traces

- [[academy-operating-architecture-v1.1|Operating source]] → [[academy-foundation-l2-l4-trace-operating-v0.1|Level 2/4 trace and open findings]]

## Mapped responsibilities

| Source section | Requirement grouping | Logical systems and component navigation |
|---|---|---|
| [[academy-operating-architecture-v1.1|Operating]] §2–3 | Quintuple owns programme, faculty and assessment; direct and sponsored learner relationships stay separate. | [[academy-level2-system-03-index-v0.1|SYS-03]] / [[academy-level2-components-system-03-index-v0.1|CMP-04, CMP-05]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15, CMP-16]] |
| [[academy-operating-architecture-v1.1|Operating]] §3–4 | Manage the learner journey from account/invitation, entitlement and learning to assessment and certificate. | [[academy-level2-system-03-index-v0.1|SYS-03]] / [[academy-level2-components-system-03-index-v0.1|CMP-04, CMP-05]]; [[academy-level2-system-04-index-v0.1|SYS-04]] / [[academy-level2-components-system-04-index-v0.1|CMP-06, CMP-07, CMP-08]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10, CMP-26]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15, CMP-17]] |
| [[academy-operating-architecture-v1.1|Operating]] §3–5 | Lumi, Orbi, Pris and Nex have distinct purposes; independent checks, human oversight and denied-request review. | [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11, CMP-12]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13, CMP-14]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-18, CMP-19]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20, CMP-21]] |
| [[academy-operating-architecture-v1.1|Operating]] §5–6 | Govern knowledge, permitted disclosure, trace, human corrections and production lineage. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-14]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-operating-architecture-v1.1|Operating]] §6–7 | Use AWS-first direction and independently protected storage, model interfaces and operational safeguards without assuming services. | [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24, CMP-25]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-21]] |

The corpus boundary and lesson blueprint appear in all applicable views without copying their source files. Level 4 requirements remain in their current authoritative locations, referenced from the linked traces; Level 4 organisation is not performed in this Level 2 work. Any genuinely missing responsibility or conflict is an open finding to discuss with the Founder, not permission to redraft.

## Approved logical system architecture files

The actual approved files are stored once in their respective Level 2 system folders; these links do not imply exclusive ownership by this foundation.

- [[academy-sys-02-persona-workforce-architecture-v1.0|SYS-02 system architecture]]
- [[academy-sys-03-learner-organisation-architecture-v1.0|SYS-03 system architecture]]
- [[academy-sys-04-programme-entitlements-architecture-v1.0|SYS-04 system architecture]]
- [[academy-sys-05-content-delivery-architecture-v1.0|SYS-05 system architecture]]
- [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|SYS-06 system architecture]]
- [[academy-sys-07-assessment-faculty-architecture-v1.0|SYS-07 system architecture]]
- [[academy-sys-08-support-governance-architecture-v1.0|SYS-08 system architecture]]
- [[academy-sys-09-trace-safety-architecture-v1.0|SYS-09 system architecture]]
- [[academy-sys-11-infrastructure-operations-architecture-v1.0|SYS-11 system architecture]]

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Added direct links to relocated approved system architecture files. |
| v0.1 | 2026-11-23 | Linked additional source-derived Level 2 drafts for review. |
| v0.1 | 2026-11-23 | Linked next batch of source-derived Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked action-level authorisation architecture drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked tool/model Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked new source-derived Level 2 boundary drafts. |
