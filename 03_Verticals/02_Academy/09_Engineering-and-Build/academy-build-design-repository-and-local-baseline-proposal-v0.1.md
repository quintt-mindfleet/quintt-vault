---
title: "Academy — Repository and Local Baseline Discussion"
version: "0.1"
status: draft
---

# Repository and local baseline discussion

**Discussion record, not completed build design or permission to create resources.** The Founder confirmed two repositories: **Platform** and **Infra**, in the local `Quint-Academy` umbrella; the existing vault remains separate. GitHub ownership and exact remote repository names are not yet confirmed. Do not modify old MVP repositories without separate authority.

The Founder approved `apps`, `modules`, `packages`, `database`, `tests`, `tooling`, `docs` and workflow groupings for Platform, and environment, infrastructure module, policy, test and documentation groupings for Infra. Approved Platform modules include auth, persona, curriculum, learning, organisations, entitlements, payments, assessment, qualifications, communications, governance and support. These are logical boundaries, not separate services or permissions by themselves. Quintuple AI personas belong inside Platform with clear isolation and reuse interfaces; the Founder did not approve a separate persona repository. Platform and persona capabilities should be designed for reuse, with Academy-specific rules/configuration distinct where practical; future Campus and MindFleet requirements must still be assessed.

The Founder approved an integrated modular platform initially, with one PostgreSQL database and logical ownership with restricted cross-module access. Curriculum content is stored in the database, not code; reviewed versions are published. Amazon S3 is the cloud direction for appropriate files. Whether and how to use pgvector, embeddings, indexing and models remains under discussion; accessibility to protected content is governed separately. Detailed design of files, content, versioning, security, interfaces and infrastructure is not yet approved.

Reported local setup: `/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/Quint-Academy` is the intended umbrella (path spelling as supplied, unverified); a 2019 Intel MacBook Pro with 16 GB memory, approximately 213 GB free at screenshot time, macOS Tahoe 26.5.2; OrbStack, PostgreSQL, pgAdmin 4, 1Password, Git, VS Code and OpenCode are installed according to the Founder. AWS is available. The Founder intends OrbStack for local services and pgAdmin for inspection. Versions, access, connection, resource needs and compatibility are not yet verified; do not alter an existing database. Use synthetic development data subject to approved design.

The later [[academy-infrastructure-local-and-epic-planning-baseline-v0.1|infrastructure, local setup and epic planning baseline]] records the Founder-approved planning approach and primary candidates, including founder-only epic validation before public release. Actual setup, exact versions, final provider choices and deployment remain separate.

Follow [[academy-tech-pmo-executive-dashboard-v0.1|Tech PMO dashboard]] and [[academy-tech-pmo-authoring-and-delivery-register-v0.1|register]] for current status. Build design and PMO authoring proceed in parallel; infrastructure choices follow build requirements. Plan complete scope and dependencies before development. The completed Tech PMO needs Founder approval before development; changes to approved decisions or sequence follow the agreed ADR process. No live systems, credentials, test execution, releases, repositories or local folders are created by this record.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Recorded approved repository/module foundations and the reported local setup. | Discussion record; versions and setup remain unverified and development authority is separate. |
| Infrastructure planning route | Linked the later local and AWS planning baseline and founder-validation epics. | Founder approved the planning baseline; setup, development and release remain separate. |
