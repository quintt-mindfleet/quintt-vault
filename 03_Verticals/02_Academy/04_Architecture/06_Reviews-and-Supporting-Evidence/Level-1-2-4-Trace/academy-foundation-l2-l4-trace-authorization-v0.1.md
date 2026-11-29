---
title: "Academy — Foundation to level 2 and 4 trace: authorization"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-system-and-component-architecture-v1.1]]", "[[academy-foundation-l2-l4-trace-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-1-2-4-Trace/academy-foundation-l2-l4-trace-authorization-v0.1.md"
tags: [academy, architecture, trace, level-2, cross-cutting, draft]
---

# Authorization — foundation → logical ownership and cross-cutting requirements

Source: [[academy-authorization-architecture-v1.2]]. Source section references are review groupings; parent source plus current approved later decisions remain authoritative. [[academy-system-and-component-architecture-v1.1|Integrated Level 2 register §6]] supplies system/component IDs. This is a **draft responsibility-level assessment**, not evidence of complete per-clause coverage, executable enforcement, test results or new approvals.

| Level 1 section | Requirement being traced | Level 2 evidence (integrated register §6) | Level 4 evidence | Finding and remaining verification |
|---|---|---|---|---|
| §2–2.2 | Independently evaluate actor, purpose, scope and current context; separate B2C and each B2B account and records. | SYS-01 CMP-01/02/03; SYS-03 CMP-04 | EP-01/02; MP-04; G §3–4 | Named responsibility and policy classes exist; exact consumer tenant representation, enforcement boundaries and negative-case coverage remain open. |
| §2.3–2.5 | One associated email/account, at most two addresses and one active; verified addition, expiry, recovery and organisation conditions. | SYS-01 CMP-01/03; SYS-03 CMP-04; SYS-10 CMP-23 | EP-01/02/09; MP-04; G §3–4 | Identity/account responsibilities present; precise time, pending-address reservation and active-address withdrawal remain open. |
| §3–4.2 | Platform roles, privileged actions and oversight are purpose-scoped; audit rights do not grant unrestricted learner access. | SYS-01 CMP-03; SYS-09 CMP-20; SYS-11 CMP-25 | EP-08/09; MP-04/05; G §2/4 | Policy/trace responsibilities present; matrix-to-component/action trace and privileged bypass handling remain to validate. |
| §4.3–4.4 | Organisation administration, delegated cohorts and sponsor reporting exclude unrelated records, private chats and raw answers by default. | SYS-03 CMP-04/05; SYS-01 CMP-03 | EP-02/05; MP-04; G §3/4 | Logical boundaries present; complete reporting action and audience mapping remains open. |
| §4.5–4.6; §5 | Quintuple assigns faculty/assessors; payment, invitation, programme entitlement, seat and credit are distinct. | SYS-03 CMP-05; SYS-04 CMP-06/07/08; SYS-07 CMP-15/16; SYS-10 CMP-22 | EP-03/05/09/10; ML-06/07; G §6 | Responsibilities mapped; exact actor-to-action and credit precision trace remains open. |
| §6–8 | Persona checks and handoffs are independent; protect data, actual denial review, pause and affected-operation failure. | SYS-02 CMP-11/12; SYS-08 CMP-19; SYS-09 CMP-20/21 | EP-07/08/12; MS-02/04/06; G §5/8 | Responsibilities and candidate safeguards identified; complete per-action policy and safe-recovery design not demonstrated. |

## Level 4 evidence key

- **G:** [[academy-governance-ethics-privacy-security-requirements-v0.3]]; IDs/sections above are specific references, not live results.
- **EP:** [[academy-postgresql-enforcement-policy-design-v1.2]]; IDs/sections above are specific references, not live results.
- **MP:** [[academy-observability-metrics-platform-v1.1]]; IDs/sections above are specific references, not live results.
- **ML:** [[academy-observability-metrics-learning-payment-v1.1]]; IDs/sections above are specific references, not live results.
- **MS:** [[academy-observability-metrics-persona-safety-v1.1]]; IDs/sections above are specific references, not live results.

**Interpretation:** ownership identified ≠ complete specification or control. Where a source uses historical language, apply later approved current decisions and preserve any actual conflict for controlled review. No programme or script is reopened by this trace.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked level 1 to level 2 and level 4 coverage review; no approval or implementation. |
