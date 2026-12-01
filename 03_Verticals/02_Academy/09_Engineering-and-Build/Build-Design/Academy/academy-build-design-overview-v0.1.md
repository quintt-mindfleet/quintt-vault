---
title: "Academy — Whole-Scope Build Design Overview"
version: "0.1"
status: draft
---

# Academy whole-scope build design overview

**In progress; not an approved implementation design.** This top-level frame translates approved Academy requirements into a coordinated design and Tech PMO. The grouped Level 3 baseline and Level 4 first-pass extraction are inputs, not proof that every requirement or implementation decision is closed. No development, test execution, resources or release are authorised by this draft.

## 1. Outcome and boundaries

Build one shared Academy platform supporting the approved AG and FDE programmes, their FQPs, personas, organisations, assessments and supporting operations at their respective approved scope. Design shared Quintuple capabilities for potential Campus and MindFleet reuse without assuming future requirements are identical. Protected teaching, corpus, persona, account, payment, assessment, human review and privacy rules remain applicable; no repository diagram changes them.

The Founder selected two repositories, Platform and Infra, and an ordinary local `Quint-Academy` umbrella. Platform is a modular application initially, with one PostgreSQL database and controlled logical ownership. Persona capabilities are inside Platform, logically isolated for reuse; personas, models, humans and service identities remain distinct. Curriculum content is database-stored and published in reviewed versions. S3 is the cloud direction for suitable files. The separately located vault remains the authoritative controlled requirements and decisions source. D-554 names [[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|QUINT]] (Quintuple Unified Intelligence Neural Technology) as the intended technology layer powering the MindFleet IaaGS platform; the detailed allocation and interfaces are not decided.

D-556 locks the [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|pre-product experience direction]]: visible Quintuple AI identities, conversational work with structured views, bounded coordination and Founder-controlled QUINT oversight. It is not an approved detailed UI or new access grant. The [[academy-platform-expansion-first-discussion-batch-v0.1|first platform expansion discussion]] examines five connected work groups.

The [[academy-connected-platform-pillar-draft-batch-v0.1|connected platform pillar draft batch]] expands twelve module groupings in eight working groups, with cross-module walkthroughs and open design decisions. D-557 approves the cohort at its stated working scope; it is not a completed detailed design or complete requirements mapping. The [[academy-platform-contracts-data-verification-batch-v0.1|next connected batch]] drafts API, workers, contracts, database, tests and scope trace.

The [[academy-operation-level-platform-design-batch-v0.1|operation-level batch]] expands candidate records, operations and negative checks across eight connected groups and is approved at working scope under D-559. [[academy-contract-integrity-verification-batch-v0.1|Eight further contract and verification items]] are approved at working scope under D-560; [[academy-operation-record-policy-evidence-batch-v0.1|eight operation traces]] are approved at stated working scope under D-561; [[academy-cross-domain-contract-packs-batch-v0.1|eight subsequent contract packs]] are approved at working scope under D-562; [[academy-record-integrity-design-packs-batch-v0.1|eight record-integrity packs]] are approved at working scope under D-563; [[academy-technology-delivery-decision-batch-v0.1|technology/delivery briefs]] are approved at decision-preparation scope under D-564; [[academy-task-and-verification-batch-v0.1|task and verification batch]] is approved at working scope under D-565; [[academy-tech-pmo-task-packs-index-v0.1|eight task packs]] are approved at working scope under D-566; [[academy-decision-readiness-batch-v0.1|eight decision-readiness briefs]] are approved at preparation scope under D-567; [[academy-lifecycle-flows-batch-v0.1|eight lifecycle flows]] are approved at working scope under D-568; [[academy-experience-requirements-batch-v0.1|eight experience briefs]] are approved as discussion inputs under D-569; [[academy-persona-knowledge-source-batch-v0.1|eight persona source-family designs]] are approved at working scope under D-570; [[academy-cross-domain-walkthrough-batch-v0.1|eight walkthroughs]] are approved at working scope under D-571, unexecuted; [[academy-transaction-boundaries-batch-v0.1|eight logical transaction designs]] are approved at working scope under D-572; [[academy-technical-options-batch-v0.1|eight technical comparisons]] are approved at preparation scope under D-573; [[academy-cross-domain-handoff-details-batch-v0.1|eight handoff details]] are approved at working scope under D-574; [[academy-exception-handling-batch-v0.1|eight exception handling packs]] are approved at working scope under D-575; [[academy-communications-event-detail-batch-v0.1|ten communications detail packs]] are approved at working scope under D-576; [[academy-data-lifecycle-batch-v0.1|eight data lifecycle designs]] are approved at working scope under D-577; [[academy-access-examples-batch-v0.1|eight access example packs]] are approved at working scope under D-578; [[academy-persona-interaction-batch-v0.1|eight persona briefs]] are approved at discussion scope under D-579; [[academy-quality-requirements-batch-v0.1|eight quality requirement packs]] are approved at working scope under D-580; [[academy-logical-record-models-batch-v0.1|eight logical record models]] are approved at working scope under D-581; [[academy-application-operations-batch-v0.1|eight operation packs]] are approved at working scope under D-582; [[academy-worker-candidates-batch-v0.1|eight background-work candidates]] are approved at working scope under D-583; [[academy-synthetic-acceptance-batch-v0.1|eight synthetic acceptance packs]] are approved at working scope under D-584, unexecuted; [[academy-completion-criteria-batch-v0.1|eight completion criteria packs]] are approved at planning scope under D-585; [[academy-local-design-batch-v0.1|eight local development designs]] are approved at working scope under D-586; [[academy-development-readiness-batch-v0.1|eight readiness components]] are approved at working scope under D-587; [[academy-platform-ownership-batch-v0.1|eight Platform responsibility maps]] are approved at working scope under D-588; [[academy-infra-requirements-batch-v0.1|eight preliminary infrastructure requirements packs]] remain drafts; exact physical designs, tests and full-scope trace remain open. D-558 clarifies role templates and reporting without granting expanded rights.

## 2. Design decomposition and cross-boundary controls

| Layer | Build design responsibility | Essential handoffs / open design |
|---|---|---|
| Apps | Frontend, API and any necessary workers orchestrate approved journeys. | Server-side authority and accessibility; worker timing, retries and failure recovery require detailed design. |
| Modules | Auth, persona, curriculum, learning, organisations, entitlements, payments, assessment, qualifications, communications, governance and support own cohesive business responsibilities. | Define ownership and authorised interfaces; no module gets unrestricted data or powers from its folder location. Formal assessment retains independent human decisions. |
| Packages | Contracts and genuinely shared utilities support explicit interfaces. | Define compatibility and ownership, no hidden circular dependencies or shared bypass. |
| Data and files | One initial PostgreSQL database; reviewed content versions; appropriate cloud files use S3 direction. | Data ownership, physical schema, independent database/file/tool/action controls, minimisation, retention and versioned retrieval remain to design. |
| Infra | Provide appropriate local and cloud environments based on the approved build needs. | AWS services, security boundaries, sizing, costs, observability, backup, recovery, environments and release pipelines remain to decide. |
| Verification | Trace each requirement and risk to planned checks and evidence. | Candidate tests are not executed; include isolation, negative cases, cross-module failures, recovery, human handoffs and release gates. |

## 3. Top-down authoring and execution planning

The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|categorised register]] inventories the proposed work, dependencies, decisions and eventual canonical sequence. The [[academy-tech-pmo-executive-dashboard-v0.1|executive dashboard]] summarises the same categories. Define Academy-wide constraints first, then apps, modules and packages in dependency-aware parallel, followed by infrastructure selection informed by the resulting requirements. Tech PMO authoring runs throughout, not only after the design.

Before seeking approval, trace the whole approved scope into design items and their interfaces; identify genuine open business decisions and legal/operational obligations without re-auditing already closed grouped work. Specify required packages, compatibility and versions, release and test approach and developer handoff. This overview does not yet establish that mapping or completeness.

## 4. Explicit open choices

Frameworks and languages; dependency versions; provider/model and pgvector use; authoring/publishing workflow; database schema and enforcement; retrieval and protected corpus boundaries; AWS service/account topology and data location implementation; local setup; deployment and recovery; precise sequence; ADR authority; costs and operational requirements remain to design and approve. No confidential content or credentials belong in code repositories.

The Founder approval of the completed Tech PMO is the development green flag. Changes to an approved design or sequence, including those identified by test failure, follow the agreed ADR/change procedure. Development and release readiness are separate; optional independent external review is deferred under D-550 while applicable obligations and independent human assessment remain.

**D-589:** The Founder confirmed the goal of completing required non-frontend authoring before the dedicated frontend discussion. [[academy-auth-detail-batch-v0.1|Eight focused Auth components]] are drafts; the [[academy-infra-requirements-batch-v0.1|previous Infra requirements batch]] is approved at preliminary input scope only.

**D-590:** [[academy-auth-focused-design-batch-approval-v1.0|Auth batch approved at working scope]]; [[academy-commercial-lifecycle-detailed-design-v0.1|connected commercial lifecycle design]] drafted across eight items. Detailed approvals and decisions remain open.

**D-591:** [[academy-commercial-lifecycle-design-approval-v1.0|Commercial lifecycle design approved at working scope]]; [[academy-learning-assessment-connected-design-v0.1|learning and assessment connected design]] drafted. Detailed approvals and decisions remain open.

**D-592:** [[academy-learning-assessment-design-approval-v1.0|Learning/assessment design approved at working scope]]; [[academy-non-frontend-integration-batch-v0.1|12-file expanded integration batch]] drafted across existing provisional items. Detailed decisions and approvals remain open.

**D-593:** [[academy-integration-design-approval-v1.0|Expanded integration approved at working scope]]; [[academy-item-reconciliation-index-v0.1|all 34 provisional items reconciled to current design evidence and specific remaining work]]. This is not an exhaustive clause audit or final design approval.

**D-594:** [[academy-item-reconciliation-approval-v1.0|Item reconciliation approved at working scope]]; [[academy-record-contract-batch-v0.1|eight logical record and operation contracts]] drafted. No physical design or development authority is implied.

**D-595:** [[academy-record-contract-batch-approval-v1.0|Logical record contracts approved at working scope]]; [[academy-physical-design-proposal-batch-v0.1|eight physical-design proposals]] drafted. No schema, tests or development are approved.

**D-596:** [[academy-physical-design-proposal-approval-v1.0|PostgreSQL proposals approved at working scope]]; [[academy-calculation-specifications-batch-v0.1|eight clock and credit specifications]] drafted. Open decisions and detailed approval remain; no tests have run.

**D-597:** [[academy-calculation-specifications-approval-v1.0|Clock and credit specifications approved at working scope]]; [[academy-enforcement-design-batch-v0.1|eight access-enforcement specifications]] approved at working scope (D-598). No mechanism, product test or development is approved.

**D-598:** [[academy-enforcement-specifications-approval-v1.0|Access enforcement working approval]]; [[academy-communication-delivery-batch-v0.1|communications delivery design]] approved at working scope (D-599) for 49 existing event requirements. No provider, template, product test or development is approved.

**D-599:** [[academy-communication-delivery-design-approval-v1.0|Communications delivery working approval]]; [[academy-retrieval-design-batch-v0.1|full-scope retrieval and protected-source design]] approved at working scope (D-600). No source ingestion, provider, test or development is approved.

**D-600:** [[academy-retrieval-design-approval-v1.0|Retrieval working approval]]; [[academy-dependency-plan-batch-v0.1|technical recommendations and dependency plan]] approved at decision-preparation scope (D-601). No stack, package pin, test or development is approved.

**D-601:** [[academy-dependency-plan-approval-v1.0|Dependency-plan preparation approval]]; [[academy-decision-case-batch-v0.1|nine non-frontend decision cases]] approved at preparation scope (D-602). Their recommendations are not decisions; no development is approved.

**D-602:** [[academy-decision-cases-preparation-approval-v1.0|Decision-case preparation approval]]; [[academy-founder-priority-decision-questions-v0.1|four priority questions]] answered individually in D-603–D-606. Preparation approval adopts no proposed option.

**D-603–D-606:** Founder decided [[academy-programme-calendar-boundary-decision-v1.0|programme calendar]], [[academy-prestart-sponsored-credit-decision-v1.0|specified pre-start credit]], [[academy-credit-redemption-boundary-decision-v1.0|redemption cutoff]] and [[academy-api-platform-repository-decision-v1.0|initial API repository]]. Other cases, precise credit-calendar calculation and detailed design remain open.

**D-607:** [[academy-clock-credit-design-reconciliation-approval-v1.0|Founder-decision reconciliation approved at working scope]]; [[academy-human-assessment-batch-v0.1|human assessment and qualification workflow]] drafted. No product tests, development or release are authorised.

**D-608:** [[academy-human-assessment-design-approval-v1.0|Human assessment workflow approved at working scope]]; [[academy-build-design-status-report-v0.1|build-design status report]] records current progress and remaining work.

**D-609:** [[academy-bulk-nonfrontend-completion-direction-v1.0|Bulk non-frontend completion direction]]; [[academy-source-design-trace-batch-01-v0.1|25 scoped source-to-design traces]] approved at working scope (D-610). This is not exhaustive coverage, a passed product test or development approval.

**D-610:** [[academy-source-design-trace-batch-01-approval-v1.0|First trace batch approved at working scope]]; [[academy-source-design-trace-batch-02-v0.1|25 additional scoped source-to-design traces]] approved at working scope (D-611). No exhaustive audit, product tests or development are claimed.

**D-611:** [[academy-source-design-trace-batch-02-approval-v1.0|Second trace batch approved at working scope]]; [[academy-communications-event-handoff-contracts-batch-v0.1|25 cross-module communications handoff contracts]] approved at working scope (D-612). No exhaustive audit, product tests or development are claimed.

**D-612:** [[academy-communications-event-handoff-approval-v1.0|Communications handoffs approved at working scope]]; [[academy-privacy-lifecycle-contract-batch-v0.1|25 privacy and data lifecycle contracts]] approved at working scope (D-613). Rights, lawful basis and retention require qualified review; no product tests or development are claimed.

**D-613:** [[academy-privacy-lifecycle-contract-approval-v1.0|Privacy and lifecycle contracts approved at working scope]]; [[academy-operational-recovery-case-batch-v0.1|25 operational recovery case contracts]] approved at working scope (D-614). No operational staffing, product tests or development are claimed.

**D-614:** [[academy-operational-recovery-case-approval-v1.0|Recovery cases approved at working scope]]; [[academy-transaction-invariant-contracts-batch-v0.1|25 transaction and record invariants]] approved at working scope (D-615). No physical schema, product tests or development are approved.

**D-615:** [[academy-transaction-invariant-contract-approval-v1.0|Transaction invariants approved at working scope]]; [[academy-capability-decision-contracts-batch-v0.1|25 capability decision contracts]] approved at working scope (D-616). No new grants, product tests or development are claimed.

**D-616:** [[academy-capability-decision-contract-approval-v1.0|Capability contracts approved at working scope]]; [[academy-retrieval-source-family-contracts-batch-v0.1|25 full-scope retrieval family contracts]] approved at working scope (D-617). No source admission, provider, product tests or development are approved.

**D-617:** [[academy-retrieval-source-family-contract-approval-v1.0|Retrieval family contracts approved at working scope]]; [[academy-commercial-operation-contracts-batch-v0.1|25 commercial operation contracts]] approved at working scope (D-618). No live offers, product tests or development are approved.

**D-618:** [[academy-commercial-operation-contract-approval-v1.0|Commercial operation contracts approved at working scope]]; [[academy-learning-assessment-operation-contracts-batch-v0.1|25 learning, assessment and qualification operations]] approved at working scope (D-619). No new assessment rules, product tests or development are approved.

**D-619:** [[academy-learning-assessment-operation-contract-approval-v1.0|Learning and assessment operations approved at working scope]]; [[academy-persona-support-operation-contracts-batch-v0.1|25 persona, oversight and support operations]] approved at working scope (D-620). No actor inventory, product tests or development are approved.

**D-620:** [[academy-persona-support-operation-contract-approval-v1.0|Persona and support operations approved at working scope]]; [[academy-identity-operation-contracts-batch-v0.1|25 identity and recovery operations]] approved at working scope (D-621). No identity provider, product tests or development are approved.

**D-621:** [[academy-identity-operation-contract-approval-v1.0|Identity and recovery operations approved at working scope]]; [[academy-worker-execution-contracts-batch-v0.1|25 background work contracts]] approved at working scope (D-622). No job schedule, queue, product tests or development are approved.

**D-622:** [[academy-worker-execution-contract-approval-v1.0|Background work contracts approved at working scope]]; [[academy-protected-artifact-lifecycle-contracts-batch-v0.1|25 protected artifact lifecycle contracts]] approved at working scope (D-623). No storage provider, product tests or development are approved.

**D-623:** [[academy-protected-artifact-lifecycle-approval-v1.0|Protected artifact contracts approved at working scope]]; [[academy-data-change-migration-contracts-batch-v0.1|25 data change and migration contracts]] approved at working scope (D-624). No migration, product tests or development are authorised.

**D-624:** [[academy-data-change-migration-approval-v1.0|Data change and migration contracts approved at working scope]]; [[academy-operational-evidence-signals-batch-v0.1|25 operational evidence and signal contracts]] approved at working scope (D-625). No live alert, product tests or development are approved.

**D-625:** [[academy-operational-evidence-signals-approval-v1.0|Operational evidence and signals approved at working scope]]; [[academy-api-interaction-contracts-batch-v0.1|25 API interaction contracts]] approved at working scope (D-626). No endpoints, product tests or development are approved.

**D-626:** [[academy-api-interaction-contracts-approval-v1.0|API interaction contracts approved at working scope]]; [[academy-cross-domain-acceptance-scenarios-batch-v0.1|25 cross-domain acceptance scenarios]] approved at working scope (D-627) and unexecuted. No product tests or development are authorised.

**D-627:** [[academy-cross-domain-acceptance-approval-v1.0|Acceptance scenarios approved at working scope]]; [[academy-implementation-slices-batch-v0.1|25 dependency-aware implementation slices]] approved at working scope (D-628) as planning inputs. No development, product tests or release are authorised.

**D-628:** [[academy-implementation-slices-approval-v1.0|Implementation slices approved at working scope]]; [[academy-domain-event-contracts-batch-v0.1|25 domain event contracts]] approved at working scope (D-629). No broker, product tests or development are approved.

**D-629:** [[academy-domain-event-contracts-approval-v1.0|Domain event contracts approved at working scope]]; [[academy-state-transition-contracts-batch-v0.1|25 state transition contracts]] approved at working scope (D-630). No physical schema, product tests or development are approved.

**D-630:** [[academy-state-transition-contracts-approval-v1.0|State transition contracts approved at working scope]]; [[academy-record-integrity-specifications-batch-v0.1|25 record integrity specifications]] approved at working scope (D-631). No database technology, DDL, product tests or development are approved by this batch.

**D-631:** [[academy-record-integrity-specifications-approval-v1.0|Record integrity specifications approved at working scope]]; [[academy-record-access-enforcement-contracts-batch-v0.1|25 record access enforcement contracts]] approved at working scope (D-632). No new grants, product tests or development are approved.

**D-632:** [[academy-record-access-enforcement-approval-v1.0|Record access contracts approved at working scope]]; [[academy-commit-boundary-specifications-batch-v0.1|25 commit boundary specifications]] approved at working scope (D-633). No SQL, product tests or development are approved.

**D-633:** [[academy-commit-boundary-specifications-approval-v1.0|Commit boundary specifications approved at working scope]]; [[academy-external-service-boundary-contracts-batch-v0.1|25 external-service boundary contracts]] approved at working scope (D-634). No provider due diligence, product tests or development are claimed.

**D-634:** [[academy-external-service-boundary-approval-v1.0|External-service boundaries approved at working scope]]; [[academy-adversarial-assurance-scenarios-batch-v0.1|25 adversarial assurance scenarios]] approved at working scope (D-635) and unexecuted. No security certification, product tests or development are approved.

**D-635:** [[academy-adversarial-assurance-approval-v1.0|Adversarial assurance scenarios approved at working scope]]; [[academy-reconciliation-playbooks-batch-v0.1|25 reconciliation playbooks]] approved at working scope (D-636), with unexecuted probes. No live repair, product tests or development are authorised.

**D-636:** [[academy-reconciliation-playbooks-approval-v1.0|Reconciliation playbooks approved at working scope]]; [[academy-logical-api-message-contracts-batch-v0.1|25 logical API message contracts]] approved at working scope (D-637). No protocol, product tests or development are authorised.

**D-637:** [[academy-logical-api-message-contracts-approval-v1.0|Logical API message contracts approved at working scope]]; [[academy-service-handler-algorithms-batch-v0.1|25 service-handler algorithms]] approved at working scope (D-638). No implementation, product tests or development are authorised.

**D-638:** [[academy-service-handler-algorithms-approval-v1.0|Service-handler algorithms approved at working scope]]; [[academy-postgresql-integrity-design-batch-v0.1|25 PostgreSQL integrity strategies]] approved at working scope (D-639). Expiry-at-commit proof, physical choices and verification remain open; no development is authorised.

**D-639:** [[academy-postgresql-integrity-design-approval-v1.0|PostgreSQL integrity strategies approved at working scope]]; [[academy-database-concurrency-schedules-batch-v0.1|25 database concurrency schedules]] approved at working scope (D-640) and unexecuted. Expiry-at-commit proof remains open; no development is authorised.

**D-640:** [[academy-database-concurrency-schedules-approval-v1.0|Database concurrency schedules approved at working scope]]; [[academy-temporal-decision-evidence-contracts-batch-v0.1|25 temporal decision and evidence contracts]] approved at working scope (D-641). Commit-time proof remains open; D-646 later decides the D-604 calendar; no development is authorised.

**D-641:** [[academy-temporal-decision-evidence-contracts-approval-v1.0|Temporal decision and evidence contracts approved at working scope]]; [[academy-human-assessment-decision-evidence-batch-v0.1|25 human assessment decision-evidence contracts]] approved at working scope (D-642). No live assessment, product tests or development are authorised.

**D-642:** [[academy-human-assessment-decision-evidence-approval-v1.0|Human assessment decision evidence approved at working scope]]; [[academy-notice-content-contracts-batch-v0.1|25 notice content contracts]] approved at working scope (D-643); illustrative copy and sending remain unapproved. Wording, providers and sending are not approved; no development is authorised.

**D-643:** [[academy-notice-content-contracts-approval-v1.0|Notice content contracts approved at working scope]]; [[academy-retrieval-projection-contracts-batch-v0.1|25 retrieval projection contracts]] drafted. No source admission, provider, product tests or development are authorised.

**D-644:** [[academy-consolidation-handoff-direction-v1.0|Focused consolidation direction]]; [[academy-non-frontend-consolidation-handoff-baseline-v0.1|34-item handoff crosswalk and 25 gap groups]] drafted. Frontend/infrastructure discussions can begin when useful; detailed approval and the Founder development green flag remain separate.

**Current focused round:** [[academy-consolidation-baseline-approval-v1.0|D-645]] approves the consolidation baseline as a planning aid. [[academy-identity-commercial-decision-packet-v0.1|Identity and commercial decision packet]] proposes identity/commercial flows. D-646 subsequently decides the D-604 calendar; D-647 holds affected redemption pending enforceable proof. Other proposals, P35, final design and development remain unapproved.

**Latest Founder decisions:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646 India-calendar pre-start credit]] and [[academy-credit-redemption-capability-hold-decision-v1.0|D-647 affected redemption hold]]. Trusted removal evidence and D-605 enforcement remain open; neither decision approves P35, final design or development.

**D-648 focused round:** [[academy-identity-commercial-packet-approval-v1.0|Identity/commercial packet working approval]]; [[academy-learning-persona-privacy-handoff-v0.1|learning, assessment, persona and privacy handoff]] and [[academy-communications-event-coverage-handoff-v0.1|communications event crosswalk]] drafted. D-647 hold remains; P35, final design, providers and development are not approved.

**D-649 checkpoint:** [[academy-learning-persona-privacy-handoff-approval-v1.0|Previous handoff approved at working scope]]. [[academy-founder-discussion-handoff-v0.1|Founder discussion handoff]] and [[academy-communications-remaining-event-reconciliation-v0.1|24-event reconciliation]] drafted; P35 remains separately unapproved, D-647 hold remains and no development is authorised.

**D-650:** [[academy-founder-discussion-handoff-approval-v1.0|Founder approved]] the [[academy-founder-discussion-handoff-v0.1|working discussion handoff]]. Frontend and infrastructure discussions may begin; further authoring, detailed item review, P35 and the separate development green flag remain open.
