---
title: "Academy — A11 Exception Review: Persona Handoffs and Denials"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-exception-review-personas-handoffs-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-persona-denial-review-lifecycle-v1.0]]", "[[academy-orbi-human-support-handoff-lifecycle-v1.0]]", "[[academy-a11-component-flow-authoring-batch-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-exception-review-personas-handoffs-v1.0.md"
tags: [academy, a11, exceptions, source-review, locked]
---

# Academy — A11 Exception Review: Persona Handoffs and Denials

> **Founder-approved selected logical exception review (D-447), not an amendment, test result, complete trace or implementation design.** Current approved source text governs. Failure behaviour is a requirement or a proposed safe authoring boundary, not an assertion that any runtime exists. Exact actor, access, durability, notice and recovery details remain subject to independent review and appropriate approval.

## Selected source anchors

Read [[academy-persona-denial-review-lifecycle-v1.0|the first approved lifecycle or component map]] and [[academy-orbi-human-support-handoff-lifecycle-v1.0|the second approved lifecycle or component map]] with the row-level linked specifications. [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]] keeps old Academy legacy historical by default; current approved requirements and applicable non-legacy canon remain.

## Exceptions and safe boundaries

| Exception | Principal source / reference | Source-backed outcome or safe boundary | Open design and human decision |
|---|---|---|---|
| Sender permitted, recipient denied | [[academy-persona-workforce-coordination-detailed-specification-v1.1|PW-05–09/19]], [[academy-persona-denial-review-lifecycle-v1.0|denial lifecycle]] | No privilege passes with a handoff. Every actual persona denial remains denied and is routed via Nex/Masterpod to Founder. | Record each actual denial; related retries may be grouped without losing events, unrelated requests remain separate. |
| Permission service unavailable rather than deny | [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-09/10/29–32]]; denial lifecycle | Block affected protected work; distinguish an unavailable required check from an actual denial. | Define safe capture, recovery, notification and preservation of any actual denial without claiming an implemented queue or outage bypass. |
| Founder approves a request after context changes | PW-09/14/19; denial lifecycle | Specific approval is not standing permission; recheck current privacy, consent, organisation, context and authority before any action. | Withdrawal stops underlying work; retain review obligations subject to lawful retention. Decide how changed scope is returned for review. |
| Support handoff unavailable or free limit reached | [[academy-orbi-human-support-handoff-lifecycle-v1.0|support lifecycle]], SG-01–04/14 | Explain known status and preserve a direct human route; do not fabricate resolution, entitlement or extra charge. | Free limit, reset and actual human capacity are undecided; no guaranteed response time or automatic appointment. |

## Evidence and next action

**Candidate evidence:** actor, action, resource, purpose, permission result, related event IDs, review status and outcome, minimised to the authorised purpose. Full transcripts require separate justification. Actual queue and human availability must be evidenced later.

The rows are selected, not exhaustive; uncertain source conflicts require controlled analysis, not silent amendment. Before operational use, define authorised actors and specific failure/recovery checks, obtain independent review and separate build/release authority.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected logical failure and recovery review; no scenario executed. |
| v1.0 | 2026-11-23 | Founder approved selected authoring scope (D-447); further source coverage, decisions and checks remain open. |
