---
title: "Academy Build Design — Workers, dispatch and recovery"
version: "0.1"
status: draft
---

# Workers, dispatch and recovery

> **Working draft, not approved design or implementation.** This expands the D-557 working-design cohort and prior approved requirements. It does not authorise code, services, database changes, test execution, production data or release. All candidate tests are unexecuted.

## Purpose and boundaries

Workers are an app grouping for delayed or asynchronous operations, not a requirement to create a service for every activity. An authorised foreground operation can persist a local effect and a dispatch intent in the same transaction where appropriate; a worker later processes only the permitted purpose and minimum payload. A durable intent is not proof of queue delivery, remote payment, email, model output or file operation. Modules retain business ownership and workers cannot use broad credentials as a substitute for per-task authorisation.

## Candidate responsibilities and handoffs

| Work | Starts from | Recheck / outcome |
|---|---|---|
| Communication dispatch | Approved business event + permitted dispatch intent | Current destination and privacy rules; report accepted, delivered, failed or unknown only when supported by evidence; delivery cannot reset invitation validity. |
| Payment reconciliation | Pending or uncertain payment reference | Verify provider evidence; idempotently reconcile local state; no second payment merely for activation delay. |
| Invitation expiry | Eligible issued invitation + trusted time | At/after exact 168-hour boundary expire via guarded transition; compete safely with acceptance/cancellation and release a reservation at most once. |
| Persona task handoff | Scoped request and intended bounded recipient | Independently check persona/tool, purpose and authority before data access and action; preserve actual denied persona events for Nex → Founder review. |
| Content indexing if selected | Approved published source/version and policy | No unauthorised source, stale version or indexing result used as a permission grant; fallback remains undecided. |
| Safety pause/recovery | Authorised scoped control | Stop safely stoppable work, mark unknown/unstoppable effects accurately; Founder approves restart under existing rules. |

## Reliability pattern

Recommend persisted work reference, scope, actor/purpose, payload reference, idempotency identity, attempt and state, failure classification and evidence reference—candidate concepts, not a final schema. A worker claims work safely, rechecks time-sensitive authority, makes a scoped attempt, records verified outcome, and retries only under an approved bounded policy. A timeout after a remote attempt becomes uncertain; reconcile before a non-idempotent repeat. Competing workers, stale leases, duplicate callbacks and crash-after-effect require explicit handling. A dead-letter or retry budget does not by itself constitute Founder denial review. Backpressure, alerting, manual recovery, retention and operational ownership need design.

Candidate tests: duplicate work/lease, worker crash before/after external success, missing permission or trace, invitation acceptance/expiry race, pause during work, and failed indexing. Not executed. Queue technology, retry intervals, service topology and worker credentials are not selected.
