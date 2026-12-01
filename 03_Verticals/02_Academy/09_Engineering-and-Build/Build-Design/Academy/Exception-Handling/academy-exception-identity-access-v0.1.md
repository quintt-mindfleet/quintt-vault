---
title: "Academy Exception Handling — Identity and access exceptions"
version: "0.1"
status: draft
---

# Identity and access exceptions

**Selected operational design, not a live process.** Sources: [[academy-handoff-context-policy-v0.1]]; [[academy-lifecycle-identity-context-v0.1]]; [[academy-cross-domain-handoff-details-approval-v1.0|D-574]] approves selected handoff details at working scope only. Existing controlled policies prevail.

| Trigger | Safe immediate treatment | Information to affected people | Ownership and evidence / open work |
|---|---|---|---|
| Identity cannot be verified | Do not perform the protected action; distinguish sign-in or verification trouble from a proven denial when known. | Individual sees a safe recovery route without disclosing whether another account exists. | Identity function retains minimal authentication/recovery evidence; account-recovery mechanism and identity proof remain open. |
| Organisation context missing or ambiguous | Require an eligible context or authorised clarification; do not infer membership from a user-entered label. | Affected person receives a context/permission explanation limited to what they may know. | Auth and organisation owners resolve source relationship; no private data from another organisation is revealed. |
| Authority revoked during queued work | Recheck current authority before protected execution and stop the affected operation. | Affected user or authorised operator sees that work did not proceed, subject to privacy. | Record source/time and decision. If a persona request is actually denied, preserve each denial and route via Nex to Founder. |
| Policy service or trusted context unavailable | Fail the affected protected action safely; do not record an unavailable check as an approval. | Explain unavailability without promising restoration timing. | Operator investigates under approved incident authority; recovery, escalation and retention procedures remain open. |

## Boundaries

These are draft logical treatments, not a promise of response time, a complete incident catalogue, notification templates or permission to access personal data. Role names describe functional ownership, not pre-approved individuals or blanket rights. Final human authority, escalation, retention and user experience require approval; examples remain unexecuted. No development or deployment is authorised.
