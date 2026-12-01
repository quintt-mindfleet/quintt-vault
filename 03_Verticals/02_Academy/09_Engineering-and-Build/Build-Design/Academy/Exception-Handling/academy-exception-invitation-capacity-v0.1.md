---
title: "Academy Exception Handling — Invitation, delivery and seat exceptions"
version: "0.1"
status: draft
---

# Invitation, delivery and seat exceptions

**Selected operational design, not a live process.** Sources: [[academy-handoff-invitation-accept-v0.1]]; [[academy-lifecycle-payment-invitation-v0.1]]; [[academy-cross-domain-handoff-details-approval-v1.0|D-574]] approves selected handoff details at working scope only. Existing controlled policies prevail.

| Trigger | Safe immediate treatment | Information to affected people | Ownership and evidence / open work |
|---|---|---|---|
| Invitation arrives after its validity | At or after 168 elapsed hours from Academy issue/queue the invitation cannot be accepted. | Intended recipient receives an expiry/reissue route without exposure of unrelated organisation details. | Organisation owner retains issue/queue evidence; any new invitation requires fresh applicable checks and a new anchor. |
| Provider delivery uncertain or fails | Do not claim delivery or silently reset the existing invitation clock. | Authorised representative can see factual delivery status or uncertainty where appropriate. | Communications records attempts separately from issue/queue; reconcile before unsafe retry. Templates/provider remain open. |
| Two learners contend for last available seat | At most one eligible acceptance may claim the last seat under the eventual atomicity design. | Do not promise a seat until the authoritative acceptance outcome is known. | Organisation/entitlement owners retain capacity and acceptance evidence; losing request receives an appropriate non-success outcome. |
| Organisation verification or payment not established | Hold issuance or acceptance as applicable rather than interpreting pending evidence as approval. | Relevant authorised person sees a safe pending or review state. | Resolve under the existing policy; determine exact checks, escalation and recovery before implementation. |

## Boundaries

These are draft logical treatments, not a promise of response time, a complete incident catalogue, notification templates or permission to access personal data. Role names describe functional ownership, not pre-approved individuals or blanket rights. Final human authority, escalation, retention and user experience require approval; examples remain unexecuted. No development or deployment is authorised.
