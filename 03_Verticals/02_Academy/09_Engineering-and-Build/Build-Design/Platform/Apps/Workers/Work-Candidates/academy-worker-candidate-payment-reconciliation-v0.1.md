---
title: "Academy Background Work Candidate — Payment observation and reconciliation"
version: "0.1"
status: draft
---

# Payment observation and reconciliation

**Logical functional owner(s):** Payments / authorised finance. Sources: [[academy-application-operations-payment-v0.1]]; [[academy-transaction-payment-reconcile-v0.1]]; [[academy-application-operations-batch-approval-v1.0|D-582]] approves selected application operations at working scope only. Prior controlled decisions and [[academy-build-workers-dispatch-recovery-v0.1|worker boundary design]] prevail.

**Work intent:** Process verified provider observations or prepare a reconciliation case where a remote outcome cannot be confirmed. The provider and financial policy are not selected.

**Minimum inputs and current checks:** order/attempt reference, provider transaction/event evidence, source authenticity/association and current local state; authorised worker identity and finance scope. Sensitive provider payloads and credentials must not enter routine notices or broad traces.

**Safe result and evidence:** record verified, unverified, conflicting or unknown facts distinctly; invoke the Entitlements owner only when verified evidence and applicable eligibility permit. Record source and actual local outcome, not a claim that the remote call and database committed atomically.

**Failure and retry:** duplicate/out-of-order observations must not create duplicate fulfilment. After a timeout where charging may have happened, reconcile against the trusted provider or authorised reviewer before potentially non-idempotent retry; do not charge again just because activation is pending. Contradictory evidence goes to an approved human exception.

**Unexecuted review:** forged event, duplicate delivery, provider success/local failure, timeout and revoked operator authority. Open: provider event IDs, lookup and idempotency terms, retry policy and human financial authority.

## Planning boundary

This is a logical work candidate, not a scheduled job, queue or worker implementation, chosen provider, physical schema or new authority. Decide workload, identity, current permissions, failure handling, evidence, retention and test plan before the completed Tech PMO receives Founder approval. Candidate checks are unexecuted; no development or release is authorised.
