---
title: "Academy — Build Design Status Report"
version: "0.1"
status: draft
---

# Academy build design status

**Snapshot:** 23 November 2026, following [[academy-human-assessment-design-approval-v1.0|D-608]]. Based on the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO authoring register]], [[academy-tech-pmo-executive-dashboard-v0.1|executive dashboard]] and [[academy-item-reconciliation-index-v0.1|34-item evidence reconciliation]]. The register is provisional; the report is not an exhaustive audit or a development approval.

## Executive view

**Substantial design work exists, but the build design is not complete or ready for development.** Working-scope approvals cover many connected drafts and business directions. No one of the 34 provisional items has been submitted as a complete detailed-design item or finally approved under its completion criteria. The approved batches are real progress, not proof that every requirement, decision or technical control is finished.

| Status | Count | Interpretation |
|---|---:|---|
| In progress | 34 of 34 | 100% of provisional items have been started, not completed. |
| Not started / in review / finally approved / formally blocked | 0 each | Mutually exclusive item states; zero formally blocked does not mean dependencies are resolved. |
| Final detailed-design approval | 0 of 34 | 0% of provisional items have final detailed approval; this does not mean no design work exists. |
| Frontend item | 1 of 34 | Planning inputs exist; Founder-led frontend/onboarding design is deliberately deferred. |
| Non-frontend or cross-cutting items | 33 of 34 | All are in progress; includes five preliminary Infra items and four Tech PMO items, some with frontend dependencies. |
| Overall completion | **Not baselined** | No defensible single percentage: inventory completeness, unequal effort, partial completion and weighting are not established. Neither 100% started nor 0% approved is overall completion. |
| Development / product test execution | Not started | Scenarios in the vault are candidate checks, not executed product tests. |

## What has been worked on

| Area | Current evidence | Remaining before detailed approval |
|---|---|---|
| Platform boundaries and interfaces | Modular Platform; Auth and Persona reusable modules; API remains in Platform initially, separate Infra and vault. Operation, contract and ownership drafts exist. | Complete source-to-operation, data and permission trace, decide concrete mechanisms, reconcile dependencies and review each design. |
| Business lifecycle | [[academy-commercial-lifecycle-detailed-design-v0.1|Commercial lifecycle]], clock/credit calculations and Founder decisions D-603–D-606 cover major purchase, invitation, programme and credit rules. | Evidence, corrections, valuation/terms, other pre-start cases and the precise calendar for the D-604 exception need resolution. |
| Access, data and retrieval | [[academy-enforcement-design-batch-v0.1|Access enforcement]], record contracts, physical **proposals** and [[academy-retrieval-design-batch-v0.1|full-scope retrieval]] exist. | Select and prove independent database/file/tool controls, source admission, privacy/retention and resolve applicable inherited ADRs; proposals are not implementations. |
| Learning and assessment | Curriculum/learning designs and [[academy-human-assessment-batch-v0.1|human assessment/qualification workflows]] are working-scope approved. | Programme-specific completeness, assessor capacity, evidence, safe execution, accessibility and challenge/retention policies remain. |
| Communications and operations | Delivery design covers 49 previously approved business-event requirements with candidate recipients and unexecuted probes. | Approve applicable recipient policies, legal bases, templates, channels/providers, operating capacity and reconciliation. Forty-nine events are not a complete communications inventory. |
| Technical stack and local setup | [[academy-dependency-plan-batch-v0.1|Dependency plan]] provides evaluation candidates and dated registry metadata; local Intel Mac and tools were reported by Founder. | Select and verify compatible packages/versions, security/licences, identity/model/retrieval providers, deployment and local tooling; no package manifest, local setup or product-test execution is approved. |
| Infrastructure | Five Infra items have preliminary requirement handoffs, not detailed service selections or completed infrastructure designs. | Derive environment, access, networking, data, observability, recovery, policies and cost after build requirements are sufficiently defined. |
| Tech PMO | Register, completion criteria, provisional dependency-linked sequence and 21 delivery tasks exist. | Validate scope and completion criteria, finish approvals and handoff, finalise sequence, owners and readiness evidence. |

## What remains and order of work

1. Complete non-frontend design against controlled source clauses and completion criteria, resolving gaps across module interfaces, ownership, permissions, records, failure paths and verification. The 34-item mapping is not exhaustive clause-level coverage.
2. Prepare technical recommendations and package/version evidence and resolve necessary Founder business choices, qualified legal/privacy input and actual human operating capacity. Existing decisions remain binding; unapproved candidates do not become defaults.
3. Develop detailed infrastructure choices from sufficiently defined build requirements and reconcile them with operations, cost, recovery and security. Product tests are executed later during authorised development, not counted as completed now.
4. The separate Founder-led frontend/onboarding and infrastructure discussions may begin when useful; the consolidation handoff documents the backend boundaries and unresolved dependencies. Finish the Tech PMO and obtain explicit Founder approval before development in a separate chat. Release is a separate decision with its own mandatory safeguards and independent human assessment. Optional external assurance remains deferred under D-550.

No reliable completion-date estimate is established. The status should be refreshed from the register as work and approvals change; historical status snapshots do not replace current row-level evidence.

**Subsequent work:** [[academy-source-design-trace-batch-01-v0.1|25 scoped trace entries]] and [[academy-source-design-resolution-plan-01-v0.1|working operational resolutions]] have since been drafted under D-609. They are not an exhaustive audit or final item approval; the register remains authoritative for status.

**Later update:** First 25 scoped trace entries approved at working scope (D-610); [[academy-source-design-trace-batch-02-v0.1|25 further scoped entries]] approved at working scope (D-611). Together 50 is a trace-unit count, not a completed requirements or overall-progress percentage. Current item statuses remain in the register.

**Later update — D-611:** [[academy-communications-event-handoff-contracts-batch-v0.1|25 event-specific handoff contracts]] approved at working scope (D-612). These build on existing business events and are not 25 new requirements or a project completion percentage; statuses and development gates remain unchanged.

**Later update — D-612:** [[academy-privacy-lifecycle-contract-batch-v0.1|25 privacy and data lifecycle contracts]] approved at working scope (D-613). They are not new legal decisions or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-613:** [[academy-operational-recovery-case-batch-v0.1|25 operational recovery case contracts]] approved at working scope (D-614); these are not executed drills, new business requirements or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-614:** [[academy-transaction-invariant-contracts-batch-v0.1|25 transaction and record invariants]] approved at working scope (D-615). These are not a selected schema, executed checks, new requirements or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-615:** [[academy-capability-decision-contracts-batch-v0.1|25 capability decision contracts]] approved at working scope (D-616). These are not new permissions, selected enforcement, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-616:** [[academy-retrieval-source-family-contracts-batch-v0.1|25 full-scope source-family contracts]] approved at working scope (D-617). These are not source admissions, new permissions, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-617:** [[academy-commercial-operation-contracts-batch-v0.1|25 commercial operation contracts]] approved at working scope (D-618). These are not new offers, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-618:** [[academy-learning-assessment-operation-contracts-batch-v0.1|25 learning, assessment and qualification operation contracts]] approved at working scope (D-619). These are not new assessment rules, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-619:** [[academy-persona-support-operation-contracts-batch-v0.1|25 persona, oversight and support operation contracts]] approved at working scope (D-620). These are not new grants, deployed actors, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-620:** [[academy-identity-operation-contracts-batch-v0.1|25 identity and recovery operation contracts]] approved at working scope (D-621). These are not new grants, a selected identity provider, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-621:** [[academy-worker-execution-contracts-batch-v0.1|25 background work contracts]] approved at working scope (D-622). These are not selected jobs, a queue, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-622:** [[academy-protected-artifact-lifecycle-contracts-batch-v0.1|25 protected artifact lifecycle contracts]] approved at working scope (D-623). These are not selected storage, approved policy, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-623:** [[academy-data-change-migration-contracts-batch-v0.1|25 data change and migration contracts]] approved at working scope (D-624). These do not imply existing production, an executed migration, product tests or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-624:** [[academy-operational-evidence-signals-batch-v0.1|25 operational evidence and signal contracts]] approved at working scope (D-625). These are not implemented metrics, live alerts, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-625:** [[academy-api-interaction-contracts-batch-v0.1|25 API interaction contracts]] approved at working scope (D-626). These are not implemented endpoints, selected wire schemas, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-626:** [[academy-cross-domain-acceptance-scenarios-batch-v0.1|25 cross-domain acceptance scenarios]] approved at working scope (D-627). These are not executed product tests, exhaustive coverage or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-627:** [[academy-implementation-slices-batch-v0.1|25 dependency-aware implementation slices]] approved at working scope (D-628) as planning inputs. These are not completed tasks, an approved execution order, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-628:** [[academy-domain-event-contracts-batch-v0.1|25 domain event contracts]] approved at working scope (D-629). These are not implemented events, an approved broker, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-629:** [[academy-state-transition-contracts-batch-v0.1|25 state transition contracts]] approved at working scope (D-630). These are not implemented state machines, approved physical schemas, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-630:** [[academy-record-integrity-specifications-batch-v0.1|25 record integrity specifications]] approved at working scope (D-631). These are not implemented tables, approved DDL, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-631:** [[academy-record-access-enforcement-contracts-batch-v0.1|25 record access enforcement contracts]] approved at working scope (D-632); four earlier conflicting-email examples clarified to preserve controlled one-account-per-email rules. No new grants, implemented policies, product checks or project completion percentage are implied. Statuses and development gates remain unchanged.

**Later update — D-632:** [[academy-commit-boundary-specifications-batch-v0.1|25 commit boundary specifications]] approved at working scope (D-633), and the earlier removal/credit transaction draft reconciled to D-604/D-605. No implemented transactions, executed checks or project completion percentage are implied. Statuses and development gates remain unchanged.

**Later update — D-633:** [[academy-external-service-boundary-contracts-batch-v0.1|25 external-service boundary contracts]] approved at working scope (D-634). These are not selected providers, completed due diligence, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-634:** [[academy-adversarial-assurance-scenarios-batch-v0.1|25 adversarial assurance scenarios]] approved at working scope (D-635). These are not identified production vulnerabilities, implemented controls, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-635:** [[academy-reconciliation-playbooks-batch-v0.1|25 reconciliation playbooks]] approved at working scope (D-636). These are not staffed operational procedures, executed drills or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-636:** [[academy-logical-api-message-contracts-batch-v0.1|25 logical API message contracts]] approved at working scope (D-637). These are not implemented endpoints, selected protocol, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-637:** [[academy-service-handler-algorithms-batch-v0.1|25 service-handler algorithms]] approved at working scope (D-638). These are not executable code, implemented controls, executed checks or a project completion percentage. Statuses and development gates remain unchanged.

**Later update — D-638:** [[academy-postgresql-integrity-design-batch-v0.1|25 PostgreSQL integrity strategies]] approved at working scope (D-639). These are not selected schema, implemented controls, executed checks or a project completion percentage; expiry-at-commit proof remains open. Statuses and development gates remain unchanged.

**Later update — D-639:** [[academy-database-concurrency-schedules-batch-v0.1|25 database concurrency schedules]] approved at working scope (D-640) and unexecuted. These are not implemented controls, test results or a completion percentage; expiry-at-commit proof remains open. Statuses and development gates remain unchanged.

**Later update — D-640:** [[academy-temporal-decision-evidence-contracts-batch-v0.1|25 temporal decision and evidence contracts]] approved at working scope (D-641). These are not implemented controls, executed checks, selected terms or a completion percentage; actual commit-time proof remains open. Statuses and development gates remain unchanged.

**Later update — D-641:** [[academy-human-assessment-decision-evidence-batch-v0.1|25 human assessment decision-evidence contracts]] approved at working scope (D-642). No live assessment, implementation, product checks or completion percentage is claimed; actual commit proof remains open. Statuses and development gates remain unchanged.

**Later update — D-642:** [[academy-notice-content-contracts-batch-v0.1|25 notice content contracts]] approved at working scope (D-643), with illustrative copy unapproved. These are not approved live templates, sent messages, executed checks or a completion percentage; expiry-at-commit proof remains open. Statuses and development gates remain unchanged.

**Later update — D-643:** [[academy-retrieval-projection-contracts-batch-v0.1|25 retrieval projection contracts]] drafted. These are not admitted data, implemented policy, executed checks or a completion percentage; expiry-at-commit proof remains open. Statuses and development gates remain unchanged.

**Later update — D-644:** [[academy-non-frontend-consolidation-handoff-baseline-v0.1|Consolidation baseline]] maps 34 provisional items and groups 25 focused gaps. Three to five rounds including this one are a planning target, not a forecast; retrieval projections remain separately pending review. Statuses and development gates remain unchanged.

**Current focused round:** [[academy-consolidation-baseline-approval-v1.0|D-645]] approves the consolidation baseline as a planning aid. [[academy-identity-commercial-decision-packet-v0.1|Identity and commercial decision packet]] proposes identity/commercial flows. D-646 subsequently decides the D-604 calendar; D-647 holds affected redemption pending enforceable proof. Other proposals, P35, final design and development remain unapproved.

**Latest Founder decisions:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646 India-calendar pre-start credit]] and [[academy-credit-redemption-capability-hold-decision-v1.0|D-647 affected redemption hold]]. Trusted removal evidence and D-605 enforcement remain open; neither decision approves P35, final design or development.

**D-648 focused round:** [[academy-identity-commercial-packet-approval-v1.0|Identity/commercial packet working approval]]; [[academy-learning-persona-privacy-handoff-v0.1|learning, assessment, persona and privacy handoff]] and [[academy-communications-event-coverage-handoff-v0.1|communications event crosswalk]] drafted. D-647 hold remains; P35, final design, providers and development are not approved.

**D-649 checkpoint:** [[academy-learning-persona-privacy-handoff-approval-v1.0|Previous handoff approved at working scope]]. [[academy-founder-discussion-handoff-v0.1|Founder discussion handoff]] and [[academy-communications-remaining-event-reconciliation-v0.1|24-event reconciliation]] drafted; P35 remains separately unapproved, D-647 hold remains and no development is authorised.

**D-650:** [[academy-founder-discussion-handoff-approval-v1.0|Founder approved]] the [[academy-founder-discussion-handoff-v0.1|working discussion handoff]]. Frontend and infrastructure discussions may begin; further authoring, detailed item review, P35 and the separate development green flag remain open.
