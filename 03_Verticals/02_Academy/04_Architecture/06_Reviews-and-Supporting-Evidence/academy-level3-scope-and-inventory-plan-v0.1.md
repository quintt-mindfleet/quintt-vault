---
title: "Academy — Level 3 scope and inventory plan"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-level2-nine-foundation-coverage-baseline-v0.1]]", "[[academy-level3-grouped-coverage-inventory-v0.1]]", "[[academy-level3-existing-document-inventory-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-level3-scope-and-inventory-plan-v0.1.md"
tags: [academy, level-3, scope, requirements, planning, draft]
---

# Level 3 — agreed scope and inventory approach

> **Founder agreed the six-part discussion plan (D-491).** This is a living working record of that direction, not approval of this review's findings, new technical designs, development, operations or release. The permanent Level 3 review-evidence destination remains to be agreed.

## Starting point and boundary

Use the [[academy-level2-nine-foundation-coverage-baseline-v0.1|184 grouped Level 2 coverage concerns]] and their actual approved Level 2 evidence, applicable Level 1 foundations and later decisions. These are **groupings, not 184 specifications or unique atomic requirements**; earlier grouped matches are preliminary and a finer-grained source check remains appropriate. The Academy is one shared-platform vertical with separate AG and FDE programmes. The existing 11 systems, 26 components and seven Level 2 views are preserved. Programme and Tutor-script content remains approved/locked input; do not reopen it as routine Level 3 authoring.

Level 3 describes required system/component behaviour in sufficient detail for review and later delivery planning: actors and responsibilities; triggers, preconditions, steps, outcomes, purpose and account scope; business rules, timing, approvals, exceptions; learning/Tutor/persona behaviour and human oversight; assessment and certificates; communications; necessary information and cross-component handoffs; security/privacy, denied requests, trace and governance; failure/recovery; candidate acceptance scenarios and traceability. These are proposed requirements/design, not operating controls or test results.

The coverage review must split a grouping when its conditions, role cells, programme branches or safeguards have independently different outcomes. Give a group its least-complete outcome until each relevant subclause is resolved; make unique-requirement totals only after reconciling genuine overlap. For Authorisation apply all 59 source actions, 272 cells and conditions with [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|approved Level 2 explicit matrix]]; matching the Level 2 snapshot does not prove each downstream specification independently equivalent. Distinguish required logical behaviour from open later policy or operational choices. Conflicts require controlled resolution; never silently expand or overwrite locked sources.

## Inventory and review statuses

[[academy-level3-grouped-coverage-inventory-v0.1|Group coverage inventory]] maintains mutually exclusive: C approved and covered at assessed scope, D draft awaiting approval, N existing specification needs change, M missing after sufficient search, U not yet verified. For each verified unit identify exact source and Level 3 document and clause, actors, conditions, exceptions, responsibilities and unresolved questions. A candidate link is not proof of coverage. A genuine absence or conflict needs evidence and a controlled amendment/new draft; absence from one candidate document is insufficient. Group counts are not unique requirement or file counts; approved/draft/needs-change/missing counts are not automatically zero until verified. Maintain a separate cross-architecture reconciliation, preserving materially different obligations and independently governed interpretations.

[[academy-level3-existing-document-inventory-v0.1|Existing document inventory]] identifies candidate specification, data and contract files and recorded frontmatter status. These files must be evaluated individually; a locked initial specification is approved at its stated scope, not an implementation-readiness sign-off. Existing content, later decisions, prior reviews and any relevant programme or non-legacy canon are not excluded merely because they are outside those three folders.

## Agreed working destinations and outstanding choice

| Material | Existing working destination | Scope / safeguard |
|---|---|---|
| System and grouped component specifications | `06_Specifications/System-Specifications` | Review existing locked specifications before proposing a new file or controlled successor. |
| Communications specifications | `06_Specifications/Communications` | Respect actual document approval/status; no automatic promotion. |
| Other detailed functional specifications | `06_Specifications` | Preserve current destinations and source authority. |
| Data dictionaries and designs | `07_Data-Model` | Related separately governed design; no database authorisation. |
| Interface/operation contracts | `08_Contracts` | Related separately governed design; no service implementation authority. |
| Later engineering/verification planning | `09_Engineering-and-Build` | Planning is separate from development and release; the Founder has not clarified whether this folder was the intended meaning of “folder 9”. |
| Working review evidence | Existing `04_Architecture/06_Reviews-and-Supporting-Evidence` | Initial records are placed here without choosing a permanent Level 3 evidence folder or moving files; **permanent destination requires agreement**. |
| Progress, decisions and risks | Existing three views in `00_PMO-and-Control` | Keep status and approval facts aligned; no new PMO phase or duplicate authority. |

Do not move/rename an approved document, create a new permanent category, or treat a navigation entry as approval without separate agreement where needed. Nine source-derived Level 2 clarifications were approved D-490; older history remains intact. Implementation, provider selection, production database/topology, operations, deployment, testing and release each remain subject to separate authority and gates.

## Agreed sequence and completion test

1. Agree scope and destination approach; defer the permanent review folder choice.
2. Inventory current source files and their stated status.
3. Compare all 184 groups and constituent requirements against actual Level 3 evidence, reconcile overlaps and map 11 systems/26 components; identify true gaps and conflicts.
4. Report actual per-foundation and per-system outcomes with clear unit-of-count and known unknowns; do not label unverified items missing or claim a complete atomic count.
5. Prepare and seek Founder approval for genuine amendments/new specifications, preserving original locked versions; author in substantive batches where warranted, not manufactured to reach a count.
6. Recheck decisions, status, coverage, navigation and references before proposing the Level 3 baseline and separate PMO delivery planning.

A draft inventory can be used immediately for the review; it is not itself approval of a requirement or a new build phase. Candidate acceptance scenarios, risk-focused reviews, policy decisions and product readiness remain independently open until completed and authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Recorded Founder's agreement to Level 3 scope, inventory and review sequence, retaining the unsettled permanent review location and separate development authority. |
