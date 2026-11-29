---
title: "Academy — Foundation to level 2 and 4 trace: persona"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-persona-foundation-architecture-v1.0]]", "[[academy-system-and-component-architecture-v1.1]]", "[[academy-foundation-l2-l4-trace-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-1-2-4-Trace/academy-foundation-l2-l4-trace-persona-v0.1.md"
tags: [academy, architecture, trace, level-2, cross-cutting, draft]
---

# Persona — foundation → logical ownership and cross-cutting requirements

Source: [[academy-persona-foundation-architecture-v1.0]]. Source section references are review groupings; parent source plus current approved later decisions remain authoritative. [[academy-system-and-component-architecture-v1.1|Integrated Level 2 register §6]] supplies system/component IDs. This is a **draft responsibility-level assessment**, not evidence of complete per-clause coverage, executable enforcement, test results or new approvals.

| Level 1 section | Requirement being traced | Level 2 evidence (integrated register §6) | Level 4 evidence | Finding and remaining verification |
|---|---|---|---|---|
| §2–3 | Separate personas, humans, models, service identities and credentials; scope action, human control and AI disclosure. | SYS-01 CMP-02/03; SYS-02 CMP-11; SYS-08 CMP-19 | EP-07/12; MS-01; G §4/5 | Identity and lifecycle responsibilities exist; exact identity/credential and disclosure boundaries require trace. |
| §3 | Allow routine authorised work; independently check reads, advice, handoffs and action, with no self-grant. | SYS-01 CMP-03; SYS-02 CMP-11/12; SYS-11 CMP-24 | EP-07/12; MP-04; G §4/5 | Authorisation and task boundaries present; actor/operation control completeness remains open. |
| §4 | Use approved knowledge and relevant, optional, learner-controlled memory; do not automatically share private context. | SYS-06 CMP-13/14; SYS-05 CMP-09; SYS-01 CMP-03 | EP-04/06/07; OT-04; G §3/5 | Named Tutor/retrieval responsibilities exist; memory control and per-persona source trace remain open. |
| §5 | Handoffs require fresh recipient authorisation; every actual denial remains denied and goes to Founder via Nex. | SYS-02 CMP-12; SYS-08 CMP-19; SYS-09 CMP-20 | EP-12; MS-02/03/04; G §2/5 | Denial and handoff responsibility identified; individual-event integrity and queue recovery need full trace. |
| §6–7 | Tool/model access, sensitive processing and location require independent checks; pause safely and Founder approves restart. | SYS-11 CMP-24/25; SYS-02 CMP-11/12; SYS-09 CMP-21 | EP-07/12; MS-05/06/07; G §7/8 | Safeguard requirements identified; provider assessment, safe-stop and release tests remain open. |
| §7–8 | Human-controlled persona changes, scoped trace, corrective action and proportionate evidence underpin oversight. | SYS-02 CMP-11; SYS-09 CMP-20/21; SYS-08 CMP-19 | EP-08/12; OT-04/07; G §2/4/9 | Ownership exists; complete lifecycle and oversight control catalogue not established. |

## Level 4 evidence key

- **G:** [[academy-governance-ethics-privacy-security-requirements-v0.3]]; IDs/sections above are specific references, not live results.
- **EP:** [[academy-postgresql-enforcement-policy-design-v1.2]]; IDs/sections above are specific references, not live results.
- **MP:** [[academy-observability-metrics-platform-v1.1]]; IDs/sections above are specific references, not live results.
- **MS:** [[academy-observability-metrics-persona-safety-v1.1]]; IDs/sections above are specific references, not live results.
- **OT:** [[academy-observability-telemetry-requirements-v1.1]]; IDs/sections above are specific references, not live results.

**Interpretation:** ownership identified ≠ complete specification or control. Where a source uses historical language, apply later approved current decisions and preserve any actual conflict for controlled review. No programme or script is reopened by this trace.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked level 1 to level 2 and level 4 coverage review; no approval or implementation. |
