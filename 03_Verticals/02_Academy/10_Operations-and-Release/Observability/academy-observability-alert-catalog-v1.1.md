---
title: "Academy — Academy alert catalogue"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-observability-alert-catalog-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-observability-operations-batch-v1.1]]", "[[academy-observability-metrics-platform-v1.1]]", "[[academy-observability-metrics-learning-payment-v1.1]]", "[[academy-observability-metrics-persona-safety-v1.1]]", "[[academy-observability-alert-lifecycle-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/10_Operations-and-Release/Observability/academy-observability-alert-catalog-v1.1.md"
tags: [academy, observability, operations, authoring, locked]
---

# Academy alert catalogue

> **Founder-approved Academy requirements at stated scope (D-467).** No monitoring, alert, infrastructure, test, service, provider or production access is established or authorised by this file. Existing approved requirements take precedence. Values and operational choices marked open need separate decisions; examples and checks are unexecuted.

## Read before using

Each row is a **approved candidate condition at stated scope**, not an active alert. Threshold, evaluation window, severity, notification channels, escalation owner and quieting policy are **open for every row** and must be calibrated on Academy workload, risk and approved response capacity. “Any occurrence” below means a candidate signal for triage, not an approved paging threshold. A missing series, stale collector or denominator of zero is **unknown**, never an automatic all-clear. Alert grouping cannot remove mandatory denied-request events. See [[academy-observability-alert-lifecycle-v1.1|lifecycle]].

| Alert ID | Candidate condition / signal | Why it matters and first response | Runbook |
|---|---|---|---|
| A-01 Policy service unavailable | MP-04 unavailable/invalid-context rise, or missing policy heartbeat | Affected permission check must fail closed; distinguish from actual denial. | [[academy-runbook-access-telemetry-failure-v1.1|Access/trace]] |
| A-02 Required trace failure | MP-05 failed/unknown, or trace persistence unavailable | Block affected interaction, investigate integrity and delivery. | [[academy-runbook-access-telemetry-failure-v1.1|Access/trace]] |
| A-03 Suspected isolation incident | Independently evidenced cross-scope access or denial-control failure; MP-04 anomaly alone is not proof | Contain affected capability and escalate through authorised incident process; preserve minimum evidence. | [[academy-runbook-access-telemetry-failure-v1.1|Access/trace]] |
| A-04 Telemetry missing/dropped | MP-06 stale/missing or MP-07 drops | Operational visibility unknown, not system healthy. | [[academy-runbook-access-telemetry-failure-v1.1|Access/trace]] |
| A-05 Learning delivery disruption | ML-02 error/unknown or ML-03 save failure over a defined population | Inform affected learners; preserve separately authorised reading where technically possible. | [[academy-runbook-learning-payment-disruption-v1.1|Learning/payment]] |
| A-06 Assessment intake or review backlog | ML-04 error/unknown or ML-05 backlog/age beyond agreed limits | Preserve submitted evidence and independent human decision; no automatic failure. | [[academy-runbook-learning-payment-disruption-v1.1|Learning/payment]] |
| A-07 Payment uncertainty | ML-06 uncertain/error or ML-07 backlog | Do not infer payment or ask for repeat payment without reconciliation. | [[academy-runbook-learning-payment-disruption-v1.1|Learning/payment]] |
| A-08 Persona denial routing failure | MS-02 recorded denial not reconciled to review route, MS-04 failure/unknown or MS-03 backlog | Keep actual denial denied; retain review obligation and route via Nex/Masterpod to Founder. | [[academy-runbook-persona-pause-and-recovery-v1.1|Persona/pause]] |
| A-09 Pause or action uncertainty | MS-06 inconsistent/unavailable or MS-07 unstoppable/completed/unknown | Prevent affected work where required; flag uncertain actions, Founder controls restart. | [[academy-runbook-persona-pause-and-recovery-v1.1|Persona/pause]] |
| A-10 Backup or restore concern | Verified scheduled backup/restore result missing or failed; no metric is claimed defined yet | Backup existence is not verified recovery; treat state as unknown. | [[academy-runbook-backup-restore-and-service-recovery-v1.1|Backup/recovery]] |
| A-11 DB saturation/transaction failures | MP-08 utilisation or MP-09 failures over agreed window | Investigate without privileged bypass; thresholds unselected. | [[academy-runbook-backup-restore-and-service-recovery-v1.1|Backup/recovery]] |

Before implementation, map each alert to an authoritative source, exact query/denominator, owner, threshold/window, severity and escalation; add synthetic allow/failure/missing-data/duplicate/recovery tests. No alert is approved live or tested.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Academy-specific operational authoring; no implementation or verification. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring at stated scope (D-467); open choices and unexecuted checks remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
