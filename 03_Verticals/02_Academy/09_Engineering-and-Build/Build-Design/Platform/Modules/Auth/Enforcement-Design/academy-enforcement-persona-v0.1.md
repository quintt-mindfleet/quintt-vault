---
title: "Academy Access Enforcement Design — Persona tool handoffs and denial review"
version: "0.1"
status: draft
---

# Persona tool handoffs and denial review

**Working enforcement design.** Controlled authority [[academy-authorization-architecture-v1.6]] and applicable later amendments prevail. Sources: [[academy-persona-foundation-architecture-v1.0]]; [[academy-persona-denial-review-lifecycle-v1.0]]. Proposed interfaces are not new grants, physical implementation, executed tests or development authority.

## Handoff contract
The initiating human, persona, bounded purpose, account/scope, target tool/source and proposed action are distinct inputs. A lead can coordinate a permitted subtask but cannot transfer its own or the user's full privileges. The receiving actor, each source/tool access and eventual release to the user require independent current checks and minimum necessary data. A model output or retrieved instruction cannot override policy. Pris or another persona may participate only when independently authorised; QUINT is not a human approver.

## Denial path
Every actual denied persona request remains denied and produces an individually attributable denial event. Route via Nex to Founder for a request-specific decision; related retries may be grouped for presentation but each event remains, and unrelated requests remain separate. Missing context and technical failure are distinct from actual denial, but classification must not hide a true denial. If user withdraws, stop underlying action as required and retain required denial review. A Founder decision is not automatic execution or an override of privacy, consent or other mandatory controls; recheck before separately authorised action.

## Example boundary probes — unexecuted
Delegated specialist requests broader scope; repeated related denials; unrelated denials; routing unavailable; non-Founder Super Admin tries Founder-only review; consent revoked after Founder decision. Open: classification, queue reliability/capacity, retention, provider and escalation operations.
