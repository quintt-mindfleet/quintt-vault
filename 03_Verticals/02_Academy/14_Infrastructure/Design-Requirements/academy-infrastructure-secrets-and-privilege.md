---
title: "Academy — Secrets, service identities and privileged operations"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior v0.1 revision removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch]]", "[[academy-infrastructure-operations-detailed-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-secrets-and-privilege.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Secrets, service identities and privileged operations

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-infrastructure-operations-detailed-specification]] IO-09/12; [[academy-authorization-architecture]]; [[academy-persona-foundation-architecture]].

## Requirements

- Assign separate human, service, persona and provider identities, with purpose-specific credentials; a model or persona does not itself hold a universal database identity.
- Store secrets only using an approved mechanism; do not place credentials in code, prompts, screenshots, tickets, general trace or git. Rotate, revoke and review access when roles change; actual tools, frequency and owner remain open.
- Separate routine runtime from migration, policy administration, financial actions, assessment decisions and emergency support. For any privileged operation specify actor, purpose, scope, explicit authority, duration, evidence and review. Emergency access must not be a blanket bypass and is not appointed by this file.
- Prevent charter edits, permission self-grants and persona modification/deletion of own audit events. Apply least necessary scope to jobs and storage. Record credential exposure as an incident; avoid publishing the secret when reporting.

**Candidate checks:** runtime credential cannot migrate or read unrelated org data; expired service access denied; revoked operator cannot act; secret scanning catches synthetic test secret without persisting it. Qualified security review and actual deployment role selection remain open; no credential or system is accessed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
