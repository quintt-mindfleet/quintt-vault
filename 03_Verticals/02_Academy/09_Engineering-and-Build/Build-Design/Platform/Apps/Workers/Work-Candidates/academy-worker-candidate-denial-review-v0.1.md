---
title: "Academy Background Work Candidate — Persona denial review routing"
version: "0.1"
status: draft
---

# Persona denial review routing

**Logical functional owner(s):** Persona / Nex / Founder. Sources: [[academy-application-operations-persona-v0.1]]; [[academy-transaction-persona-denial-v0.1]]; [[academy-application-operations-batch-approval-v1.0|D-582]] approves selected application operations at working scope only. Prior controlled decisions and [[academy-build-workers-dispatch-recovery-v0.1|worker boundary design]] prevail.

**Work intent:** Carry each actual denied persona request to Nex for Founder review with the minimum authorised context. The denied action remains blocked; routine permitted persona replies do not require individual prior approval.

**Minimum inputs and current checks:** distinct denial event/request identity, originating persona and purpose, protected reason, authorised scope and correlation where retries are related. Trace and recipient authority must be independently checked; missing or unavailable checks must not be used to suppress an actual denial.

**Safe result and evidence:** retain each event even if correlated, record routing intent and factual delivery/review status, and associate the Founder’s specific decision separately. No work item or routing confirmation itself approves the request or proves later execution.

**Failure and retry:** trace/routing failure cannot turn the denied request into an allowed action. Recover without losing individual events or duplicating actions; recheck applicable privacy, learner approval, organisation and current permission after any specific Founder approval. If the user withdraws, stop the underlying action while preserving the denial review obligation.

**Unexecuted review:** repeat denial, queue outage, privacy change while pending, user withdrawal and attempted decision by a non-Founder Super Admin. Open: queue, capacity, escalation, delivery evidence and retention.

## Planning boundary

This is a logical work candidate, not a scheduled job, queue or worker implementation, chosen provider, physical schema or new authority. Decide workload, identity, current permissions, failure handling, evidence, retention and test plan before the completed Tech PMO receives Founder approval. Candidate checks are unexecuted; no development or release is authorised.
