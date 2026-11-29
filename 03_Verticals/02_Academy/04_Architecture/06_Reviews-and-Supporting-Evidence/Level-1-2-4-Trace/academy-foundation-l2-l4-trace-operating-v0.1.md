---
title: "Academy — Foundation to level 2 and 4 trace: operating"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-operating-architecture-v1.1]]", "[[academy-system-and-component-architecture-v1.1]]", "[[academy-foundation-l2-l4-trace-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-1-2-4-Trace/academy-foundation-l2-l4-trace-operating-v0.1.md"
tags: [academy, architecture, trace, level-2, cross-cutting, draft]
---

# Operating — foundation → logical ownership and cross-cutting requirements

Source: [[academy-operating-architecture-v1.1]]. Source section references are review groupings; parent source plus current approved later decisions remain authoritative. [[academy-system-and-component-architecture-v1.1|Integrated Level 2 register §6]] supplies system/component IDs. This is a **draft responsibility-level assessment**, not evidence of complete per-clause coverage, executable enforcement, test results or new approvals.

| Level 1 section | Requirement being traced | Level 2 evidence (integrated register §6) | Level 4 evidence | Finding and remaining verification |
|---|---|---|---|---|
| §2–3 | Quintuple owns programme, faculty and assessment; direct and sponsored learner relationships stay separate. | SYS-03 CMP-04/05; SYS-07 CMP-15/16 | EP-01/02/05; G §2/6 | Domain ownership and policy responsibilities exist; detailed delegation and assignment trace required. |
| §3–4 | Manage the learner journey from account/invitation, entitlement and learning to assessment and certificate. | SYS-03 CMP-04/05; SYS-04 CMP-06/07/08; SYS-05 CMP-09/10/26; SYS-07 CMP-15/17 | EP-02/03/05; ML-01/04/05; G §3/6 | Logical end-to-end owners exist; transitions across ownership boundaries require a clause-level check. |
| §3–5 | Lumi, Orbi, Pris and Nex have distinct purposes; independent checks, human oversight and denied-request review. | SYS-02 CMP-11/12; SYS-06 CMP-13/14; SYS-08 CMP-18/19; SYS-09 CMP-20/21 | EP-07/08/12; MS-01/02/04; G §5 | Named system ownership exists; no individual privileges or operational persona assumed. |
| §5–6 | Govern knowledge, permitted disclosure, trace, human corrections and production lineage. | SYS-05 CMP-09; SYS-06 CMP-14; SYS-09 CMP-20; SYS-11 CMP-24 | EP-04/08; OT-04/07; G §3/4/7 | Logical responsibility identified; content-specific retention, publication and evidence controls need trace. |
| §6–7 | Use AWS-first direction and independently protected storage, model interfaces and operational safeguards without assuming services. | SYS-11 CMP-24/25; SYS-09 CMP-21 | EP-07/09; MP-06/08/09; G §7/8 | Operations responsibility exists; provider selection, topology and recovery checks remain open. |

## Level 4 evidence key

- **G:** [[academy-governance-ethics-privacy-security-requirements-v0.3]]; IDs/sections above are specific references, not live results.
- **EP:** [[academy-postgresql-enforcement-policy-design-v1.2]]; IDs/sections above are specific references, not live results.
- **MP:** [[academy-observability-metrics-platform-v1.1]]; IDs/sections above are specific references, not live results.
- **ML:** [[academy-observability-metrics-learning-payment-v1.1]]; IDs/sections above are specific references, not live results.
- **MS:** [[academy-observability-metrics-persona-safety-v1.1]]; IDs/sections above are specific references, not live results.
- **OT:** [[academy-observability-telemetry-requirements-v1.1]]; IDs/sections above are specific references, not live results.

**Interpretation:** ownership identified ≠ complete specification or control. Where a source uses historical language, apply later approved current decisions and preserve any actual conflict for controlled review. No programme or script is reopened by this trace.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked level 1 to level 2 and level 4 coverage review; no approval or implementation. |
