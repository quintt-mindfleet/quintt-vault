---
title: "Academy Tech PMO Task Pack — 02 — Identity, role and independent enforcement"
version: "0.1"
status: draft
---

# 02 — Identity, role and independent enforcement

> **Planning draft, not permission to start work.** Expands DT-03, DT-04 in the [[academy-tech-pmo-restart-phase-plan|controlling Restart Phase Plan]]. The Founder approved [[academy-task-verification-planning-batch-approval-v1.0|D-565]] at working scope only. Current phase/task status and evidence are recorded only in the [[academy-tech-pmo-restart-status-and-log|Restart Status and Log]]. The Arena 2 repository audit was reconciled at Gate B0; current task status/evidence is in the [[academy-tech-pmo-restart-status-and-log|sole status ledger]]. Candidate acceptance checks in this pack are criteria, not claims that work/tests passed or permission to dispatch.

**Sources:** [[academy-build-contract-identity-role-context]], [[academy-build-postgres-ownership-enforcement]], [[academy-candidate-execution-tests-identity-context]].

### Work boundaries
- **DT-03 / Platform:** implement the later-approved trusted actor/account context, distinct personal and sponsored relationships, role template/version assignment, allowed delegation and policy contract. Persona recommendations require an authorised human confirmation; reporting lines do not transfer private data or full rights.
- **DT-04 / Platform:** implement applicable policy for protected PostgreSQL data with carefully controlled owner, superuser, BYPASSRLS, migration, worker, pool and administrative paths. Independently enforce the applicable file, API, service and tool boundaries; UI checks and model instructions are not security controls.

### Acceptance evidence after authorisation
For the approved implementation and synthetic fixtures, demonstrate allow/deny/needs-context/unavailable classifications; direct DB and worker isolation, scope reset after connection reuse, current authority at delayed execution, no cross-organisation or B2C/B2B leakage, no manager-private disclosure from reporting, and no persona-only assignment. Record code, schema/policy version, test fixtures, actual results and reviewer in the register.

### Hold / recovery and handoff
Unknown trusted-context construction, unresolved delegation scope, missing required trace, privileged bypass or unavailable authorisation blocks the affected operation. Do not work around a failed policy by disabling it. Changes to approved design or sequence follow ADR control; restore or correct only with approved safe procedure. Provide stable contracts and policy references to organisations, learning, personas and frontend.

## Planning completion still required

Before execution, finalise exact design versions, accountable humans, dependencies, approved tools/packages, evidence location, recovery, implementation/test instructions and acceptance within the canonical Tech PMO. The Founder must approve the completed Tech PMO before development. This pack does not authorise code, installations, data use, cloud resources or release.
