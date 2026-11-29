---
title: "Academy — Build, change and deployment safeguards"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-infrastructure-change-and-deployment-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-change-and-deployment-v1.0.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Build, change and deployment safeguards

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-test-and-readiness-gate-plan-v1.1]]; [[academy-observability-operations-batch-v1.1]]; [[academy-infrastructure-operations-detailed-specification-v1.1]].

| Stage | Required design / evidence | Not authorised by this document |
|---|---|---|
| Source change | Identify scoped requirement, version, reviewer, change diff and synthetic checks; protect secrets. | No repository creation, rename or access. |
| Build/test | Reproducible dependencies and commands; targeted and security/isolation/assessment/trace/pause negative checks as applicable. Evidence distinguishes reported vs independently verified. | No install, environment or execution. |
| Deployment candidate | Versioned artifact/config, environment-specific identities, dependency and data-migration plan, safe failure and rollback/forward-repair plan. | No production service or provider selected. |
| Release | Authorised review of actual test results, data location, support, audio QC, operational recovery, incidents and safety; explicit approval for production. | An approval of requirements, build or test alone is not deployment/learner-release authority. |

If required safety tests fail, block affected capability until fixed, retested and approved. Founder approves restart of a paused capability/persona; rollback does not undo irreversible user-facing effects, payments or disclosures. Do not copy real data to lower environments without separately authorised handling. Toolchain, deployment topology, checks, identities and owners are open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
