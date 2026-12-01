---
title: "Academy Application Operation Candidates — Identity and context operations"
version: "0.1"
status: draft
---

# Identity and context operations

**Logical owner(s):** Auth / Organisations. Sources: [[academy-logical-record-identity-v0.1]]; [[academy-handoff-context-policy-v0.1]]; [[academy-logical-record-models-batch-approval-v1.0|D-581]] approves record models at working scope. Controlled source decisions and prior contract packs prevail.

| Candidate operation | Request facts (not a wire schema) | Trusted owner checks | Factual outcome / evidence | Important boundary |
|---|---|---|---|---|
| Resolve working context | Verified session/actor from trusted server context; requested account/organisation selection is an untrusted hint. | Current relationship, policy, role-template version, scope and applicable restrictions from their owners. | Return only contexts and permitted next actions the actor may see; distinguish missing context, denial and unavailable checks without disclosing other accounts. | A browser or persona claim is not authority; reporting does not expose manager-private information. |
| Request role assignment | Subject, requested approved template and desired scope; requester identity comes from trusted context. | Human delegator authority, approved template/version, target relationship and allowed scope. | Record authorised assignment with attributable source and standard template policies, or refuse/seek clarification under applicable rules. | A persona recommendation is not an assignment; exact delegation matrix and human workflow remain open. |
| Evaluate protected action | Actor context, requested action/resource and purpose; no client-supplied permission is trusted. | Current policy, relationship, skill, scope and any applicable consent/resource restrictions. | Return a minimised permit, deny, needs-context or unavailable result; enforce at the actual resource boundary. | A permit is specific to context/action; recheck delayed work and independently enforce DB, files and tools. |
| Request account recovery | Claimed account/address and requested recovery path; no account existence is assumed. | Approved primary/secondary verification rules, eligible recovery evidence and applicable organisation conditions. | Provide privacy-safe recovery guidance or a factual pending outcome; do not bypass identity proof. | Exact proof, expiration edge, provider and active/only-address withdrawal remain open. |

**Design boundary:** This is a logical application operation catalogue, not approved endpoint paths, HTTP verbs, field types, database schema or an access grant. Actor, resource, purpose and current policy must be independently enforced. Exact protocol, errors, operation ownership, idempotency, retention and evidence are open. Examples are unexecuted; no development, real data access or release is authorised.
