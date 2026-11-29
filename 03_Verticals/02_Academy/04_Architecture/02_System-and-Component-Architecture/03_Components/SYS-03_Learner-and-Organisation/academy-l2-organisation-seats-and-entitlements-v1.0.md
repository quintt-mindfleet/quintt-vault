---
title: "Academy Level 2 — Organisation, invitations and entitlement boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-organisation-seats-and-entitlements-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-programme-and-content-architecture-v1.3]]", "[[academy-sys-03-learner-organisation-architecture-v1.0]]", "[[academy-sys-04-programme-entitlements-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-03_Learner-and-Organisation/academy-l2-organisation-seats-and-entitlements-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Organisation, invitations and entitlement boundaries

> **Founder-approved at stated scope (D-473).** Logical responsibilities supplement the approved initial system architecture and named foundations; they do not amend or supersede locked sources or authorise implementation. Open decisions remain open.

## Purpose and source

[[academy-authorization-architecture-v1.2|Authorization]] §§2–5 and [[academy-programme-and-content-architecture-v1.3|Programme and Content]] §2 define the account, seat, credit and programme-entry rules. The initial SYS-03 and SYS-04 documents name responsibilities but need one cross-boundary architecture for reservation, activation, removal and credit. CMP-04/05 own logical organisation relationships; CMP-06/07/08 own programme entitlements, credits and completion gate. A logical owner is not a grant or deployable service.

## Journey and boundaries

| Event | Required logical handling | Boundary |
|---|---|---|
| Organisation setup | Distinguish organisation verification, owner, admins and specifically delegated coordinators. A prospective organisation may explore the free experience; paid organisation actions and invitations require Quintuple verification and applicable payment approval. | Organisation authority is scoped to its own records and never appoints Quintuple faculty or assessors. Sensitive legal/billing changes may require separate authority. Replacement-owner process needs verification and remains open. |
| Buy or allocate | Check authorised organisation request and available programme entitlement/credit. One learner seat can hold AG alone or AG plus FDE; display seat and programme entitlement separately. FDE learner purchase is bundled with AG. | Up to 25 learner seats in a new verified-organisation request follows standard rate direction; above 25 needs custom quote; prior requests are not accumulated. No price or fractional-credit sale is selected. |
| Invite | An owner, admin or appropriately delegated coordinator reserves one available seat and selected entitlements for an eligible email. Reservation expires after seven days; cancellation/expiry releases it. | Reject associated addresses, including expired-but-associated secondaries, and duplicate pending invitations without revealing private account detail. Concurrent reservation and pending-address rules need design. Resend after expiry is a new reservation and checks. |
| Accept and use | Learner accepts through a distinct sponsored account. Establish programme-specific paid activation and one-year validity according to applicable source rules; preview itself does not start paid validity. | Verified free users may view two lessons each of AG/FDE in text and prepared audio without Tutor. Verify all AG programme requirements including formal requirements before FDE study beyond preview; certificate may be pending; no external substitute approved. Verification process and exact activation ordering remain open. |
| Suspend and restore | An authorised owner/admin or Quintuple through controlled support may suspend/restore within scope. Reflect status and next step. | Suspension is not removal and does not itself return credit; the original period does not automatically pause. An authorised exception is separate. |
| Remove a programme | Determine programme-specific completed weighted paid-content band at formal removal: ≤20% full credit, >20–50% half, >50% none. Show programme, band and returned credit. Two halves combine only within the same programme. | Set programme weights before sale. AG removal can leave FDE active and the same seat allocated; remove final entitlement ends the allocation. Reassignment needs valid eligible entitlements/credits; a credit does not itself grant the other programme. Financial value, expiry and accounting remain open. |
| Depart | End sponsored-account access under programme and applicable legal rules, retaining a separately verifiable earned certificate by an independently designed process. | Never transfer B2B records into a B2C or other organisation account. Certificate identity verification and delivery remain open. |

## Cross-system checks

SYS-01 checks actor, current scope and entitlement at each protected action; SYS-10 confirms trusted payment and sends only authorised notices; SYS-07 verifies completion and certificate outcomes independently. A payment event or invitation is not assessment completion or faculty qualification. Candidate tests, not executed: boundary 20%, just above 20%, 50%, above 50%; AG removal with FDE retained; last entitlement removal; expired invite/resend; invalid email across accounts; no credit on suspension; FDE preview versus post-preview and certificate-pending AG completion. No commercial term, legal determination, production integration or access is selected.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 logical architecture from the named Level 1 sources; checks are proposals, not results. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-473); open decisions and unexecuted checks remain. |
