---
title: "Academy — A11 Integrated Logical Architecture Review"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v0.1]]", "[[academy-system-specification-batch-index-v0.1]]", "[[academy-cross-system-service-contracts-v1.0]]", "[[academy-authoring-completeness-and-readiness-register-v0.1]]", "[[academy-inherited-technical-decision-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-integrated-logical-architecture-review-v0.1.md"
tags: [academy, a11, architecture, integration, review, draft]
---

# Academy — A11 Integrated Logical Architecture Review

**Subsequent D-427:** [[academy-fqp-qualification-pathway-controlled-amendment-proposal-v1.0|FQP pathway amendment]] was approved and applied in [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment v1.8]]; [[academy-persona-workforce-coordination-detailed-specification-v1.0|Persona Coordination v1.0]] was approved initially. This review remains a draft historical snapshot; its original version references and findings describe the time of review. Wider coverage and operational gates remain open.


**Subsequent decision:** Founder approved [[academy-system-and-component-architecture-v1.0|initial A11 v1.0]] and the PMO organisation/navigation (D-425). This review remains a draft historical assessment; approval did not promote this review, the FQP review or other drafts. Its conditions and open follow-up remain applicable.

> **Founder decision requested: initial logical architecture only.** This review assesses A11 as one connected architecture across all 11 systems, 26 mapped components, principal journeys, authority boundaries and dependencies. It does not assert that every source clause, exception, component requirement or operational control has been fully traced. The review is an authoring assessment, not an independent security, legal or operational audit; no live system or test was examined. Publishing it does not approve A11.

## 1. Executive conclusion

**Recommendation: accept [[academy-system-and-component-architecture-v0.1|A11 v0.1]] as the initial logical map and responsibility model, subject to the conditions below.** Its main systems and boundaries form a coherent starting design: an experience asks for work; trusted identity and context are established; applicable permissions and entitlements are checked; the responsible capability acts only within scope; independent boundaries protect data and actions; authorised humans make reserved decisions; and minimised traces support oversight.

This is **conditional initial architecture acceptance**, not a declaration that Academy authoring is complete or ready to build. Current approved foundations and detailed requirements govern if the overview omits detail; a genuine conflict must be identified and resolved through controlled review rather than silently settled by the map. Specific inherited technical decisions remain unresolved and must be reconciled before conflicting choices. The detailed source trace, persona workforce draft, contracts and gates remain open. No technical stack, schema, deployment, person appointment or operational access is selected by accepting the map.

**What is strong:** the map separates account context from access authority; separates payment, entitlement, completion, qualification and assignment; identifies each persona and recipient independently; reserves formal decisions to authorised humans; requires database and other boundary enforcement; and defines failure as a reason to block affected protected work, not bypass controls.

**What is not yet demonstrated:** that all approved requirements are covered or internally consistent; that real controls work; that human capacity, provider terms, lawful processing, recovery or costs are sufficient; or that the programme is ready for learners. These are substantive follow-on work, not assumed to disappear on approval.

## 2. System-by-system integrated review

Component references are those mapped in A11 §6; they describe logical responsibilities, **not** separate products or deployed services. The verdicts below assess the overview's role in the whole, not completeness of component specifications.

| System and components | Role in the whole and key handoffs | Review and remaining dependency |
|---|---|---|
| SYS-01 identity and access — CMP-01–03 | Establishes attributable human/persona/service identity and trusted context; receives account facts from SYS-03 and entitlement facts from SYS-04; each boundary independently checks actual access. | Coherent boundary; [[academy-identity-account-access-detailed-specification-v1.7|Identity]] and [[academy-postgresql-enforcement-policy-design-v1.0|PostgreSQL policy design]] need implementation-level context, policy and tests. Identity or a model's claim is not a grant. |
| SYS-02 persona workforce — CMP-11–12 | Coordinates distinct persona identities and handoffs with SYS-01, 06, 08 and 09. | Coherent separation of persona, model and service identity; [[academy-persona-workforce-coordination-detailed-specification-v0.1|coordination specification]] is still draft. Four initial charters and seven logical tool contracts are approved, not active permissions. |
| SYS-03 learner and organisation — CMP-04–05 | Supplies account/organisation relationships and invitation state; SYS-04 reserves appropriate seats and SYS-01 checks current scope. | Coherent separation of personal and organisational accounts. Precise verification/expiry clocks, invitation concurrency and organisational withdrawal need detailed resolution; no implicit transfer or sponsor access to private work. |
| SYS-04 programme and entitlements — CMP-06–08 | Determines programme/seat and eligibility facts from verified payment, organisation context and completion; SYS-05/06 make their own access checks. | Coherent distinction between purchase, entitlement and completion. FDE free preview and full-AG-completion gate must survive every path; certificate delay alone does not block verified completion. Evidence handling and reconciliation are open. |
| SYS-05 content and delivery — CMP-09–10, CMP-26 | Maintains approved content lineage and delivers authorised written/audio content and experiences; SYS-06 consumes permitted context. | Coherent authoring-to-runtime separation: vault is source, not assumed runtime. Publishing, asset versions, audio rights/QC, access enforcement and outage behaviour still need operational evidence. |
| SYS-06 AI teaching and knowledge — CMP-13–14 | Uses independently authorised Tutor context and approved content/model interfaces; interacts with SYS-01/02/05/09/11. | Coherent purpose and retrieval boundaries; no model has authority to change policy or approved lessons. Retrieval, model/provider location and terms, optional memory and safety evaluation require detailed review. |
| SYS-07 assessment, faculty and certification — CMP-15–17 | Protects evidence and routes formal decisions to assigned authorised humans; provides minimal verified completion to SYS-04. | Coherent separation of advisory AI, qualification, assignment and learner outcomes. [[academy-fqp-qualification-source-clause-review-v0.1|FQP review]] identifies candidate-specific gaps; it is a draft, not an amendment or approval. Operational staffing and protected access remain open. |
| SYS-08 support and governance — CMP-18–19 | Orbi handles permitted routine support; humans handle appropriate issues; Pris advises and Nex prepares actual persona denials for Founder review. | Coherent separation of advice, support, review and enforcement. Human availability, free-support limits and denial/outage queues need detailed design; no persona approval is automatic. |
| SYS-09 trace, safety and oversight — CMP-20–21 | Correlates minimised events and coordinates pause, incidents and recovery across systems. | Coherent governance boundary; a required trace/check failure blocks the affected interaction. Trace persistence, delivery failure, access, retention, safe stopping and tested recovery remain open. |
| SYS-10 payments and communications — CMP-22–23 | Verifies payment facts and sends authorised notices; SYS-04 decides entitlement; recipient context checked independently. | Coherent boundary: browser success and notice delivery are not entitlement. Idempotency, payment reconciliation and failure reporting require design; no prices or refund policy selected here. |
| SYS-11 infrastructure and operations — CMP-24–25 | Supplies storage, approved external interfaces, monitoring, security and recovery for other systems. | Coherent as enabling boundary, not an independent authority. AWS-first, S3 intention and PostgreSQL direction do not choose production services; provider, region, inventory, costs and operational controls require evidence. |

Together A11 §6 allocates CMP-01 through CMP-26 once across these 11 systems. That allocation is a responsibility inventory, **not evidence that each component's exceptions, contracts or tests are complete**. See [[academy-system-component-tracker-v0.1|system/component tracker]] and [[academy-system-specification-batch-index-v0.1|initial system specification index]].

## 3. Whole-architecture journey review

| Journey | Integrated path and protection | Material gap or test to carry forward |
|---|---|---|
| Entry and free lessons | SYS-01 verifies email; SYS-03 supplies account context; SYS-04 determines free eligibility; SYS-05 delivers the first two AG/FDE lessons in text and prepared audio without teaching Tutor. | Verify exact onboarding order and deny unverified information/free lesson access under D-007. Audio outage should not unnecessarily block authorised reading; audio remains a release requirement. |
| Organisation invitation and departure | SYS-03 authorises invitation; SYS-04 reserves seat and programme entitlements; expiry/cancellation releases reservation; formal departure applies programme-specific credit rules. | Concurrency and lifecycle contracts, organisation authority and independently retainable certificates need detailed evidence. No personal-record transfer or default raw-chat access for sponsors. |
| Payment to access | SYS-10 verifies payment, SYS-04 determines entitlement and SYS-01/05/06 enforce actual access. | Duplicate callbacks and uncertain activation need safe reconciliation; a delayed activation is not grounds to demand payment again. |
| FDE progression | SYS-05 supports permitted preview; SYS-04 checks verified full AG completion including formal requirements and relevant entitlement before later study; SYS-07 supplies verified completion. | Missing or conflicting evidence blocks later study pending resolution; certificate may follow. Purchase is not completion. Test independent access paths. |
| Tutor and handoff | SYS-01/04 check identity and eligibility; SYS-02 establishes persona; SYS-05/06 supply permitted context and teaching; SYS-11 supplies an independently approved model interface; SYS-09 traces. Recipient checks its own permission. | Memory is optional authorised relevant preferences, not wholesale chat sharing; model privacy/location and prompt-injection controls need review. Denied recipient access remains denied. |
| Assessment and FQP | SYS-07 protects evidence and assigns authorised humans; AI advice is not a formal decision. Qualification, actual learner assessment and later assignment are separate. | AG and FDE FQP pathways differ. Supervised real demonstrations require separately authorised learner safeguards and human oversight; resolve candidate-specific gaps before operation. |
| Support and denial | SYS-08 offers direct human support and scoped Orbi help; actual denied persona requests route via Nex to Founder with SYS-09 evidence. Founder approval is request-specific, with current context and independent execution rechecks. | Define queue failure, grouping, withdrawal and urgency handling without suppressing any denial or revealing unnecessary content. Missing context or check outage must not be falsely reported as an actual policy denial. |
| Failure, pause and recovery | A required permission or trace failure blocks affected protected work. Founder may pause capability/persona/all; safely stop where possible, flag unstoppable/completed actions, explain and recheck on recovery. Founder approves restart. | Define and test propagation, durable trace/denial handling, recovery and human support; preserve separately authorised reading where possible. No unapproved bypass. |

The approved [[academy-cross-system-service-contracts-v1.0|initial logical service contracts]] SC-01–12 and their proposed checks support these handoffs; they are not implemented APIs or executed tests. In particular, correlation is not permission or proof of idempotency, and an uncertain action must not be blindly replayed.

## 4. Conditions and risks carried forward

1. **Authority and trace:** finish the source-clause and decision trace, including decisions after D-423, and compare A11 with current locked requirements. The initial 75-ID count is a scoped integration count, not an overall completion percentage. If a material mismatch appears, document impact and propose a controlled amendment; don't rewrite locked sources.
2. **Inherited technical decisions:** [[academy-inherited-technical-decision-review-v1.0|P001/P002/P003 and legacy RLS review]] identifies unresolved authority/technology tensions. P001/P002 status cues conflict; P003 includes accepted numerical retrieval gates; the old RLS model has identity/tenant assumptions. Preserve constraints and resolve individual clauses before incompatible technical choices. Other inherited ADRs also remain to review. This is not blanket supersession.
3. **Detailed work:** complete inputs, outputs, exceptions, ownership and checks for all components; finish workforce coordination and FQP follow-up; develop implementation-specific service/tool/data contracts, schema and transaction/failure semantics only through the relevant controlled process. Logical service grouping is not a mandate for 11 separately deployed services.
4. **Enforce and verify:** approved applicable PostgreSQL policies must be enforced in PostgreSQL for protected data there, alongside independent service, file, tool and action controls. Define fixtures and expected/actual evidence; test allowed/denied access, cross-organisation isolation, protected assessment, traces, pause and recovery. A failed safety test blocks the affected capability pending fix, retest and approval. No test has been run by this review.
5. **People, privacy and operation:** qualified review is needed for lawful handling, notices, retention, accessibility, provider terms, India processing/storage, security and operational recovery. Confirm actual human reviewer/support capacity and appropriate segregation. Neither this review nor an architecture diagram appoints people or proves compliance.
6. **Evidence and authority:** AWS credit data is not a live inventory or a spending cap. Any resource inspection, migration, actual learner/candidate access, implementation, infrastructure, deployment and release require applicable separate authority and gate evidence.

## 5. Founder options and next action

- **A — Recommended: approve the initial logical map with the conditions above.** Benefit: a stable whole-system frame for finishing cross-system authoring. Trade-off: it is intentionally incomplete; follow-on gaps and inherited conflicts remain visible and must be resolved before affected choices or gates.
- **B — Request targeted changes before approval.** Benefit: correct an objection in the overview first. Trade-off: delays an agreed map; identify which boundary or journey should change.
- **C — Defer A11 approval until full source trace and reconciliation.** Benefit: more supporting detail before acceptance. Trade-off: delays a useful initial architecture; it still would not itself prove working controls or release readiness.

If A is explicitly approved, preserve this review's draft history, record the decision and promote A11 under the vault's versioning rules, then continue coordinated authoring against open conditions. Do not treat a statement that the FQP review was read as approval of its findings or any amendment. If B or C, keep A11 draft and record the requested direction. No further question is needed about already settled product rules.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Reviewed the 11-system, 26-component A11 logical architecture as an integrated whole; identified cross-system journeys, conditions, limitations and Founder options. |
| v0.1 | 2026-11-23 | Noted subsequent A11 and PMO organisation approval; review remains draft and open conditions remain. |
| v0.1 | 2026-11-23 | Noted subsequent D-427 approvals; preserved this review’s original version-specific analysis. |
