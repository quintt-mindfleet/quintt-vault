---
title: "Academy — Foundation to level 2 and 4 trace: tutor"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-tutor-architecture-v1.2]]", "[[academy-system-and-component-architecture-v1.1]]", "[[academy-foundation-l2-l4-trace-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-1-2-4-Trace/academy-foundation-l2-l4-trace-tutor-v0.1.md"
tags: [academy, architecture, trace, level-2, cross-cutting, draft]
---

# Tutor — foundation → logical ownership and cross-cutting requirements

Source: [[academy-tutor-architecture-v1.2]]. Source section references are review groupings; parent source plus current approved later decisions remain authoritative. [[academy-system-and-component-architecture-v1.1|Integrated Level 2 register §6]] supplies system/component IDs. This is a **draft responsibility-level assessment**, not evidence of complete per-clause coverage, executable enforcement, test results or new approvals.

| Level 1 section | Requirement being traced | Level 2 evidence (integrated register §6) | Level 4 evidence | Finding and remaining verification |
|---|---|---|---|---|
| §3–6 | Lumi uses seven behaviour families and 16 styles as appropriate; learners can ask for alternative explanations. | SYS-06 CMP-13; SYS-05 CMP-26 | EV; G §5/9 | Tutor interaction ownership and candidate evaluation exist; style-by-style requirements and unexecuted checks need trace. |
| §7 | Use approved materials and permitted general knowledge; label assumptions and uncertainty and escalate appropriately. | SYS-06 CMP-13/14; SYS-08 CMP-18/19 | EP-04/07; MS-01; G §5 | Teaching/retrieval and support ownership exists; grounding and escalation scenarios need evaluation. |
| §8 | Separate private tutoring from disclosed faculty-reviewed sessions and formal assessment with human decision. | SYS-06 CMP-13; SYS-07 CMP-15/16 | EP-05/06; ML-04/05; G §5/6 | Responsibilities exist; notice, assignment and exact evidence boundaries need trace. |
| §9 | Keep private conversation, optional memory, progress, formal evidence and audit distinct; authorised learner controls. | SYS-06 CMP-13; SYS-05 CMP-10; SYS-07 CMP-15; SYS-09 CMP-20 | EP-05/06/08; OT-04; G §3/5 | Use later approved limited-preference memory lifecycle; do not infer full-profile persistence or automatic sharing. |
| §10 | Reminders and re-engagement should be balanced, contextual and under learner control. | SYS-06 CMP-13; SYS-10 CMP-23; SYS-05 CMP-26 | EP-06/09; ML-08; G §3/5 | Responsibilities identified; preferences, mandatory versus optional notices and timing remain open. |
| §11–12 | Evaluate safety, teaching quality and recovery with authorised content, human review and appropriate evidence. | SYS-06 CMP-13/14; SYS-09 CMP-20/21; SYS-11 CMP-25 | EV; MS-01/06; OT-04; G §5/9 | Candidate evaluation is not an executed result; model, provider, thresholds and production release remain open. |

## Level 4 evidence key

- **G:** [[academy-governance-ethics-privacy-security-requirements-v0.3]]; IDs/sections above are specific references, not live results.
- **EP:** [[academy-postgresql-enforcement-policy-design-v1.2]]; IDs/sections above are specific references, not live results.
- **ML:** [[academy-observability-metrics-learning-payment-v1.1]]; IDs/sections above are specific references, not live results.
- **MS:** [[academy-observability-metrics-persona-safety-v1.1]]; IDs/sections above are specific references, not live results.
- **OT:** [[academy-observability-telemetry-requirements-v1.1]]; IDs/sections above are specific references, not live results.
- **EV:** [[academy-lumi-style-evaluation-authoring-batch-v1.0]]; IDs/sections above are specific references, not live results.

**Interpretation:** ownership identified ≠ complete specification or control. Where a source uses historical language, apply later approved current decisions and preserve any actual conflict for controlled review. No programme or script is reopened by this trace.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked level 1 to level 2 and level 4 coverage review; no approval or implementation. |
