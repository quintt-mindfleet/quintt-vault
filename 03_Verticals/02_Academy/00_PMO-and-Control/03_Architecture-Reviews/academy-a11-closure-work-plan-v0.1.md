---
title: "Academy — A11 Architecture Authoring Closure Work Plan"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-a11-integrated-logical-architecture-review-v0.1]]", "[[academy-a11-component-requirements-and-dependency-trace-v0.1]]", "[[academy-authoring-completeness-and-readiness-register-v0.1]]", "[[academy-identity-corpus-amendment-application-readiness-v0.1]]", "[[academy-test-and-readiness-gate-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-closure-work-plan-v0.1.md"
tags: [academy, a11, architecture, closure, pmo, draft]
---

# Academy — A11 Architecture Authoring Closure Work Plan

> **Work plan, not closure or permission to build.** The Founder requested completion of A11 activities. A11's [[academy-system-and-component-architecture-v1.1|initial logical map]] was already approved with conditions (D-425); those conditions have not all been satisfied. This plan turns them into a bounded closeout backlog. It does not treat the request as approval of unseen changes, a waiver of required human co-authoring, an appointment, real-system access or release authority.


**Current authority correction (D-435):** [[academy-fresh-build-legacy-applicability-decision-v1.0|Old Academy legacy is void by default for the fresh build]]. Earlier statements below about mandatory legacy ADR reconciliation, P003 gates or pending legacy-only amendments are historical and do not block fresh authoring. Approved current Academy rules and applicable non-legacy canon remain; no new operational authority.

## 1. What “close A11” means here

Recommend closing **A11 logical architecture authoring** only after an evidence-backed final integrated review confirms its agreed source coverage, component and journey boundaries, and any conflict among current applicable fresh-baseline sources is resolved or explicitly controlled. Record any consciously deferred design decision with the responsible authority, reason, safe interim constraint and the point before which it must be resolved. An unresolved authority conflict cannot be declared closed just by adding it to a register. Submit the resulting closure recommendation for the Founder's decision.

**A12 entry is an authoring handoff, not a build gate.** The Founder clarified this in D-432. A12 is the decision and ADR registry in the PMO master inventory. A12 registry authoring proceeds while bounded A11 fresh-baseline follow-ups remain visible; do not imply that starting A12 closes A11 or settles conflicts. Operational evidence is not a prerequisite to drafting A12. See [[academy-a11-to-a12-authoring-handoff-v1.0|the handoff]].

This is separate from **development readiness and release**: schema, actual policy enforcement, provider/location/privacy assessments, human capacity, audio rights, security and recovery tests, live resources and launch approval require their own work and evidence. Closing logical authoring must never be represented as passing those gates.

## 2. Closure backlog

| ID | Deliverable and scope | Completion evidence / owner or dependency | Current state |
|---|---|---|---|
| AC-01 | Inventory 11 A11 systems and 26 components against current detailed requirements. | [[academy-a11-component-requirements-and-dependency-trace-v0.1|Component trace]] explicitly maps all 26 to requirement references in nine selected specs, with cross-system gaps. Authoring team validates each mapping; references alone are not completeness. | First-pass inventory drafted; content validation and full original-source trace open. |
| AC-02 | Trace applicable decision and source clauses to requirements, components and exceptions. | Source-by-source ledger identifies clause, decision date/version, destination, coverage, conflict and disposition; covers later decisions, FQP/programme sources, foundations, charters and boundaries, not just keyword matches. Independently check any material omission. | Open; existing trace batches establish principal directions only. |
| AC-03 | Complete component-level responsibility and exception review. | For each component, record inputs, outputs, actors, lifecycle, allowed/denied/failure and dependencies, with explicit source evidence and scoped controlled changes for gaps. Include cross-component handoffs where relevant, not 26 presumed products. | Open; selected references are not complete specifications. |
| AC-04 | Apply the Founder’s fresh-build legacy boundary. | [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435 applicability decision]]: old Academy legacy is historical by default; use current approved safeguards and identify current documents that need controlled correction. No automatic carry-forward of P003 thresholds or legacy mechanisms. | Direction settled; current-source consistency and versioned corrections remain open. |
| AC-05 | Complete cross-system journeys and contracts. | Trace identity/account switching, organisation invitation/departure, payment/entitlement, free preview/FDE, teaching, FQP/assessment/certificate, denials and kill-switch recovery through responsible systems and data boundaries. Resolve ambiguous status, duplicate, race and failure outcomes without inventing policies. | Initial journeys and logical contracts approved; detailed failure/transaction evidence open. |
| AC-06 | Reconcile detailed data and security boundaries. | Approved logical record lifecycle and access model identify actor, organisation, purpose, allowed/denied, independently enforced boundary and correction/disposal; distinguish database, services, files, tools and audit. Preserve no bypass and protected assessment. | Initial logical data/policy designs approved; inherited clauses, retention, field-level detail and implementation choices open. |
| AC-07 | Review persona coordination, human responsibilities and governance. | Trace each persona's distinct authority, handoffs, denial routing and Founder pause/restart; identify human review/assessment decision points and unavailable-reviewer route; no assumed staffing or privileges. | Initial coordination and contracts approved; availability and operating capacity not evidenced. |
| AC-08 | Programme, content and FQP source integration. | Review relevant AG/FDE/FQP source clauses and approved scripts/content for material conflicts; separately propose changes with impact assessment, preserving qualification vs assignment, free preview, prepared audio and human assessment. | Nine-source FQP review remains draft; broader programme source coverage open. |
| AC-09 | Document unresolved choices and non-authoring dependencies. | Each item has source, impact, decision-maker, decision deadline relative to affected gate and safe default; distinguish genuinely unsettled choices from approved directions. | Open: model/provider/residency terms, identity mechanism, retention, free-support limits, capacity, technical implementation and costs need appropriate evidence/decisions. |
| AC-10 | Integrated A11 closure review and controlled publication. | Compare evidence for AC-01–09 against original D-425 conditions; resolve inconsistencies, archive any approved predecessor and record exact scope of final Founder decision. Do not silently change locked sources or declare tests passed. | Blocked on prior work and required human authority; no final closure decision recorded. |

## 3. Safe execution sequence

1. **Do now without external access:** complete source/component trace, exact dependency analysis, journey/exception tables and proposed changes using existing authorised vault sources; batch related items and preserve locked versions. The new component inventory is a starting point, not a substitute for manual source verification.
2. **At an authority boundary:** resolve actual conflicts among applicable fresh or non-legacy canonical sources and follow the required controlled-change process. Legacy-only source amendments are not required to disregard historical defaults; no human co-authoring is claimed.
3. **Before architecture closure:** perform the integrated review and present a specific recommendation and outstanding decisions. If a genuinely safe deferral is proposed, explain its scope and downstream gate; never conceal an unresolved contradiction.
4. **A12 authoring handoff:** continue the approved initial decision/ADR registry using existing evidence, recording current approved decisions and genuinely unresolved choices without treating legacy-only constraints as active. A11 closure remains a distinct evidence-based review. Operational evidence and release are later, separately authorised work.

No progress percentage, dates, staffing commitments or operational claims are inferred from this list. The PMO remains the place to track work; the vault is not proof that systems or teams are running.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created explicit A11 logical-authoring closure backlog and separated external authority and operational gates. |
| v0.1 | 2026-11-23 | Clarified D-432: A12 entry is authoring, can be drafted with controlled carry-forwards and is not a build-readiness gate. |
| v0.1 | 2026-11-23 | Recorded D-433 initial A12 handoff and registry approval; A11 follow-up and source reconciliation remain open. |
| v0.1 | 2026-11-23 | Recorded D-435 fresh-build clarification; superseded earlier legacy-default blocker wording in this living view. |
| v0.1 | 2026-11-23 | Recorded D-437: twelve approved corrections applied to three current controlled versions; checks remain unexecuted. |
