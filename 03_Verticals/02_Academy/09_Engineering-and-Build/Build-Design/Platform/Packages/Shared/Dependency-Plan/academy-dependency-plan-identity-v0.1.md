---
title: "Academy Dependency Plan — Identity, policy and secrets dependencies"
version: "0.1"
status: draft
---

# Identity, policy and secrets dependencies

**Decision preparation only.** [[academy-technical-options-batch-v0.1|Existing options]], [[academy-tech-dependency-candidate-register-v0.1|candidate metadata]], [[academy-retrieval-design-batch-v0.1|retrieval design]] and controlled requirements apply. Recommendations are comparison baselines, not approved technology, a version pin, a deployment, an installed dependency or authorisation to develop. No product tests or benchmarks have run. Verify compatibility, current support, security, legal terms and actual operating cost before selection.

## Recommendation for evaluation
Evaluate supported managed identity against a self-operated alternative, but **keep Academy's contextual authorisation independent of sign-in provider roles**. Authentication confirms an identity; current policy, relationship, organisation, resource, purpose, role assignment and entitlement determine authority. A reporting line does not expose private manager communications, and persona role recommendations need authorised human confirmation. No provider or policy engine is selected.

| Capability | Candidate dependency and required evidence | Hold |
|---|---|---|
| Account and recovery | Provider or self-managed authentication; prove verification, active/secondary address and recovery rules, session revocation, service outages and safe anti-enumeration. | Provider evidence, user-facing recovery policy and unresolved edge cases. |
| Policy evaluation | Server-trusted context and independently enforced API, DB, file, tool and worker checks; compare direct code/SQL with policy engine where justified. | Determine enforcement and actor context, including fail-closed behaviour and audit privacy. |
| Local secrets | Secret reference mechanism and separate non-production identities; no secret values in repository or fixtures. | Local tools, least privilege, rotation and recovery process. Do not assume 1Password integration has been configured. |
| Deployment credentials | Scoped automation and environment separation; prefer time-bounded credentials where supported and reviewed. | Deployment identity, ownership and secret service decided during infrastructure design. |
| Provider due diligence | Data and credential location, contract/subprocessor terms, support, export, MFA/recovery and breach operations. | Verify applicable India learner-data direction and qualified legal/privacy review; no claim of legal compliance. |

**Unexecuted:** revoked session accessing a queued job; manager attempting private communication; pool session retaining previous organisation; missing policy data; stolen signed link. Recovery of an inaccessible account never bypasses locked proof requirements.
