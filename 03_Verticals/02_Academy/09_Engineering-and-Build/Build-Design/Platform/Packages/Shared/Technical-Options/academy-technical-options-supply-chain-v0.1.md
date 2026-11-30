---
title: "Academy Technical Options — Package supply chain and build reproducibility"
version: "0.1"
status: draft
---

# Package supply chain and build reproducibility

**Decision-preparation draft** for DT-01, DT-02, DT-18; expands [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] and [[academy-tech-dependency-candidate-register-v0.1|candidate dependency register]]. Comparisons are logical trade-offs, not verified vendor claims or selected products. Existing approved decisions and locked ADRs prevail.

| Option | Potential benefit | Cost or risk to evaluate |
|---|---|---|
| One workspace with a single lockfile for Platform | Unified dependency updates and reproducible install across approved Platform apps/modules. | Larger dependency blast radius; evaluate workspace tooling and distinct app deployment needs. |
| Multiple lockfiles within Platform | Can isolate app-specific dependencies and update schedules. | Contract consistency, duplicate versions and CI complexity must be managed. |
| Independently deployed services immediately | Independent deployment boundaries may offer flexibility later. | Contrary to assuming a simple initial modular application; substantially more operational and cross-service coordination. |

**Provisional evaluation direction:** compare repository-local workspace strategies for the approved modular Platform, with separate Infra repository and vault. Do not create extra services or repositories by assumption. Freeze selected versions and lockfile only after compatibility, licence and security review; npm latest metadata is a timestamped input, not a safe pin.

**Evidence before choosing:** declared/actual supported runtime, peer and transitive dependencies, exact licence obligations, source provenance and vulnerability response, reproducible Intel Mac and CI installs, controlled secret references, update/rollback and dependency ownership. Verify fresh current metadata when decisions are made; no packages installed by this brief.

**Dependencies / hold:** final app/tool choices, package ownership, repository access and environment decisions precede any approved manifest. Protect old MVP repositories and existing local databases.

## Approval boundary

Before selection, record the actual option versions, supported environments, evidence/date, trade-offs, costs, security/privacy, deciding authority, affected sources and controlled ADR or amendment as applicable. This brief authorises no installation, data use, development, testing, infrastructure or release.
