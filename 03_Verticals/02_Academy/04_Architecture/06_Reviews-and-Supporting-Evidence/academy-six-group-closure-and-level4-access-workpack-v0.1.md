---
title: "Academy — Six-group closure and Level 4 access workpack"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-six-group-closure-and-level4-access-workpack-v0.1.md"
tags: [academy, level-3, level-4, closure, authorisation, privacy, draft]
---

# Six-group closure and Level 4 access workpack

The Founder directed the three parallel closure workstreams and Level 4 authorisation/isolation review. This workpack records a first substantive slice, actionable closure criteria, and decisions that must not be silently invented. It does **not** claim the six are closed, a new policy approved, or all source clauses reviewed. The [[academy-level3-six-group-detailed-source-verification-v0.1|previous detailed review]] and [[academy-level3-grouped-coverage-inventory-v0.1|group inventory]] remain in force: 178 C and 6 U.

**Coverage versus delivery:** a group can be marked C when its grouped Level 2 obligations are adequately and consistently specified at Level 3 with any required text approved, even if later tests have not been run. A missing decision prevents C only where the requirements cannot be completed without it; otherwise identify its owner and downstream gate without making it a false Level 3 blocker. A C is not implementation, compliance, testing or release approval. This approach does not retrospectively claim the other 178 grouped matches are atomic audits.

## A. Programme workstream — LEA-07 and ASS-01

The existing [[academy-ag-capability-to-practice-source-trace-batch-v1.0|AG capability trace]] and [[academy-fde-capability-to-practice-source-trace-batch-v1.0|FDE capability trace]], and the previous detailed review's 17 selected actual activity examples, are starting evidence, not the whole review. Both real programme capability maps exist. The remaining closure work is:

| Work | Deliverable and acceptance check | Decision / gate |
|---|---|---|
| LEA-07 learning trace | Trace each GC1–GC9 and FC1–FC8 to actual programme objectives, lesson(s), relevant formative practice, assessment explanation and learner-facing completion expectation. Quote or pinpoint enough actual source text to substantiate each link, including capability elements not covered by the selected example. Identify missing or unclear requirements rather than assuming every lesson must be mapped one-to-one. | Amend or draft only where a real gap is established. Accessibility, learner comprehension and workload validation remain later evidence; do not invent a pass result. |
| ASS-01 formal trace | Trace AG's project plus Professional Review and six nonnumeric dimensions, and FDE's project ZIP plus recorded review, FC1–FC8 decision indicators and actual relevant run/test requirement, to the relevant capability evidence and learner explanation. Distinguish a designated faculty-reviewed learning session, formative practice and formal assessment. | Do not import AG's standard into FDE or introduce a new rubric. [[academy-p005-assessment-format-controlled-amendment-proposal-v0.1|P005]] remains separately pending; determine whether any actual conflict affects this group before proposing a decision. |

## B. Platform workstream — AUT-21 and OP-02

The following operation-level sample compares four approved logical contract families against the Level 4 policy classes. The operation-contract families are **selected contracts**, not a complete system inventory. All effects are requirements, not observed controls. [[academy-operation-contracts-identity-policy-v1.0|Identity/policy]], [[academy-operation-contracts-organisation-payment-v1.0|organisation/payment]], [[academy-operation-contracts-learning-assessment-v1.0|learning/assessment]] and [[academy-operation-contracts-persona-safety-v1.0|persona/safety]] supply operation wording; [[academy-postgresql-enforcement-policy-design-v1.2|EP §§1–5]] supplies policy and candidate tests.

| Flow and actual logical handoff | Source-aligned requirement and failure boundary | Level 4 lead and what still needs design |
|---|---|---|
| Context: experience/service → SYS-01/03 | Verify actual actor and selected account; return minimum context, not a grant. Missing or conflicting context blocks dependent work. | EP-01, EP-T01/02/11: identity proof and pool/job context lifecycle must be specified per operation; no client-supplied role or stale context. |
| Invitation: organisation actor → SYS-03 → SYS-04 | Verify organisation, delegated action, seat, address, payment and programme; expiry/cancellation releases the reservation; prevent racing duplicate effects. | EP-02/03, EP-T03/11: define current organisation/cohort scope and transaction/retry evidence without revealing another person's private account facts. Exact boundary time and transaction design remain open. |
| Payment: verified provider fact or authorised manual verification → SYS-10 → SYS-04 | Payment and entitlement are separate; uncertain callback outcome is reconciled, not treated as access or a reason automatically to pay again. | EP-03/09, EP-T04/10: identify the trusted verifier and independently scoped activation action; payment does not grant private records. Provider and implementation remain undecided. |
| Learning: SYS-05/06 → SYS-01/04, then approved-content boundary | Check current account, programme/version and applicable entitlement; verified-email preview is distinct from Tutor access; later FDE access checks verified AG completion. Content approval and access are independent. | EP-03/04, EP-T04/05: trace the permitted lesson/audio and protected retrieval/file boundary separately. One successful database check cannot grant a file or model access. |
| Formal evidence: learner → SYS-07 → assigned authorised human; completion fact → SYS-04 | Verify programme, version, submission and assignment; the human decides and only minimal verified completion is shared. Interruption is not an automatic failure. | EP-05, EP-T06: define assignment and purpose at evidence, reviewer-note and decision boundaries; sponsor, faculty or AI status alone grants no assessor privilege. |
| Handoff and denial: persona/human → recipient/tool; SYS-09/08 → Nex → Founder | Independently check recipient and each action; actual persona denial remains denied and is routed for Founder review. A check outage is not itself a denial; no pending review grants access. | EP-07/08/12, EP-T08/09/16: specify independently authorised minimum context, retained denial events and safe recovery; notification and operating capacity remain open. |
| Pause/recovery: SYS-02/08/09 → authorised safety/trace actor | Pause safely stoppable work, flag completed or unstoppable effects, require Founder-approved restart and fresh checks. | EP-08/12, EP-T09/13/16: required trace failure blocks affected work absent a separately approved safe process; define recovery and evidence without implying a live control. |

**AUT-21 closure:** compare all 59 approved source actions and applicable conditions to their actual downstream consumers, including role cells, cross-account denial, stale context, timing, exception and unavailable-check outcomes. Record discrepancies by source and proposed corrected clause. Candidate cases below are design evidence only; execution is a later gate. Source §9 open policy/legal matters require a decision now only if needed to state the affected requirement.

**OP-02 closure:** extend the sample to every relevant direction in the integrated 11-system/26-component map, identifying producer, recipient, minimum data, authority, outcomes and error ownership. Compare the current specification and contract for each; identify actual missing obligations and controlled changes, not a speculative new component. No network topology is prescribed by these logical arrows.

## C. Governance workstream — COR-18 and PER-25

[[academy-level2-targeted-coverage-checks-v0.1|COR-18 item-by-item Level 2 mapping]] establishes logical responsibility, while [[academy-ai-teaching-knowledge-detailed-specification-v2.1|AI Teaching]], [[academy-infrastructure-operations-detailed-specification-v1.1|Infrastructure]] and [[academy-persona-workforce-coordination-detailed-specification-v1.4|Persona Workforce]] must still be compared to each applicable item at Level 3. [[academy-corpus-and-persona-knowledge-boundary-v1.2|Corpus v1.2]] resolved routine persona review only. The following is a dependency register, not a finding that every item needs an immediate Founder decision.

| Item | Bounded disposition and next evidence | Responsible decision / timing |
|---|---|---|
| Admission, lineage and withdrawal | Compare each §4 requirement to current AI Teaching admission, version, review and withdrawal clauses; identify any specific missing requirement. Evidence for a real item must include rights/classification and approval before use. | Content owner and authorised reviewer; rights/legal advice if applicable. Item-specific evidence can be a later use gate if requirements already state it. |
| Identity, persona scope and denials | Compare authorised identity, task scope, recipient checks, retained individual denials and human route to Persona/Support clauses. Do not equate routine authorised response with a reserved human decision. | Founder decides actual denied requests under existing rules; later reviewer identity/capacity and operating arrangements remain to be appointed. |
| Retention and lawful handling | Identify record categories and where specifications require minimisation, retention, correction and lawful disposal. Do not choose a universal period or lawful basis. | Qualified privacy/legal review and authorised policy owner before use; escalate a missing requirement separately from an undetermined value. |
| Provider, processing region and model fallback | Trace source controls to model selection, infrastructure and contracts. Verify actual provider terms, data flows and location before adoption; no current provider or geographic compliance is implied. | Appropriate provider and privacy/security review and authorised selection before use. India is the learner-data target; the approved limited fictional-project exception is not permission for learner records or recorded review conversations. |
| Historical source decisions PR-01–07 | Use [[academy-inherited-technical-provenance-and-resolution-batch-v1.0|D-431 PR-01–07]] as evidence of specific older provisions, not seven automatically binding amendments. Cross-check [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435/D-436]] and EP §4: old Academy legacy is historical by default for the fresh build, while current approved baselines and applicable non-legacy canon remain authoritative. Identify an actual applicable conflict before preparing exact source amendments. | Relevant source authority/Founder and qualified co-review only if a binding source needs amendment; do not infer a provider choice or discard applicable safeguards. |
| Incidents, source/charter conflicts | Trace incident triage, containment, human escalation and controlled charter/source change to current Persona and Support specifications. List discovered conflicts individually with affected text, authority and disposition; D-524 resolves only its named Corpus issue. | Authorised human review and controlled approval of any applicable change; do not self-amend a charter or infer that all sources have been reconciled. |

**COR-18/PER-25 closure:** complete the item-by-item Level 3 comparisons and conflict inventory. A later operational choice or unexecuted test does not alone keep a group U if the required decision path, owner and gate are adequately specified; an unaddressed requirement or unresolved conflict in applicable authority does.

## D. Level 4 initial review — authorisation and isolation

This review extends the [[academy-foundation-l2-l4-trace-authorization-v0.1|draft foundation-to-Level-4 trace]] using the actual EP classes and four operation families above. [[academy-authorization-architecture-v1.2|Authorization §§2–8]] and [[academy-governance-ethics-privacy-security-requirements-v0.3|Governance §§2–4, 7–9]] remain authorities. EP is an approved logical design, not implemented SQL; candidate tests below are unexecuted and do not demonstrate enforcement.

| Case | Expected requirement, if applicable | Boundary to verify later | Gap / next authoring step |
|---|---|---|---|
| Same person has direct and sponsored accounts | One identity does not merge accounts; access and records use the independently authorised current account. | Identity context, each database query, files, retrieval and asynchronous jobs; EP-01/06, EP-T01/07/11. | Define operation/resource representation and pooled context reset; compare every consumer before selecting an implementation. |
| Org A administrator requests Org B data or a learner's private chat | Deny absent a separately applicable authorised process; permitted sponsor reporting is scoped and not raw answers or faculty notes by default. | Org/cohort authorisation, report generation, database, files and communications; EP-02/05, EP-T03/12. | Specify exact reporting fields and recipients by action; verify exceptions and privacy basis separately. |
| Faculty member is not the assigned assessor | Faculty status does not confer access to protected evidence or authority to decide; no self-assessment. | Assignment check, evidence store, decision interface and logs; EP-05, EP-T06. | Map assignment creation, withdrawal and currentness to each protected operation. |
| Forged actor, stale role, pooled connection or queued job after revocation | Do not authorise from client claims or prior context; independently re-establish applicable facts at use. | Trusted request context, policy service, database/session, file/tool and worker; EP-T02/11/12. | Choose and review context propagation, reset, cancellation and privileged-role design before implementation; no provider is selected here. |
| Persona transfers a task or access check fails | Recipient and tool check authority independently; actual denial routes to Founder while an unavailable check blocks affected work without being mislabelled a denial. | Handoff, data/tool boundary, denial record and reviewer access; EP-07/08/12, EP-T08/09/16. | Define outage and retry handling, minimum evidence, delivery and reviewer capacity; never infer authority from the handoff. |
| Privileged service, table owner or alternate file path | Least privilege and separately controlled privileged operations; do not rely on ordinary row policies alone. | Database roles including owner/superuser/BYPASSRLS, storage, service credentials and maintenance paths; EP-T12. | Enumerate actual roles and bypass routes during design, including independently authorised support/emergency access, and review synthetic checks before release. |

**Next Level 4 slice:** expand the resource/action matrix across the system/component inventory, including data not held in PostgreSQL, exact trace requirements, privacy/retention and incident recovery. For each case specify source, responsible boundary, intended allow/deny/unavailable outcome, test fixture and owner. A candidate test is not a passed test. Formal legal/security review, implementation, execution and release remain separate.

## E. Immediate work and decision handling

1. Complete the programme matrix across all 17 capabilities against actual objectives and formal evidence, not just selected practice examples.
2. Complete action-to-consumer and component-handoff comparisons; add exact clause proposals only for demonstrated gaps.
3. Finish the COR-18 source-item and PER-25 applicable-conflict registers, distinguishing required present decisions from later operational gates.
4. Present any specific policy or locked-source changes with alternatives and impacts to the Founder, and record qualified reviews separately. Do not ask for blanket approval of undecided provider, legal or assessment terms.
5. Recalculate the 184-group queue from evidence after any necessary approvals; publish a closure/status report and proceed with Level 4 even if independently gated decisions remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Started the three closure workstreams and Level 4 access/isolation review; compared selected handoffs to EP classes, itemised decision dependencies and preserved six U pending completion. |
