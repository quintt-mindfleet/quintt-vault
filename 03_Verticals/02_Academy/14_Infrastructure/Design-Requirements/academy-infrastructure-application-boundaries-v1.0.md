---
title: "Academy — Application boundaries and deployment shape"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-infrastructure-application-boundaries-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-application-boundaries-v1.0.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Application boundaries and deployment shape

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-system-and-component-architecture-v1.1]]; [[academy-cross-system-service-contracts-v1.2]]; [[academy-build-design-discussion-v0.1]].

| Boundary | Minimum responsibilities / information flow | Failure / authority |
|---|---|---|
| Client → application | Client supplies a request and evidence of authentication; application derives authorised current account/context through trusted mechanism. | Client-supplied organisation, persona, role or payment-success flag alone is never authority. |
| Application → policy/data | Evaluate actor, action, purpose and resource; independently enforce applicable PostgreSQL policy for protected rows. | Unavailable required check denies affected interaction; DB owner/admin and pooled contexts need separate control. |
| Application → file/tool/provider | Independently check current resource/action permission and minimise data before a file, persona handoff or external service call. | A DB read or persona charter does not authorise a file/tool/model; unapproved provider fallback is blocked. |
| Assessment and safety | Protected assessment, trace, denial and pause paths have scoped authority; human decides formal outcome. | A model, worker or general admin role cannot issue human outcomes or approve its own denial. |

**Design choice:** modular application versus multiple deployable services is open. Document which components run together, failure/pausing blast radius, deployment units and each independently enforced trust boundary before selecting. **Candidate checks:** bypass UI to read another account; file without entitlement; persona self-grant; trace unavailable; pause one persona. All unexecuted.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
