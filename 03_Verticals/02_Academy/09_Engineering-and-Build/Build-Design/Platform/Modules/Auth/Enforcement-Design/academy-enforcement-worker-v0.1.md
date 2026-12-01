---
title: "Academy Access Enforcement Design — Worker authority and external actions"
version: "0.1"
status: draft
---

# Worker authority and external actions

**Working enforcement design.** Controlled authority [[academy-authorization-architecture-v1.6]] and applicable later amendments prevail. Sources: [[academy-integration-worker-delivery-v0.1]]; [[academy-worker-candidates-batch-v0.1]]. Proposed interfaces are not new grants, physical implementation, executed tests or development authority.

## Queue-to-execution sequence
A source owner commits its change and required durable dispatch intent within its own transaction. A worker claims eligible work under its own scoped identity, then re-resolves current source state, relevant user relationship and permission before reading sensitive data or performing a consequential action. An earlier API permit, queue message or parent persona delegation is not blanket authority. Record claim/attempt and factual outcome separately from the original business event.

## Ambiguity and pause
A delivery may repeat, so apply producer/event-specific deduplication and local atomic receipt/effect where appropriate. After a possible external charge or other irreversible effect times out, mark uncertain and reconcile the provider reference before a potentially unsafe retry. A failed notification is not a new invitation, clock reset or payment. A pause stops safely stoppable work in scope and reports already-completed/uncertain effects; restart needs Founder approval under the controlled persona safety rules. Queue, retry, lease and worker identity mechanisms remain open.

## Example boundary probes — unexecuted
Revoke membership while work is queued; duplicate delivery; crash after remote side effect; worker claims after pause; queue outage when routing an actual persona denial. Expected: no stale privilege or duplicate prohibited effect, and uncertainty remains visible for authorised recovery.

**Open:** queue product, retry and lease parameters, worker identity, operational ownership and pause mechanics.
