---
title: "Academy — Infrastructure environments, security and recovery handoff"
version: "0.1"
status: draft
---

# Infrastructure environments, security and recovery handoff

**Existing PMO items advanced:** BD-I01, BD-I02, BD-I03, BD-I04, BD-I05. Sources: [[academy-infra-requirements-batch-v0.1]]; [[academy-quality-requirements-batch-v0.1]]. Controlled authorities and later amendments prevail. This is a working design, not final design approval or implementation authority.

**Design order:** derive detailed infrastructure from approved application/data workloads and nonfunctional requirements; AWS is the cloud direction, not a selection of individual managed services, network topology or availability targets. Separate development, staging and production environments and identities; default deny cross-environment data and privilege. No production learner data should be copied into development simply to troubleshoot.

**Inputs to derive:** application and worker resource needs; PostgreSQL ownership, backup/restore and required availability; protected-object storage and independently authorised access; secret/key lifecycle; human and workload least privilege; network egress and private entry; audit/monitoring with sensitive-data minimisation; provider callback authenticity; recovery and incident ownership. Infra modules and environment directories are logical boundaries within the approved Infra repository, not deployed systems. Define constraints and testable requirements before selecting services or cost/availability guarantees.

**Recovery/deployment:** documented backup restoration must separately restore relevant records, object versions and policy/secret dependencies; a backup existing is not proof of a working restore. Separate infrastructure plans, review, approval and apply, with production authority and rollback/forward strategy to be agreed. Protect audit records and alert on drift or recovery failure; do not equate alerts with staffing. Unexecuted: least privilege, environment isolation, restore plus access checks and compromised credential response. Open: RPO/RTO, regions, deployment approval, budgets and statutory residency/retention.
