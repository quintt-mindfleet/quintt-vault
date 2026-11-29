---
title: "Academy Level 2 — SYS-03 Learner and Organisation navigation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-sys-03-learner-organisation-architecture-v1.0]]", "[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-03_Learner-and-Organisation/academy-level2-system-03-index-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# SYS-03 — Learner and Organisation

**Level 2 authority:** [[academy-system-and-component-architecture-v1.1|integrated system/component architecture §6]]. **Approved logical system architecture (in this folder):** [[academy-sys-03-learner-organisation-architecture-v1.0|open system architecture]]. **Related Level 3 source:** [[academy-sys-03-learner-organisation-specification-v1.0|approved system specification]]. The architecture was relocated without content changes; the system specification remains in its existing location. Both retain their original scope and status.

**Components:** [[academy-level2-components-system-03-index-v0.1|component navigation for this system]].

## Foundational source mapping (draft review)

These rows come from the grouped source traces, not a verified exhaustive clause-by-clause inventory. A system reference does not independently approve an operation or imply implementation.

| Foundation and section | Mapped responsibility from prior trace | Detailed trace |
|---|---|---|
| [[academy-operating-architecture-v1.1|Operating]] §2–3 | Quintuple owns programme, faculty and assessment; direct and sponsored learner relationships stay separate. | [[academy-foundation-l2-l4-trace-operating-v0.1|finding and Level 4 evidence]] |
| [[academy-operating-architecture-v1.1|Operating]] §3–4 | Manage the learner journey from account/invitation, entitlement and learning to assessment and certificate. | [[academy-foundation-l2-l4-trace-operating-v0.1|finding and Level 4 evidence]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §2–2.2 | Independently evaluate actor, purpose, scope and current context; separate B2C and each B2B account and records. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §2.3–2.5 | One associated email/account, at most two addresses and one active; verified addition, expiry, recovery and organisation conditions. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §4.3–4.4 | Organisation administration, delegated cohorts and sponsor reporting exclude unrelated records, private chats and raw answers by default. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §4.5–4.6; §5 | Quintuple assigns faculty/assessors; payment, invitation, programme entitlement, seat and credit are distinct. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |

**Outstanding:** Resolve the precise source-to-responsibility mapping, gaps and conflicts before claiming Level 2 completeness. No extra architecture file, system or component is implied by this navigation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Linked approved logical architecture relocated into this Level 2 folder; its content is unchanged. |
