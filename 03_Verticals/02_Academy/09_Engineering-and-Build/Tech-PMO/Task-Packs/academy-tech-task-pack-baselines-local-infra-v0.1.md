---
title: "Academy Tech PMO Task Pack — 01 — Baselines, local environment and non-production infrastructure"
version: "0.1"
status: draft
---

# 01 — Baselines, local environment and non-production infrastructure

> **Planning draft, not permission to start work.** Expands DT-01, DT-02, DT-18 in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|single proposed task sequence]]. The Founder approved [[academy-task-verification-planning-batch-approval-v1.0|D-565]] at working scope only. Task status/evidence remain in the register, not a competing tracker; every candidate test is unexecuted.

**Sources:** [[academy-tech-choice-platform-api-v0.1]], [[academy-tech-dependency-candidate-register-v0.1]], [[academy-tech-choice-postgres-data-access-v0.1]].

### Work boundaries
- **DT-01 / Platform + Infra:** after the completed Tech PMO green flag and repo ownership/access decisions, establish two private repositories under the approved local umbrella; keep the vault separate and preserve old MVP repositories. Record remote ownership, permissions, branch protection and accepted baseline revisions. Folder/repository creation is not authorised by this planning pack.
- **DT-02 / Platform:** use the selected, version-pinned and reviewed stack to define a reproducible synthetic-data local profile for the Founder's Intel Mac and OrbStack. Keep existing PostgreSQL untouched unless separately decided; pgAdmin inspection must use the appropriate scoped connection. Do not put secrets or production learner data in Git.
- **DT-18 / Infra:** only after approved build needs and infra/environment design, define separately controlled non-production infrastructure and deployment. AWS/S3 are directions; exact account structure, region verification, IAM, secrets, services, costs, observability, backup and recovery are not selected here.

### Acceptance evidence after authorisation
Record actual OS/runtime/image compatibility, selected package versions, reproducible setup, resource consumption and successful negative isolation tests; verify no secrets in both repositories. For non-production changes record approved account/role, IaC revision, configuration and recovery evidence. A successfully created environment is not production or release approval.

### Hold / recovery and handoff
Block affected setup on unapproved packages, unknown credentials/permissions, unsupported Intel images or unauthorised real data. Record failures and approved changes; destroy or roll back only under an explicitly authorised environment policy, preserving evidence and avoiding unrelated databases. Publish compatible Platform/Infra revisions to the canonical register; no connection or external action is performed now.

## Planning completion still required

Before execution, finalise exact design versions, accountable humans, dependencies, approved tools/packages, evidence location, recovery, implementation/test instructions and acceptance within the canonical Tech PMO. The Founder must approve the completed Tech PMO before development. This pack does not authorise code, installations, data use, cloud resources or release.
