---
title: "Academy Level 2 — Persona Foundation architecture view"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-persona-foundation-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/01_Architecture-Views/03_Persona-Foundation/academy-level2-view-persona-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# Persona Foundation — Level 2 view

This navigation brings existing Level 1 and Level 2 sources together. Mappings below repeat the **draft grouped trace** as an index, not a new approved architecture, exhaustive reconciliation or proof of coverage.

**Related Level 2 architecture documents:** [[academy-l2-persona-authority-and-handoff-v1.0]], [[academy-l2-trace-pause-and-recovery-v1.0]].

**Approved architecture (D-474):** [[academy-l2-support-disclosure-and-human-review-v1.0]], [[academy-l2-data-service-and-operational-boundaries-v1.0]].

**Approved Level 2 lifecycle architecture (D-475):** [[academy-l2-persona-denial-decision-and-recheck-v1.0]], [[academy-l2-learner-memory-and-record-boundaries-v1.0]].

**Approved Level 2 architecture (D-478):** [[academy-l2-persona-tool-admission-and-action-boundary-v1.0]], [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0]].

**New Level 2 drafts:** [[academy-l2-persona-charter-change-and-review-v0.1]], [[academy-l2-trace-access-correction-and-disposal-v0.1]], [[academy-l2-sensitive-support-access-and-review-v0.1]].

## Foundational inputs and draft traces

- [[academy-persona-foundation-architecture-v1.0|Persona source]] → [[academy-foundation-l2-l4-trace-persona-v0.1|Level 2/4 trace and open findings]]

## Mapped responsibilities

| Source section | Requirement grouping | Logical systems and component navigation |
|---|---|---|
| [[academy-persona-foundation-architecture-v1.0|Persona]] §2–3 | Separate personas, humans, models, service identities and credentials; scope action, human control and AI disclosure. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-02, CMP-03]]; [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-19]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §3 | Allow routine authorised work; independently check reads, advice, handoffs and action, with no self-grant. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]]; [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11, CMP-12]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §4 | Use approved knowledge and relevant, optional, learner-controlled memory; do not automatically share private context. | [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13, CMP-14]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09]]; [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §5 | Handoffs require fresh recipient authorisation; every actual denial remains denied and goes to Founder via Nex. | [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-12]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-19]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §6–7 | Tool/model access, sensitive processing and location require independent checks; pause safely and Founder approves restart. | [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24, CMP-25]]; [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11, CMP-12]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-21]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §7–8 | Human-controlled persona changes, scoped trace, corrective action and proportionate evidence underpin oversight. | [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20, CMP-21]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-19]] |

The corpus boundary and lesson blueprint appear in all applicable views without copying their source files. Level 4 requirements remain in their current authoritative locations, referenced from the linked traces; Level 4 organisation is not performed in this Level 2 work. Any genuinely missing responsibility or conflict is an open finding to discuss with the Founder, not permission to redraft.

## Approved logical system architecture files

The actual approved files are stored once in their respective Level 2 system folders; these links do not imply exclusive ownership by this foundation.

- [[academy-sys-01-identity-access-architecture-v1.0|SYS-01 system architecture]]
- [[academy-sys-02-persona-workforce-architecture-v1.0|SYS-02 system architecture]]
- [[academy-sys-05-content-delivery-architecture-v1.0|SYS-05 system architecture]]
- [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|SYS-06 system architecture]]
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
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked tool/model Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked new source-derived Level 2 boundary drafts. |
