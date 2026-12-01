---
title: "Academy — Worker dispatch and external effects"
version: "0.1"
status: draft
---

# Worker dispatch and external effects

**Existing PMO items advanced:** BD-APP03. Sources: [[academy-build-workers-dispatch-recovery-v0.1]]; [[academy-worker-candidates-batch-v0.1]]. Controlled authorities and later amendments prevail. This is a working design, not final design approval or implementation authority.

**Lifecycle:** an owning module commits a domain change and durable dispatch intent together where needed; a worker claims eligible work using a lease or equivalent guarded mechanism, authenticates as its own scoped principal and rechecks current policy and source state. Record attempt, lease, outcome and correlation separately from the business fact. Multiple deliveries are possible; consumers deduplicate durable event identity within the relevant scope.

**External effects:** classify work as safe to retry, requiring reconciliation, or human review. For payment provider or other irreversible effects, a lost response becomes `uncertain`; check the provider using the operation reference before another request. A message send cannot reset an invitation clock or create an entitlement. Transient failures can retry under a later-approved schedule; permanent or repeatedly failing work is visible for scoped review. Dead-letter placement is not success and cannot drop required persona denials.

**Safety:** pause checks happen before claim and before consequential execution where possible; in-flight work reports its actual result. Never give workers a blanket owner/superuser bypass to make queues work. Unexecuted: two claims, crash after provider effect, stale role at execution, duplicate event, pause midflight and queue outage. Open: queue product, retry limits, lease duration and operational owner.
