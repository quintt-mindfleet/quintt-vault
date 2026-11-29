---
title: "Academy — Network ingress and egress boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-infrastructure-network-ingress-egress-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-network-ingress-egress-v1.0.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Network ingress and egress boundaries

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-infrastructure-operations-detailed-specification-v1.1]] IO-02–04/09/10; [[academy-postgresql-enforcement-policy-design-v1.2]].

| Boundary | Design requirement | Negative path |
|---|---|---|
| Public client → entry | Authenticate appropriate actor, apply independent authorisation to each operation, protect transport and return privacy-safe errors. | An origin, IP, URL or claimed tenant is not an identity or grant. |
| Application → database | Restrict network and service identity to necessary paths; database applies protected-data policies separately. | Direct connection, owner or privileged role must not bypass applicable policy for normal work. |
| Application → storage / model / tool | Independently authorise resource/action, purpose and data; constrain destinations to approved provider/location and applicable credentials. | No implicit cross-region fallback or unrestricted bucket access. |
| Administrative path | Separate privileged scope, authentication, approval, evidence and revocation from routine runtime. | No default break-glass or blanket production access. |

Select network topology, domain, TLS termination, edge protection, routing, service identity and egress controls later with cost and privacy evidence. Avoid reporting infrastructure as running. **Candidate checks:** forged origin/tenant, wrong service, disallowed region, unauthorised object and unavailable policy; no test executed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
