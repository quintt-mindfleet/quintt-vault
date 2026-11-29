---
title: "Academy — A11 Exception Review: Assessment, FQP and Certificates"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-exception-review-assessment-fqp-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-formal-assessment-human-decision-lifecycle-v1.0]]", "[[academy-fqp-supervised-review-lifecycle-v1.0]]", "[[academy-a11-component-flow-authoring-batch-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-exception-review-assessment-fqp-v1.0.md"
tags: [academy, a11, exceptions, source-review, locked]
---

# Academy — A11 Exception Review: Assessment, FQP and Certificates

> **Founder-approved selected logical exception review (D-447), not an amendment, test result, complete trace or implementation design.** Current approved source text governs. Failure behaviour is a requirement or a proposed safe authoring boundary, not an assertion that any runtime exists. Exact actor, access, durability, notice and recovery details remain subject to independent review and appropriate approval.

## Selected source anchors

Read [[academy-formal-assessment-human-decision-lifecycle-v1.0|the first approved lifecycle or component map]] and [[academy-fqp-supervised-review-lifecycle-v1.0|the second approved lifecycle or component map]] with the row-level linked specifications. [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]] keeps old Academy legacy historical by default; current approved requirements and applicable non-legacy canon remain.

## Exceptions and safe boundaries

| Exception | Principal source / reference | Source-backed outcome or safe boundary | Open design and human decision |
|---|---|---|---|
| Review is interrupted or evidence inaccessible | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-01–10/18–20]], [[academy-formal-assessment-human-decision-lifecycle-v1.0|assessment lifecycle]] | Preserve available evidence, explain fair next steps and avoid automatic pass/failure. | Define accessible review record, notices and independently authorised recovery; do not promise a specific deadline. |
| FDE AI recommendation lacks actual run/test | AF-01–10; [[academy-ag-fde-formal-assessment-current-source-trace-v1.0|AG/FDE source trace]] | AI ratings are advisory. A human evaluates relevant evidence; FDE certification requires at least one actual run/test. | FDE ZIP and local-tool evidence follow FDE sources; an AG two-component standard must not silently replace FDE's standard. |
| Valid submission before expiry is reviewed afterwards | AF-14; assessment lifecycle | Assess valid pre-expiry submission under applicable rules; do not automatically extend general paid access. | Define reliable timestamps and permitted reviewer access separately; late submission policy is not invented. |
| FQP candidate qualifies but supervisor unavailable | AF-30–35; [[academy-fqp-supervised-review-lifecycle-v1.0|FQP lifecycle]] | Qualification and assignment are separate; defer real supervised demonstration until authorised supervision is available. | AG FQP completion prerequisite differs from experienced FDE entry pre-check; no organisation appointment or substitute reviewer is assumed. |
| Verified completion but certificate pending | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-04]]; assessment lifecycle | FDE gate uses verified full AG completion, not certificate issuance alone; issue certificate only through authorised process. | Keep evidence, decision, completion and issuance distinct; determine safe verification and correction. |

## Evidence and next action

**Candidate evidence:** programme/version, current eligibility, attributable evidence and actual human assignment/decision; minimise visibility of submissions, keys and faculty notes. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG controlled amendment]] remains separately pending.

The rows are selected, not exhaustive; uncertain source conflicts require controlled analysis, not silent amendment. Before operational use, define authorised actors and specific failure/recovery checks, obtain independent review and separate build/release authority.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected logical failure and recovery review; no scenario executed. |
| v1.0 | 2026-11-23 | Founder approved selected authoring scope (D-447); further source coverage, decisions and checks remain open. |
