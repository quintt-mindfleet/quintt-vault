---
title: "Academy — Environment separation and data flows"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-infrastructure-environment-separation-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-environment-separation-v1.0.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Environment separation and data flows

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-infrastructure-operations-detailed-specification-v1.1]] IO-01/03/07/14; [[academy-governance-ethics-privacy-security-requirements-v0.3]].

| Environment | Intended boundary | Permitted data and access |
|---|---|---|
| Local | Individually scoped development/testing, fresh local PostgreSQL as direction. | Synthetic fixtures by default. No real learner, payment, answer or private chat data without separate authority. No connection to live providers assumed. |
| Preproduction / test | Candidate integration and operational rehearsal, isolated from production identities and actions. | Synthetic data preferred; a real-data use needs separate scope, legal/privacy review and approval. Separate credentials and environment-specific destinations. |
| Production | Learner-facing operation only after explicit release authority and relevant evidence. | India target applies to learner-data storage and AI processing; production services, region and operator roles remain open. |

No automatic copying of production to lower environments. Backups, logs, analytics and external subprocessors are data flows in their own right. Specify access, provenance, encryption/key control, data retention, environment lifecycle and destroy/recreate safeguards before setup. Actual network/account strategy is open; directory names do not establish isolation.

**Candidate checks:** production credentials fail in test; fictional fixtures cannot send real emails/charges; no learner records in developer exports; unknown or cross-environment context is denied. No environment exists by virtue of this document.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
