---
title: "Academy Platform Ownership Map — Identity and organisations"
version: "0.1"
status: draft
---

# Identity and organisations

**Proposed responsibility map**, not a code tree creation instruction. Sources: [[academy-access-examples-batch-v0.1]]; [[academy-application-operations-identity-v0.1]]; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope only. Approved logical repository structure and controlled decisions prevail.

| Approved location / boundary | Candidate responsibility | Must not infer | Open design or future verification |
|---|---|---|---|
| `modules/auth` | Trusted identity/session context, applicable role-template assignment and policy decision interfaces. | Do not treat a reporting line, a client claim or a persona recommendation as a permission grant. | Exact provider, recovery, delegation matrix, trusted context and enforcement mechanism remain open. |
| `modules/organisations` | Verified organisation, scoped representative/membership, seat and invitation lifecycle. | Do not approve from elapsed review time or leak personal history/private chats to a sponsor. | Issue/queue is the 168-hour anchor; concurrent capacity, acceptance and cancellation require approved design. |
| `packages/contracts` | Expose minimal actor/context and organisation facts through an explicit versioned contract. | A consuming module cannot interpret a relationship identifier as unrestricted authority. | Separate missing-context, deny and unavailable facts without leaking account existence. |
| `database/migrations` | Later hold reviewed schema and enforcement changes owned by their applicable domains. | Folder ownership is not security; pooled, worker, owner/superuser and object paths need independent controls. | No schema, migration library, roles or SQL is selected; all tests unexecuted. |

## Boundary

Locations are logical placements in the proposed Platform repository, not claims that code, services or folders currently exist. A folder is not a security boundary, separate deployment or standalone repository. Exact internal files, contracts, schema, versions, policies and test cases need approval; no development, test execution or data use is authorised.
