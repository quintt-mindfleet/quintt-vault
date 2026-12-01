---
title: "Academy Background Work Candidate — Invitation expiry and reservation review"
version: "0.1"
status: draft
---

# Invitation expiry and reservation review

**Logical functional owner(s):** Organisations / Entitlements. Sources: [[academy-application-operations-invitation-v0.1]]; [[academy-transaction-invitation-seat-v0.1]]; [[academy-application-operations-batch-approval-v1.0|D-582]] approves selected application operations at working scope only. Prior controlled decisions and [[academy-build-workers-dispatch-recovery-v0.1|worker boundary design]] prevail.

**Work intent:** Identify issued invitations potentially at or beyond their applicable 168-hour boundary and request an authorised domain transition. This is a candidate maintenance task, not an approved schedule or notification rule.

**Minimum inputs and current checks:** invitation and seat/reservation references; evidenced Academy issue/queue time; current state, applicable trusted time and domain policy. An email delivery timestamp is not the validity anchor. Worker execution identity and authority must be checked independently.

**Safe result and evidence:** the domain owner may establish an expired outcome at or after the boundary and release an eligible pending reservation under the approved concurrency design. Record the actual state transition and source time; do not release an already accepted/cancelled reservation twice. Any notice remains a separately authorised communication.

**Failure and retry:** accept/expire/cancel can race; the eventual consistency design must yield one coherent result. A delayed worker must never extend validity or silently create a new invitation. Missing trusted issue/time evidence goes to a controlled pending investigation rather than guessed expiry. Repeating work must not duplicate release.

**Unexecuted review:** expiry exactly at 168 hours, acceptance just before it, delayed worker and duplicate execution. Open: time source, clock boundary implementation, reservation release, human escalation, queue and cadence.

## Planning boundary

This is a logical work candidate, not a scheduled job, queue or worker implementation, chosen provider, physical schema or new authority. Decide workload, identity, current permissions, failure handling, evidence, retention and test plan before the completed Tech PMO receives Founder approval. Candidate checks are unexecuted; no development or release is authorised.
