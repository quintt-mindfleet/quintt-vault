---
title: "Academy Auth Detailed Design — Persona identity, denial routing and evidence"
version: "0.1"
status: draft
---

# Persona identity, denial routing and evidence

**Focused working design for BD-M01 / Auth.** Sources: [[academy-persona-foundation-architecture-v1.0]]; [[academy-worker-candidate-denial-review-v0.1]]; [[academy-non-frontend-authoring-workflow-decision-v1.0|D-589]] records the Founder’s authoring direction. [[academy-authorization-architecture-v1.6|Locked Authorization v1.6]] and other applicable controlled authorities prevail.

## Required interaction boundaries
A persona is a distinct AI identity, not the model, service credential, human requester or a human approver. Each access/action and each handoff to a recipient requires independent current authority, purpose and minimal context. Routine permitted replies do not require individual prior human approval; reserved human decisions remain separate.

## Proposed logical sequence
1. Associate each scoped persona request with actor, user, purpose, organisation/account and target; apply current permission independently at every source, file and tool boundary.
2. For every actual denied persona request, keep the action blocked, record a distinct minimised denial event and route it through Nex to Founder for request-specific decision. Related retries may be correlated without losing individual events; an unrelated request remains distinct.
3. Record Founder’s decision separately from any subsequent execution; a decision neither overrides privacy/learner consent nor guarantees successful action. Recheck current context before any separately authorised execution. User withdrawal stops underlying action but preserves required denial review and trace.
4. Protect audit history from ordinary modification; attribute actor, purpose, policy result and factual outcome, minimising data. A trace is not automatic full-conversation retention. Required trace or routing failure must not cause a denied operation to proceed.

## Review criteria and unresolved decisions
Synthetic cases: two related denials, one denied tool access, unavailable review route, non-Founder Super Admin approval attempt and consent revocation before execution. Unexecuted. **Needs decision:** review queue/capacity, notifications, retention, approved trace mechanism, human fallback and technical denial/indeterminate taxonomy.

## Scope and safety

No physical schema, provider, code, repository, policy grant or real data processing is approved by this draft. Candidate checks are unexecuted; Founder approval of the completed Tech PMO remains required before development in a separate chat, and release remains separate.
