---
title: "Academy Build Design — Background execution and queue decision preparation"
version: "0.1"
status: draft
---

# Background execution and queue decision preparation

> **Decision-preparation draft, not an approved stack, package selection or development authority.** Applies [[academy-record-integrity-design-packs-approval-v1.0|D-563]] at its stated scope. Previously approved Academy requirements and later controlled amendments remain authoritative.

## Decision to make

Workers are an approved folder grouping, not proof of an independently deployed service. Compare **PostgreSQL-backed work/dispatch coordination** with a **managed queue** after workload, durability, operation cost and AWS design requirements are known. A DB-backed approach may reduce components but needs careful polling, locking, load isolation and recovery; a managed queue adds an external boundary, provisioning and duplicate-delivery semantics. No queue product, worker library or deployment topology is selected.

Required behaviours regardless of choice:

1. Work is scoped to an authorised task and independently checked at actual access/action time; worker credentials cannot bypass protected policy.
2. Local state and a permitted dispatch intent may be transactionally recorded together; the intent is not proof of remote email, charge or S3/model effect.
3. Define worker claim/lease, concurrency and recovery. A remote timeout can be uncertain; verify before a potentially non-idempotent retry. Correlation is not idempotency.
4. Invitation acceptance/expiry competes safely; delayed mail never silently restarts the 168-hour clock. Related repeated persona denials retain individual events and the Founder-review path.
5. Safety pause stops safely stoppable work, records completed/unstoppable effects honestly and restart needs Founder approval under existing rules.

Before choosing capacity and technology, document peak task types, expected throughput and retention as unknowns, scheduling precision, latency expectations, allowed retries, isolation, cost and supervision. Test crash-before/after effect, duplicate messages, lease expiry, partial outage and permission revocation using synthetic data after test authorisation. No measured performance or executed test is claimed.
