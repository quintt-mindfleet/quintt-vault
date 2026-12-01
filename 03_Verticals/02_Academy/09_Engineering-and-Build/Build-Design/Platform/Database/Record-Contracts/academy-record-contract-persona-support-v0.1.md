---
title: "Academy Logical Record and Operation Contract — Persona, support and governance facts"
version: "0.1"
status: draft
---

# Persona, support and governance facts

**Items:** BD-M02, BD-M11, BD-M12, BD-F01. Source: [[academy-logical-record-persona-v0.1]], related controlled authorities and later amendments. These are candidate logical data/operation requirements, not physical schema, wire protocol, access grants or development authority. Retention, nullability, field types and exact representations remain open.

## Record families and invariants

| Fact | Minimum logical information | Owner / rule |
|---|---|---|
| Scoped persona task | human, persona, purpose, account/scope, bounded action, decision references and status | Persona; persona identity is distinct from human, service and model. |
| Delegated subtask | parent task, independently authorised recipient, permitted inputs/action and factual result | Lead/recipient; no inherited blanket permissions. |
| Persona denial | unique event, action/resource, context/decision reference and minimal review evidence | Denied action stays blocked; every actual denial routes via Nex to Founder. |
| Founder decision | denial/request reference, decision, human approver/time and scope | Separate from execution; cannot override consent/privacy, recheck before execution. |
| Support case and audit | case scope, authorised handler, approval/exception references, action/outcome; separately protected trace | Support/Governance; learner approval by default and limited existing exceptions; no full-chat copying by default. |

## Operations and recovery

**Execute.** Each recipient and tool independently validates actor, user, purpose, current scope and policy; sensitive result release is checked separately. An ambiguous external effect is uncertain until reconciled. User withdrawal stops underlying work as required but does not erase actual denial review. A trace/routing outage must never turn a denial into a permit; technical indeterminate must not be relabelled to conceal an actual denial.

**Pause and support.** A scoped authorised pause stops safely stoppable work and records completed/uncertain effects; Founder approval is required for restart after review. Support changes go through owning module authority and a human support exception does not confer persona access. Unexecuted: repeated denial, denial route unavailable, unauthorised restart, sensitive access without consent, revoked delegated subtask. Open: queue capacity, retention, incident roles and implementation.
