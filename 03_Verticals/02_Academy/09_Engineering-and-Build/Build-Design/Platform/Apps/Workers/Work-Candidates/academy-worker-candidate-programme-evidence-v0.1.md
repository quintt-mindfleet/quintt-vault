---
title: "Academy Background Work Candidate — Programme evidence and clock reconciliation"
version: "0.1"
status: draft
---

# Programme evidence and clock reconciliation

**Logical functional owner(s):** Entitlements / Assessment / Learning. Sources: [[academy-application-operations-programme-v0.1]]; [[academy-transaction-programme-start-v0.1]]; [[academy-application-operations-batch-approval-v1.0|D-582]] approves selected application operations at working scope only. Prior controlled decisions and [[academy-build-workers-dispatch-recovery-v0.1|worker boundary design]] prevail.

**Work intent:** Reconcile missing or conflicting source evidence for an existing programme entitlement; a worker must not manufacture an enrolment or deliberately start a programme for a learner.

**Minimum inputs and current checks:** learner/account and programme route, attributable verified purchase, valid sponsored acceptance, full AG completion or deliberate eligible initiation as applicable; current scoped authority and source version. Certificate and verified completion are distinct.

**Safe result and evidence:** preserve separate programme clocks: direct AG purchase, sponsored prepaid AG acceptance, bundled FDE deliberate eligible start after verified full AG completion, and paid FQP deliberate eligible start. Record source association or a factual pending/conflict for authorised review; do not restart an already evidenced year.

**Failure and retry:** if the source is unavailable or disputed, leave affected eligibility pending and never substitute a permissive completion gate. Repeated evidence delivery must not create a second clock. Corrections to erroneous time or completion require later-approved authority and attributable history.

**Unexecuted review:** duplicate source, AG completion confirmed with certificate pending, missing completion source, conflicting source time and leap anniversary. Open: source freshness, correction process, trusted time and complimentary FQP timing.

## Planning boundary

This is a logical work candidate, not a scheduled job, queue or worker implementation, chosen provider, physical schema or new authority. Decide workload, identity, current permissions, failure handling, evidence, retention and test plan before the completed Tech PMO receives Founder approval. Candidate checks are unexecuted; no development or release is authorised.
