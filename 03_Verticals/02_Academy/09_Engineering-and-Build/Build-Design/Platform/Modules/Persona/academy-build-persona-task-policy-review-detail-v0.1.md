---
title: "Academy Detailed Build Design — 6. Persona task, handoff and denial-review operation"
version: "0.1"
status: draft
---

# 6. Persona task, handoff and denial-review operation

> **Working detailed design, not implementation authority.** Source requirements and controlled decisions take precedence. Candidate records, operations and checks are not final physical schema, approved technical protocols or executed tests; genuine open choices remain open.

**Source inputs:** [[academy-persona-workforce-coordination-detailed-specification-v1.4]], [[academy-persona-foundation-architecture-v1.0]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0]], [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0]].

### Task contracts and intended flow
Candidate task record: request reference, authenticated human context, persona identity/version, purpose, resource scope, consent/relationship references as applicable, bounded action, authorisation/trace references, result state and correlation. The lead/specialist concepts do not require a separate AI or service each. Model identity is not an actor credential. One task may contain multiple authorised subtasks; each recipient, tool and result release needs its own current check.

| Step | Contract and failure behaviour |
|---|---|
| Interpret | Persona converts human intent to a proposed task; ask for missing context rather than infer privilege. No action or role assignment occurs merely from inference. |
| Authorise | Independent policy checks actual requesting user, persona, purpose, resource and operation. Unavailable check blocks affected access. |
| Delegate | An approved lead/function assigns only scope-limited work; a recipient validates authority and receives minimum context. |
| Execute and record | Separate read, prepare and action permissions; consequential action requires any applicable human decision and a recheck. Persist minimised trace; preserve external `uncertain` until reconciled. |
| Return result | Persona accurately distinguishes proposed, pending, confirmed and failed steps and includes relevant evidence/reference where authorised. |
| Handle actual persona denial | Keep denied, retain each individual event, route via Nex to Founder for request-specific decision; no policy, privacy or consent bypass. |

An ordinary user refusal, missing context and a failed policy check are distinct from an actual persona denial. If the request is withdrawn stop work as required while retaining denial review. Pris can join only when independently authorised; do not automatically disclose whole conversations. Test tool escalation, prompt injection, stale approval, duplicated denial, paused execution, privacy leakage and invented success; unexecuted. Model/provider, agent inventory, queue, memory retention, role-recommendation explanation and task state implementation remain open.

## Delivery handoff

Complete operation-to-record, policy, error, test and authorised human trace in the Tech PMO; resolve open choices before the affected approved build step. Apply change control to an approved decision or sequence. No code, environment, test, production data or release is authorised here.
