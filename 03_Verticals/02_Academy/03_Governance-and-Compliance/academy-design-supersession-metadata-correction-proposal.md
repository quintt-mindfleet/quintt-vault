---
title: "Academy — Design Supersession Metadata Correction Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-design-supersession-metadata-correction-proposal]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-developer-design-shared-conventions]]", "[[academy-observability-operations-batch]]", "[[academy-pmo-decisions-risks-open-items-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/03_Governance-and-Compliance/academy-design-supersession-metadata-correction-proposal.md"
tags: [academy, metadata, controlled-correction, locked]
---

# Design supersession metadata correction proposal

**Founder approved and applied this metadata-only correction (D-469).** I identified an authoring error: 22 previously approved v1.0 files incorrectly list themselves in their `supersedes` frontmatter. The actual predecessors were preserved byte-for-byte as v0.1 files in `09_Archive/Superseded-Versions/2026/`. The substantive Founder approvals D-463 and D-467 and all current open decisions remain unchanged; this is a lineage metadata defect, not an invalidation of approved requirements. Do not silently edit locked files.

## Proposed controlled remedy

For each listed file, preserve its current v1.0 bytes in the approved archive, then create a v1.1 successor in its current Academy folder with `supersedes` pointing to the preserved v1.0. The archived v1.0's historical self-reference remains unchanged and is explained here; the chain from v1.0 to its v0.1 predecessor is recorded explicitly in this table. Add a changelog entry describing metadata-only correction; change version, file path, status metadata and current cohort cross-links as needed, without changing substantive requirements, open decisions or approval scope. Update living navigation/PMO links, not historical decision rows or unrelated locked sources. Check filename collisions, archive bytes, current links and decision mirrors. **Applied:** the v1.0 originals were preserved and v1.1 successors created, without changing substantive requirements or approvals.

| Affected approved v1.0 (currently self-linked) | Actual archived v0.1 predecessor | Current path relative to Academy |
|---|---|---|
| [[academy-data-design-assessment-qualification]] | [[academy-data-design-assessment-qualification]] | `07_Data-Model/academy-data-design-assessment-qualification-v1.0.md` |
| [[academy-data-design-content-learning]] | [[academy-data-design-content-learning]] | `07_Data-Model/academy-data-design-content-learning-v1.0.md` |
| [[academy-data-design-entitlement-payment]] | [[academy-data-design-entitlement-payment]] | `07_Data-Model/academy-data-design-entitlement-payment-v1.0.md` |
| [[academy-data-design-identity-organisation]] | [[academy-data-design-identity-organisation]] | `07_Data-Model/academy-data-design-identity-organisation-v1.0.md` |
| [[academy-data-design-persona-safety]] | [[academy-data-design-persona-safety]] | `07_Data-Model/academy-data-design-persona-safety-v1.0.md` |
| [[academy-contract-design-identity-policy]] | [[academy-contract-design-identity-policy]] | `08_Contracts/academy-contract-design-identity-policy-v1.0.md` |
| [[academy-contract-design-learning-assessment]] | [[academy-contract-design-learning-assessment]] | `08_Contracts/academy-contract-design-learning-assessment-v1.0.md` |
| [[academy-contract-design-organisation-payment]] | [[academy-contract-design-organisation-payment]] | `08_Contracts/academy-contract-design-organisation-payment-v1.0.md` |
| [[academy-contract-design-persona-safety]] | [[academy-contract-design-persona-safety]] | `08_Contracts/academy-contract-design-persona-safety-v1.0.md` |
| [[academy-developer-design-shared-conventions]] | [[academy-developer-design-shared-conventions]] | `08_Contracts/academy-developer-design-shared-conventions-v1.0.md` |
| [[academy-observability-alert-catalog]] | [[academy-observability-alert-catalog]] | `10_Operations-and-Release/Observability/academy-observability-alert-catalog-v1.0.md` |
| [[academy-observability-alert-lifecycle]] | [[academy-observability-alert-lifecycle]] | `10_Operations-and-Release/Observability/academy-observability-alert-lifecycle-v1.0.md` |
| [[academy-observability-metrics-learning-payment]] | [[academy-observability-metrics-learning-payment]] | `10_Operations-and-Release/Observability/academy-observability-metrics-learning-payment-v1.0.md` |
| [[academy-observability-metrics-persona-safety]] | [[academy-observability-metrics-persona-safety]] | `10_Operations-and-Release/Observability/academy-observability-metrics-persona-safety-v1.0.md` |
| [[academy-observability-metrics-platform]] | [[academy-observability-metrics-platform]] | `10_Operations-and-Release/Observability/academy-observability-metrics-platform-v1.0.md` |
| [[academy-observability-operations-batch]] | [[academy-observability-operations-batch]] | `10_Operations-and-Release/Observability/academy-observability-operations-batch-v1.0.md` |
| [[academy-observability-privacy-and-evidence]] | [[academy-observability-privacy-and-evidence]] | `10_Operations-and-Release/Observability/academy-observability-privacy-and-evidence-v1.0.md` |
| [[academy-observability-telemetry-requirements]] | [[academy-observability-telemetry-requirements]] | `10_Operations-and-Release/Observability/academy-observability-telemetry-requirements-v1.0.md` |
| [[academy-runbook-access-telemetry-failure]] | [[academy-runbook-access-telemetry-failure]] | `10_Operations-and-Release/Observability/academy-runbook-access-telemetry-failure-v1.0.md` |
| [[academy-runbook-backup-restore-and-service-recovery]] | [[academy-runbook-backup-restore-and-service-recovery]] | `10_Operations-and-Release/Observability/academy-runbook-backup-restore-and-service-recovery-v1.0.md` |
| [[academy-runbook-learning-payment-disruption]] | [[academy-runbook-learning-payment-disruption]] | `10_Operations-and-Release/Observability/academy-runbook-learning-payment-disruption-v1.0.md` |
| [[academy-runbook-persona-pause-and-recovery]] | [[academy-runbook-persona-pause-and-recovery]] | `10_Operations-and-Release/Observability/academy-runbook-persona-pause-and-recovery-v1.0.md` |

## Current successor versions

Historical v1.0 links above point to byte-preserved originals in the archive; v0.1 predecessors are likewise preserved. Current approved documents are:

- [[academy-data-design-assessment-qualification]]
- [[academy-data-design-content-learning]]
- [[academy-data-design-entitlement-payment]]
- [[academy-data-design-identity-organisation]]
- [[academy-data-design-persona-safety]]
- [[academy-contract-design-identity-policy]]
- [[academy-contract-design-learning-assessment]]
- [[academy-contract-design-organisation-payment]]
- [[academy-contract-design-persona-safety]]
- [[academy-developer-design-shared-conventions]]
- [[academy-observability-alert-catalog]]
- [[academy-observability-alert-lifecycle]]
- [[academy-observability-metrics-learning-payment]]
- [[academy-observability-metrics-persona-safety]]
- [[academy-observability-metrics-platform]]
- [[academy-observability-operations-batch]]
- [[academy-observability-privacy-and-evidence]]
- [[academy-observability-telemetry-requirements]]
- [[academy-runbook-access-telemetry-failure]]
- [[academy-runbook-backup-restore-and-service-recovery]]
- [[academy-runbook-learning-payment-disruption]]
- [[academy-runbook-persona-pause-and-recovery]]

## Review notes

A v1.1 successor must not change technical scope, values, decisions, runbook authority or verification status. Full inventory and inbound-link assessment, including links inside the two cohorts, are required before any correction. External consumers of old paths are unknown. The interaction cohort was checked before publication and is not affected by this defect. No legacy content, programme or script is amended.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Disclosed 22 incorrect self-supersession entries and proposed a controlled metadata correction. |
| v1.0 | 2026-11-23 | Founder approved and applied scoped metadata-only correction (D-469). |
