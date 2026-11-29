---
title: "Academy — A11 Persona Handoff and Denial — Selected Exception Trace"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-persona-handoff-denial-exception-trace-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-persona-workforce-coordination-detailed-specification-v1.0]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.8]]", "[[academy-cross-system-service-contracts-v1.1]]", "[[academy-a11-fresh-baseline-journey-and-boundary-review-v1.0]]", "[[academy-fresh-build-legacy-applicability-decision-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-persona-handoff-denial-exception-trace-v1.0.md"
tags: [academy, a11, fresh-build, source-trace, locked]
---

# Academy — A11 Persona Handoff and Denial — Selected Exception Trace

> **Founder-approved selected current-source authoring review (D-441); not an amendment or evidence of operation.** References identify existing approved logical requirements, not implemented controls. Scenarios are candidate checks, **not executed tests**. This is not an exhaustive source audit or independent legal, privacy or security review. D-435 treats old Academy legacy as historical by default; applicable non-legacy canon and approved fresh requirements remain. Build, live use and release require separate authority.

## Selected source and scope

JF-07 is traced against [[academy-persona-workforce-coordination-detailed-specification-v1.0|Persona Coordination v1.0]] (PW), [[academy-support-governance-trace-safety-detailed-specification-v1.8|Support and Safety v1.8]] (SG), and [[academy-cross-system-service-contracts-v1.1|Service Contracts v1.1]] (SC). Nex, Orbi and other personas here are approved design roles, not live agents or grants.

| ID / selected exception | Source-backed boundary | Draft synthetic check / authoring follow-up |
|---|---|---|
| PDR-01 — independent recipient | PW-05/06/11, SG-03/27, SC-09/18: independently authorise each recipient, read and action; disclose handoff, share minimum context, obtain learner approval where required. | Sender allowed but recipient not allowed: no privilege transfer; an actual denied persona request follows denial review. Define honest failure and independently authorised fallback. |
| PDR-02 — denial versus outage | PW-07/14, SG-06/10, SC-19: every actual denied persona request remains denied for Founder review via Nex; an unavailable required check blocks affected work without pretending a denial occurred. | Compare one actual denial and one policy-check outage: preserve the first review obligation and block both affected actions. Define safe capture/recovery rather than promise queue durability. |
| PDR-03 — retries and urgency | PW-07/19, SG-22/30/36, SC-19: related retries may group while retaining individual events; unrelated requests remain distinct; urgency guides priority, not exclusion or approval. | Repeated related attempts plus unrelated urgent request remain individually attributable. Define grouping criteria, fairness, authorised access and backlog escalation. |
| PDR-04 — later Founder decision | PW-08/09, SG-07/29/31/32, SC-10/19: decision is attributable and request-specific; approval never bypasses fresh privacy, consent, organisation, context and execution checks. | Request withdrawn before approval: stop underlying work, retain the required denial-review obligation; no auto-replay. More-information request is not approval. |
| PDR-05 — unavailable assistance | PW-10/18/20, SG-28/38–40: explain unsuccessful handoff and real support availability, offer an appropriate available human route, do not invent an answer or claim a person is handling it. | Founder unavailable during urgent request: denial stays denied; use only authorised support route if available. Specify capacity and safe communication without promising immediate service. |

**Finding:** Existing approved logical rows cover the principal direction; concrete event reliability, urgency and recovery remain unimplemented and need evidence. Persona Coordination's inherited-ADR language and stale AI Teaching trace link are included in the separate controlled-correction batch.

## Next action

Trace remaining current-source clauses and cross-system exceptions; propose controlled changes only when required. Do not infer final A11 closure or A12, implementation or release approval from this selected review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted a selected fresh-baseline exception trace with candidate scenarios and open authoring dependencies. |
| v1.0 | 2026-11-23 | Founder approved this selected review at its stated scope (D-441); unresolved work and unexecuted checks remain. |
