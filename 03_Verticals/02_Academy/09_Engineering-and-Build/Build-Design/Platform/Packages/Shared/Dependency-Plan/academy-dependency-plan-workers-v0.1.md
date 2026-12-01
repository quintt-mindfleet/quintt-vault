---
title: "Academy Dependency Plan — Workers, event delivery and scheduling"
version: "0.1"
status: draft
---

# Workers, event delivery and scheduling

**Decision preparation only.** [[academy-technical-options-batch-v0.1|Existing options]], [[academy-tech-dependency-candidate-register-v0.1|candidate metadata]], [[academy-retrieval-design-batch-v0.1|retrieval design]] and controlled requirements apply. Recommendations are comparison baselines, not approved technology, a version pin, a deployment, an installed dependency or authorisation to develop. No product tests or benchmarks have run. Verify compatibility, current support, security, legal terms and actual operating cost before selection.

## Recommendation for evaluation
Evaluate a **database-backed transactional intent/outbox plus separately running worker** as an initial candidate for effects that originate in a local PostgreSQL transaction. Compare it to a managed queue fed from a durable local outbox when operational workload, cost and recovery needs are known. Do not use in-process-only tasks for business-critical work without proof that restart and failure semantics meet the need. This is a logical worker in `apps/workers`, not a requirement for a separate service or deployment now.

## Interfaces and state
The owner commits the business mutation and durable intent in the same local transaction, with a stable opaque identity, owner, purpose, scope, source version and minimal references. A dispatcher claims work with bounded lease and renewal, performs a fresh authority/source-state check, and records attempts separately from business facts. For an external effect, provider acceptance, confirmed completion and unknown outcome are distinct. A claim or lease is not proof of exactly-once delivery: worker crash after a remote acceptance requires reconciliation, not blind replay. Provider idempotency and its lifetime must be verified before reliance.

The owner controls changes and duplicate identity; ordered correction or cancellation must not resurrect a superseded action. Exhausted retries go to an authorised operational queue rather than silently disappearing. Invitation validity starts at Academy issue/queue, not delivery; delayed or failed delivery cannot reset it. Persona denials require per-event attribution and Nex-to-Founder review; no retry may execute a denied request.

**Compare:** transaction atomicity, lease/recovery behaviour, delayed work, observability, load, local Intel support, provider integration, permissions, operational skill, cost and data retention. **Unexecuted:** crash before/after provider acceptance, duplicate and out-of-order events, revoked recipient during delay, lost lease and simultaneous consumers. Exact queue product, schedules, retry intervals and staffing remain open.
