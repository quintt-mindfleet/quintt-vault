---
title: "Academy Technical Options — Identity provider and policy enforcement"
version: "0.1"
status: draft
---

# Identity provider and policy enforcement

**Decision-preparation draft** for DT-03, DT-04, DT-05; expands [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] and [[academy-tech-dependency-candidate-register-v0.1|candidate dependency register]]. Comparisons are logical trade-offs, not verified vendor claims or selected products. Existing approved decisions and locked ADRs prevail.

| Option | Potential benefit | Cost or risk to evaluate |
|---|---|---|
| Managed identity provider plus independent application/data policy | Outsources parts of sign-in and account recovery while keeping business authority in the platform. | Verify location, retention, terms, portability, lifecycle and outage behaviour; identity claims are not blanket permissions. |
| Self-operated identity service plus independent policy | More control of hosting and integration. | Recovery, credential security, updates, incidents and capacity become the operator’s responsibility. |
| Provider-supplied identity and coarse roles plus local fine-grained policy | May reduce duplicated authentication setup. | Prevent role claims from bypassing current context, relationship, scope or database enforcement. |

**Provisional evaluation direction:** evaluate a supported identity solution separately from the Academy authority model. Derive trusted context server-side; approved role templates apply on authorised assignment. Reporting does not transfer private communications or full manager rights; persona role recommendations require authorised human confirmation.

**Evidence before choosing:** recovery and break-glass threat model, multi-context/session revocation, account lifecycle, data location and processor terms, integration with direct DB/worker/object checks, access logging minimisation and negative tests. Actual provider and policy engine are unselected.

**Dependencies / hold:** resolve delegation and identity decisions; recheck authority at delayed action. Unavailable policy or unknown trusted context cannot be treated as a protected-action allow.

## Approval boundary

Before selection, record the actual option versions, supported environments, evidence/date, trade-offs, costs, security/privacy, deciding authority, affected sources and controlled ADR or amendment as applicable. This brief authorises no installation, data use, development, testing, infrastructure or release.
