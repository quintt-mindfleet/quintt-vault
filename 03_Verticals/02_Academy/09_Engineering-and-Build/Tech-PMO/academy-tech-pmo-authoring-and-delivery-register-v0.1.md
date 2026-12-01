---
title: "Academy Tech PMO — Authoring and Delivery Register"
version: "0.1"
status: draft
---

# Academy Tech PMO: authoring and delivery register

> Working planning baseline. Founder approved the documentation hierarchy, two-repository direction and selected logical boundaries, not the completed detailed designs, development sequence, infrastructure, packages or release. No development or test has been performed by creating this register.

The [[academy-tech-pmo-executive-dashboard-v0.1|executive dashboard]] summarises the category counts in §2. This register is the detailed record. **Update both on every meaningful authoring or decision action:** record evidence and status here; reconcile dashboard category counts, decisions, blockers and next actions. A change to scope or classification changes the denominator visibly; do not manufacture progress.

## 1. Classification and measurement

One row is one planning item, not a requirement, repository, implementation task or test. Inventory is provisional and must be mapped to the full approved Academy scope before its completeness can be asserted. Authoring statuses are mutually exclusive: **Not started**, **In progress**, **In review**, **Approved**, **Blocked**. A row is Approved only when its defined design and evidence are explicitly approved; approving its folder or a high-level direction alone is not enough. Revisions and approval evidence belong in the row or a linked record. Category counts include all rows. Percentages are intentionally withheld until the inventory and counting method are reviewed. Blockers can also be recorded as dependencies without making an item Blocked unless work cannot proceed.

## 2. Categorised authoring register

### Academy

| ID | Design / authoring item | Status | Evidence / dependency / next action |
|---|---|---|---|
| BD-A01 | Academy build overview and full-scope trace | In progress | Founder approved the documentation hierarchy and initial platform/repository directions; draft and scope the overview, then map approved requirements. |
| BD-A02 | Shared platform boundaries, reuse and integration | In progress | [[academy-platform-expansion-first-discussion-batch-v0.1|Five-group platform discussion draft]] maps cross-boundary design questions; detailed interfaces and approvals remain. |
| BD-A03 | Whole-scope design dependencies and decisions | In progress | [[academy-platform-expansion-first-discussion-batch-v0.1|Five-group platform discussion draft]] identifies cross-domain and infrastructure dependencies; whole-scope completeness not verified. |

### Platform · Apps

| ID | Design / authoring item | Status | Evidence / dependency / next action |
|---|---|---|---|
| BD-APP01 | Frontend | In progress | [[academy-tech-choice-frontend-runtime-v0.1|Runtime comparison draft]] only; Founder-led visual/interaction design has not started and no frontend stack is selected. |
| BD-APP02 | API | In progress | [[academy-build-api-operation-envelope-matrix-v0.1|Operation envelope and outcome matrix]] drafted; completion, detailed design and approval remain open. |
| BD-APP03 | Workers and background execution | In progress | [[academy-build-workers-dispatch-recovery-v0.1|Working draft]] prepared; completion, detailed design and approval remain open. |

### Platform · Modules

| ID | Design / authoring item | Status | Evidence / dependency / next action |
|---|---|---|---|
| BD-M01 | Auth | In progress | [[academy-build-auth-context-policy-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-identity-role-assignment-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-auth-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M02 | Persona | In progress | [[academy-build-persona-work-orchestration-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-persona-task-policy-review-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-persona-review-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M03 | Curriculum | In progress | [[academy-build-curriculum-publishing-retrieval-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-content-version-retrieval-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-content-learning-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M04 | Learning | In progress | [[academy-build-learning-progress-experience-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-content-version-retrieval-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-content-learning-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M05 | Organisations | In progress | [[academy-build-organisation-entitlement-lifecycle-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-organisation-invitation-transitions-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-org-invitation-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M06 | Entitlements | In progress | [[academy-build-organisation-entitlement-lifecycle-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-entitlement-clocks-credit-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-entitlement-credit-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M07 | Payments | In progress | [[academy-build-payment-communications-recovery-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-order-payment-external-events-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-payment-notice-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M08 | Assessment | In progress | [[academy-build-assessment-qualification-handoffs-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-human-assessment-qualification-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-assessment-evidence-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M09 | Qualifications | In progress | [[academy-build-assessment-qualification-handoffs-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-human-assessment-qualification-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-assessment-evidence-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M10 | Communications | In progress | [[academy-build-payment-communications-recovery-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-order-payment-external-events-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-payment-notice-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M11 | Governance | In progress | [[academy-build-governance-support-safety-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-support-oversight-recovery-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-support-safety-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |
| BD-M12 | Support | In progress | [[academy-build-governance-support-safety-v0.1|Connected pillar draft]] approved at working scope (D-557); complete detailed interfaces, verification and design approval remain open. [[academy-build-support-oversight-recovery-detail-v0.1|Operation-level draft]] approved at stated working scope (D-559); complete detailed design remains open. [[academy-build-support-safety-operation-record-policy-trace-v0.1|Operation-record-policy trace]] approved at stated working scope (D-561); detailed completion remains open. |

### Platform · Packages

| ID | Design / authoring item | Status | Evidence / dependency / next action |
|---|---|---|---|
| BD-P01 | Contracts and inter-module interfaces | In progress | [[academy-cross-domain-contract-packs-approval-v1.0|Eight contract packs]] approved at working scope (D-562); protocol, completeness and final design approval remain open. |
| BD-P02 | Shared technical utilities | In progress | [[academy-build-shared-utilities-dependency-boundaries-v0.1|Shared utilities and dependency boundaries draft]]; package/library choices and detailed approval remain open. |

### Platform · Data and delivery foundations

| ID | Design / authoring item | Status | Evidence / dependency / next action |
|---|---|---|---|
| BD-F01 | Database, ownership, migrations and development data | In progress | [[academy-record-integrity-design-packs-approval-v1.0|Eight record-integrity packs]] approved at working scope (D-563); physical schema, enforcement and final approval remain open. |
| BD-F02 | Automated test design and evidence | In progress | [[academy-build-cross-domain-verification-cases-v0.1|26 candidate checks]] approved as working candidates (D-560), unexecuted; [[academy-task-verification-planning-batch-approval-v1.0|Eight further scenario packs]] approved at working scope (D-565), unexecuted; complete verification design remains open. |
| BD-F03 | Local tooling and developer workflow | Not started | Founder reports Intel Mac, OrbStack, PostgreSQL, pgAdmin, 1Password, Git, VS Code and OpenCode; validate without changing installed services. |
| BD-F04 | Dependency and package manifest with versions | In progress | [[academy-tech-dependency-candidate-register-v0.1|Candidate registry snapshot]] is not a selected manifest or version pin; full dependency/compatibility review remains. |
| BD-F05 | Protected files, curriculum publishing and retrieval | In progress | [[academy-build-data-content-learning-integrity-v0.1|Content, asset and retrieval record draft]]; S3 direction for suitable cloud files; pgvector, provider, independent enforcement and retention remain open. |

### Infra

| ID | Design / authoring item | Status | Evidence / dependency / next action |
|---|---|---|---|
| BD-I01 | Cloud environments and boundary requirements | Not started | Define scope, approved inputs, dependencies, design, verification and approval evidence. |
| BD-I02 | Identity and access infrastructure | Not started | Define scope, approved inputs, dependencies, design, verification and approval evidence. |
| BD-I03 | Networking, data and application infrastructure | Not started | Define scope, approved inputs, dependencies, design, verification and approval evidence. |
| BD-I04 | Observability, recovery and operating controls | Not started | Define scope, approved inputs, dependencies, design, verification and approval evidence. |
| BD-I05 | Infrastructure policies, tests and deployment | Not started | Define scope, approved inputs, dependencies, design, verification and approval evidence. |

### Tech PMO

| ID | Design / authoring item | Status | Evidence / dependency / next action |
|---|---|---|---|
| TP-01 | Authoring inventory and category status baseline | In progress | Draft inventory only; validate full-scope mapping and dashboard reconciliation. |
| TP-02 | Canonical implementation and test sequence | In progress | [[academy-platform-contracts-data-verification-batch-v0.1|Working draft]] prepared; completion, detailed design and approval remain open. |
| TP-03 | Decision, ADR, change and future handoff process | In progress | [[academy-tech-pmo-adr-handoff-process-proposal-v0.1|ADR and handoff process proposal]] drafted; authority, emergency process and final approval remain open. |
| TP-04 | Development readiness and Founder approval package | Not started | Define scope, approved inputs, dependencies, design, verification and approval evidence. |

### App lifecycle sub-clusters

These rows provide a second view of the three existing Apps authoring items above; **do not add them to category totals**. Approval, development and test status are separate dimensions, not authoring status counts. A detailed implementation/test inventory will be added once designed, and the dashboard must reflect the same facts.

| Sub-cluster | Authoring | Detailed design approval | Development | Test execution |
|---|---|---|---|---|
| Frontend (BD-APP01) | In progress (runtime comparison only) | Not submitted | Not started | Not started |
| API (BD-APP02) | In progress | Not submitted | Not started | Not started |
| Workers (BD-APP03) | In progress | Not submitted | Not started | Not started |

### Module lifecycle sub-clusters

These rows restate the existing module items; they are **not additional counted inventory**. The working pillar and operation batches were approved under D-557 and D-559; detailed designs remain in progress and have not been submitted as complete. All implementation and test statuses are not started.

| Sub-cluster | Authoring | Design approval | Development | Test execution |
|---|---|---|---|---|
| Auth (BD-M01) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Persona (BD-M02) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Curriculum (BD-M03) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Learning (BD-M04) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Organisations (BD-M05) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Entitlements (BD-M06) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Payments (BD-M07) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Assessment (BD-M08) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Qualifications (BD-M09) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Communications (BD-M10) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Governance (BD-M11) | In progress | Working batches approved; detailed pending | Not started | Not started |
| Support (BD-M12) | In progress | Working batches approved; detailed pending | Not started | Not started |

## 3. Decision and dependency register

| ID | Topic | State | Owner / next action |
|---|---|---|---|
| TD-01 | Platform and Infra repositories; local Quint-Academy umbrella; vault separate | Founder direction approved | Document exact repo ownership, names, access and release coordination before creation. |
| TD-02 | Approved app/module/package folder shape and additional business module responsibilities | Founder direction approved | Map full scope and define interfaces, ownership and permitted access. Folder isolation alone is not a security boundary. |
| TD-03 | Modular platform, initial single PostgreSQL database with logical ownership | Founder direction approved | Design safeguards, schema, migrations and transaction boundaries; no unrestricted cross-module access. |
| TD-04 | Curriculum content in database, reviewed and published versions | Founder direction approved | Define authoring, approval, publication, version, withdrawal and protected access workflows. |
| TD-05 | S3 direction for suitable cloud files; local OrbStack and pgAdmin | Founder direction / reported local tools | Decide architecture, security, local settings, permissions, exact services and versions after requirements. No local resources have been created. |
| TD-06 | pgvector, embedding model, indexing lifecycle, provider and permitted source scope | Open | Discuss full-scope needs, privacy, approved access, version consistency, local and AWS support, cost and fallback before selection. |
| TD-07 | Stack, frameworks, package versions and dependency plan | Open | Compare against full scope, Intel local machine, maintainability and security; plan packages before build, with controlled changes. |
| TD-08 | Exact sequence, ADR authority, approvals, emergency and test-failure handling | Open | Author canonical plan and change control; Founder approval of completed Tech PMO is development green flag. |
| TD-36 | Cross-cutting quality requirements | Founder approved working scope (D-580) | [[academy-quality-requirements-batch-approval-v1.0|Approval]] sets no targets or passed tests. [[academy-logical-record-models-batch-v0.1|Eight logical record models]] remain draft. |
| TD-35 | Persona interaction discussion briefs | Founder approved conceptual discussion scope (D-579) | [[academy-persona-interaction-batch-approval-v1.0|Approval]] selects no UI or new authority. [[academy-quality-requirements-batch-approval-v1.0|Eight quality packs]] approved at working scope under D-580. |
| TD-34 | Access boundary example packs | Founder approved working scope (D-578) | [[academy-access-examples-batch-approval-v1.0|Approval]] creates no permission grants. [[academy-persona-interaction-batch-approval-v1.0|Eight persona briefs]] approved at discussion scope under D-579. |
| TD-33 | Data lifecycle designs | Founder approved working scope (D-577) | [[academy-data-lifecycle-batch-approval-v1.0|Approval]] selects no retention, schema or legal basis. [[academy-access-examples-batch-approval-v1.0|Eight access example packs]] approved at working scope under D-578 and unexecuted. |
| TD-32 | Communications event detail packs | Founder approved working scope (D-576) | [[academy-communications-event-detail-batch-approval-v1.0|Approval]] selects no templates or providers; [[academy-data-lifecycle-batch-approval-v1.0|eight data lifecycle designs]] approved at working scope under D-577. |
| TD-31 | Operational exception handling | Founder approved working scope (D-575) | [[academy-exception-handling-batch-approval-v1.0|Approval]] does not create live procedures or service commitments. [[academy-communications-event-detail-batch-approval-v1.0|Ten communications detail packs]] approved at working scope under D-576. |
| TD-30 | Cross-domain handoff details | Founder approved working scope (D-574) | [[academy-cross-domain-handoff-details-approval-v1.0|Approval]] selects no protocol or schema. [[academy-exception-handling-batch-approval-v1.0|Eight exception packs]] approved at working scope under D-575, unexecuted. |
| TD-29 | Technical option comparisons | Founder approved preparation scope (D-573) | [[academy-technical-options-batch-approval-v1.0|Approval]] selects no tools or stack. [[academy-cross-domain-handoff-details-approval-v1.0|Eight handoff details]] approved at working scope under D-574; examples remain unexecuted. |
| TD-28 | Logical transaction boundary designs | Founder approved working scope (D-572) | [[academy-transaction-boundaries-batch-approval-v1.0|Approval]] does not choose physical design or implementation. [[academy-technical-options-batch-approval-v1.0|Eight comparisons]] approved at preparation scope under D-573. |
| TD-27 | Cross-domain walkthroughs | Founder approved working scope (D-571) | [[academy-cross-domain-walkthrough-batch-approval-v1.0|Approval]] does not imply execution or exhaustive coverage. [[academy-transaction-boundaries-batch-approval-v1.0|Eight transaction designs]] approved at working scope under D-572. |
| TD-26 | Persona knowledge source designs | Founder approved working scope (D-570) | [[academy-persona-knowledge-source-batch-approval-v1.0|Approval]] does not admit data or select tools. [[academy-cross-domain-walkthrough-batch-approval-v1.0|Eight walkthroughs]] approved at working scope under D-571 and remain unexecuted. |
| TD-25 | Experience requirements discussion briefs | Founder approved discussion scope (D-569) | [[academy-experience-requirements-batch-approval-v1.0|Approval]] selects no screens or onboarding. [[academy-persona-knowledge-source-batch-approval-v1.0|Eight source-family designs]] approved at working scope under D-570; no data admission authorised. |
| TD-24 | Cross-domain lifecycle flows | Founder approved working scope (D-568) | [[academy-lifecycle-flows-batch-approval-v1.0|Approval]] is not exhaustive or execution authority. [[academy-experience-requirements-batch-approval-v1.0|Eight experience briefs]] are approved as discussion inputs under D-569; no frontend design selected. |
| TD-23 | Decision-readiness briefs | Founder approved preparation scope (D-567) | [[academy-decision-readiness-batch-approval-v1.0|Approval]] leaves individual decisions open. [[academy-lifecycle-flows-batch-approval-v1.0|Eight lifecycle flows]] are approved at working scope under D-568; no execution authorised. |
| TD-22 | Connected Tech PMO task packs | Founder approved working scope (D-566) | [[academy-tech-pmo-task-packs-approval-v1.0|Approval]] covers planning only. [[academy-decision-readiness-batch-approval-v1.0|Eight decision-readiness briefs]] are approved at preparation scope under D-567; no execution authorised. |
| TD-21 | Task and verification planning batch | Founder approved working scope (D-565) | Preserve [[academy-task-verification-planning-batch-approval-v1.0|approval]]; [[academy-tech-pmo-task-packs-approval-v1.0|eight further task packs]] approved at working scope under D-566; no test has run. |
| TD-20 | Technology and delivery decision briefs | Founder approved decision-preparation scope (D-564) | [[academy-technology-delivery-decision-batch-approval-v1.0|Approval]] selects no runtime, package, model, queue, cloud service or delivery sequence. [[academy-task-verification-planning-batch-approval-v1.0|task/verification batch]] approved at working scope under D-565; no final sequence or tests. |
| TD-19 | Record-integrity design packs | Founder approved working scope (D-563) | Preserve [[academy-record-integrity-design-packs-approval-v1.0|approval]]; [[academy-technology-delivery-decision-batch-approval-v1.0|technology/delivery briefs]] approved at decision-preparation scope under D-564; no stack or infrastructure choice selected. |
| TD-18 | Cross-domain contract packs | Founder approved working scope (D-562) | Preserve [[academy-cross-domain-contract-packs-approval-v1.0|approval]]; [[academy-record-integrity-design-packs-approval-v1.0|eight subsequent record-integrity packs]] are approved at working scope (D-563), with unexecuted checks. |
| TD-17 | Operation, record, policy and evidence traces | Founder approved working scope (D-561) | Apply [[academy-operation-record-policy-evidence-batch-approval-v1.0|approval]]; [[academy-cross-domain-contract-packs-approval-v1.0|eight subsequent contract packs]] are approved at stated working scope (D-562), with open decisions and unexecuted checks. |
| TD-16 | Contracts, integrity and verification batch | Founder approved working scope (D-560) | Preserve [[academy-contract-integrity-verification-batch-approval-v1.0|approval]], open decisions and unexecuted cases; [[academy-operation-record-policy-evidence-batch-approval-v1.0|next eight traces]] are approved at stated working scope under D-561; subsequent contract packs are approved at working scope under D-562; record packs approved at working scope under D-563. |
| TD-15 | Operation-level Platform design batch | Founder approved working scope (D-559) | Apply [[academy-operation-level-platform-design-batch-approval-v1.0|approval]]; [[academy-contract-integrity-verification-batch-v0.1|next eight-item batch]] is approved at working scope under D-560 with open requirements and unexecuted tests. |
| TD-14 | Role templates, reporting and persona recommendations | Founder approved direction (D-558) | Apply [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0|controlled decision]]; exact delegation matrix, rollout and implementation remain open. |
| TD-13 | Eight connected platform pillar drafts | Founder approved working scope (D-557); detailed design in progress | Apply [[academy-connected-platform-pillar-approval-decision-v1.0|approval]], resolve scoped technical and business decisions, then complete contracts, tests and full-scope trace. |
| TD-12 | AI-native pre-product experience and QUINT oversight | Founder direction approved (D-556) | Apply [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|controlled direction]]; detailed persona UI, permission enforcement, orchestration and agent scope remain open. |
| TD-11 | Working document location | Founder direction approved (D-555) | Hold current Academy-first redesign work within Academy; consider controlled functional relocation during later whole-vault redesign. |
| TD-10 | QUINT brand and MindFleet relationship | Founder name and relationship approved (D-554) | Apply [[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|internal brand hierarchy]]; technical layer design, visual voice, extra-T vertical terms and public adoption checks remain open. |
| TD-09 | Real outstanding business requirements, content/corpus permissions, continuity and release duties | Open | Resolve as design dependencies; do not treat grouped extraction closeout as exhaustive requirements or external optional review as mandatory pre-development gate. |

## 4. Delivery, verification and change registers

| Register | Current state | Required next |
|---|---|---|
| Canonical implementation sequence | Provisional draft below; not approved | Complete task-level dependencies, owners, evidence and cross-repo integration. Do not substitute planning phases for execution tasks. |
| Test and evidence | Not executed | Link applicable [[academy-test-and-readiness-gate-plan-v1.1|existing candidate gate plan]] and verification planning; define test environments, evidence, failures and acceptance without claiming passed tests. |
| ADR and change | Process not yet agreed | Define proposed change, impact, alternatives, decision authority, status, approved sequence updates and trace. A routine fix does not automatically require an architectural change; changes to approved design or sequence follow agreed control. |
| Blockers | No formal blocker yet recorded | Register actual blocking facts, impact, owner, due/review condition and linked decisions as identified. Open design is not automatically a blocker. |
| Handoff | Not authored | Preserve Founder/assistant/OpenCode relay, approved vault baseline, task boundaries, evidence and validation steps for the separate development chat. |

**Operation-level drafting:** [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]] approves the prior eight connected drafts at stated working scope; their tests are unexecuted and open choices remain. [[academy-contract-integrity-verification-batch-approval-v1.0|D-560]] approves the next eight-item batch at stated working scope; [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] approves eight further operation traces at working scope; [[academy-cross-domain-contract-packs-approval-v1.0|eight subsequent contract packs]] are approved at stated working scope (D-562); the record packs are approved at working scope under D-563; technology and delivery briefs are approved at decision-preparation scope under D-564; no stack is selected. These batches do not establish full-scope completeness.

**Technology and delivery preparation:** [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves the eight briefs as decision preparation, not a chosen stack, package versions or permission to install. [[academy-task-verification-planning-batch-approval-v1.0|D-565]] approves the verification packs and provisional sequence at planning scope; none has been executed and the sequence is not the development green flag. [[academy-tech-pmo-task-packs-approval-v1.0|D-566]] approves the eight task packs at working scope. [[academy-decision-readiness-batch-approval-v1.0|D-567]] approves the decision-readiness briefs at preparation scope; individual choices remain open. [[academy-lifecycle-flows-batch-approval-v1.0|D-568]] approves the lifecycle flows at working scope. [[academy-experience-requirements-batch-approval-v1.0|D-569]] approves the experience briefs as discussion inputs. [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]] approves source-family designs at working scope, with no ingestion authorised. [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]] approves eight walkthroughs at working scope, unexecuted. [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] approves logical transaction designs at working scope; [[academy-technical-options-batch-approval-v1.0|D-573]] approves technical comparisons at preparation scope; [[academy-cross-domain-handoff-details-approval-v1.0|D-574]] approves handoff details at working scope; [[academy-exception-handling-batch-approval-v1.0|D-575]] approves exception handling at working scope; [[academy-communications-event-detail-batch-approval-v1.0|D-576]] approves communications detail at working scope; [[academy-data-lifecycle-batch-approval-v1.0|D-577]] approves data lifecycle designs at working scope; [[academy-access-examples-batch-approval-v1.0|D-578]] approves access examples at working scope; [[academy-persona-interaction-batch-approval-v1.0|D-579]] approves persona briefs at discussion scope; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope; [[academy-logical-record-models-batch-v0.1|eight logical record models]] remain draft.

## 5. Provisional dependency sequence — not approved to execute

This is an authoring and future delivery planning skeleton, not an instruction to start development. It must be expanded to task-level steps, prerequisites, ownership, evidence, cross-repository revisions and parallel branches, then approved as one canonical Tech PMO sequence. Do not silently treat the order below as an approved build order.

| Order | Workstream / dependencies | Accountable planning role and verification |
|---|---|---|
| 1 | Trace the whole approved scope, unresolved business decisions and cross-cutting experience/security invariants; draft connected module boundaries. | Assistant prepares; Founder confirms decisions and scope. Preserve existing approved sources and genuine open items. |
| 2 | In parallel, develop API/worker/contract, database/policy, persona/learning/assessment and candidate verification designs. Complete developer-visible inputs, outputs, state changes and negative cases. | Assistant authors and reconciles; Founder reviews material decisions. No service or test is created. |
| 3 | Founder-participatory frontend experience and accessibility design proceeds against the same contracts and requirements; feed decisions back to the other streams. | Founder owns product choices; assistant prepares alternatives and traces changes. |
| 4 | Select stack, model/provider policies, packages and versions; derive local/AWS environments, security, data location, secrets, costs, delivery, backup and recovery from approved needs. Resolve genuine business and legal dependencies. | Founder decides; assistant prepares comparison and integration implications. No provider use implied. |
| 5 | Complete the Tech PMO: single task-level implementation and test order, explicit parallel work, repo ownership, prerequisites, ADR authority, evidence, rollback, gates and Founder/assistant/OpenCode handoff. | Assistant authors; Founder approves completed plan as the development green flag. |
| 6 | Only after the green flag, execute the approved dependency-aware sequence in the separate development chat; validate each task and record evidence; route changes to approved decisions or sequence through the agreed ADR process. | Founder relays; OpenCode implements; assistant independently validates. A test failure may require refinement and approved change. |
| 7 | Evaluate release independently against applicable security, privacy, human assessment, operational, data and product evidence; do not equate development progress with release approval. | Authorised humans review; Founder makes applicable release decisions. Optional external assurance remains deferred under D-550. |

### Task-level proposed delivery sequence — draft, not approved to execute

The table below is the **single working task sequence** for this Tech PMO. It extends, rather than adopts, the older [[academy-development-execution-backlog-v0.1|historical nine-task planning draft]]; that earlier file is an input, not a second live sequence. The Founder approved this sequence as a planning input under D-565, not as the final implementation order. All tasks are **proposed**, with no implementation, environments or tests started. IDs are planning identifiers and may be refined before the Founder approves the completed Tech PMO. Dependencies are minimum edges, not proof that the catalogue covers every atomic requirement. Explicit missing gates include approved full-scope requirements, frontend, stack/packages/providers, local/cloud design, ADR authority and Tech PMO green flag.

After the green flag, the Founder relays approved tasks to OpenCode for implementation and reports results; the assistant checks the relevant vault sources and validates evidence. Founder retains required decisions; no named external reviewer is imposed solely for optional assurance. Platform and Infra refer to the two **proposed** repositories, not existing code.

| ID | Intended outcome / repository | Minimum predecessors | Evidence to specify and verify later |
|---|---|---|---|
| DT-01 | Establish approved repository baselines and access controls / Platform + Infra | Completed design, Tech PMO Founder green flag, repo ownership/access decisions | Verified private repositories, branch protection and permitted identities; no legacy modification. [[academy-tech-task-pack-baselines-local-infra-v0.1|Task pack]]. |
| DT-02 | Set up reproducible local synthetic-data profile and secret references / Platform | DT-01; approved stack, package manifest and local design | Intel compatibility, isolated services, synthetic data, no credential values in Git; actual setup separately recorded. [[academy-tech-task-pack-baselines-local-infra-v0.1|Task pack]]. |
| DT-03 | Establish identity/account context and role templates / Platform | DT-02; approved identity/policy decisions | Candidate [[academy-candidate-execution-tests-identity-context-v0.1|identity/context checks]], including role/reporter privacy. [[academy-tech-task-pack-identity-policy-v0.1|Task pack]]. |
| DT-04 | Implement independent DB/policy and privileged-path protections / Platform | DT-02, DT-03; physical schema and trusted context approved | Direct DB, worker, pooled and privileged-path denial evidence; file/tool checks remain separate. [[academy-tech-task-pack-identity-policy-v0.1|Task pack]]. |
| DT-05 | Organisation verification, membership, seats and role delegation / Platform | DT-03, DT-04; delegation details approved | Scoped organisation, role-template provenance and negative tenant checks. [[academy-tech-task-pack-organisation-payment-invitations-v0.1|Task pack]]. |
| DT-06 | Order, payment evidence and reconciliation / Platform | DT-03, DT-04; approved payment terms/provider | [[academy-candidate-execution-tests-payment-dispatch-v0.1|Payment checks]], verified vs uncertain remote effects. [[academy-tech-task-pack-organisation-payment-invitations-v0.1|Task pack]]. |
| DT-07 | Programme eligibility, independent clocks and validity / Platform | DT-03, DT-04, DT-06; all relevant clock/evidence decisions; full AG completion-source integration at DT-19 | [[academy-candidate-execution-tests-entitlement-credit-v0.1|Clock checks]], direct/sponsored/bundle/FQP gates. [[academy-tech-task-pack-entitlement-credit-v0.1|Task pack]]. |
| DT-08 | Invitation issuance/acceptance and seat lifecycle / Platform | DT-05, DT-06, DT-07; notification interfaces agreed | [[academy-candidate-execution-tests-invitation-v0.1|Invitation checks]], 168h and concurrent seat/accept/expire boundaries. [[academy-tech-task-pack-organisation-payment-invitations-v0.1|Task pack]]. |
| DT-09 | Approved content versions, publishing and protected assets / Platform | DT-03, DT-04; content/asset/retrieval decisions | Published source lineage and independent DB/file/tool access checks. [[academy-tech-task-pack-curriculum-learning-v0.1|Task pack]]. |
| DT-10 | Learning progression and approved preview/eligibility / Platform | DT-07, DT-09 | [[academy-candidate-execution-tests-curriculum-learning-v0.1|Learning checks]], account/version continuity and no free teaching Tutor. [[academy-tech-task-pack-curriculum-learning-v0.1|Task pack]]. |
| DT-11 | Formal removal, progress weights and credit accounting / Platform | DT-05, DT-07, DT-10; credit expiry/consumption/valuation decisions | Exact weight thresholds, original expiries, FQP same-pathway and concurrent use evidence. [[academy-tech-task-pack-entitlement-credit-v0.1|Task pack]]. |
| DT-12 | Persona task, bounded handoffs, denial review and oversight / Platform | DT-03, DT-04, DT-09; approved models/tools and review flow | [[academy-candidate-execution-tests-persona-denial-v0.1|Persona checks]], every actual persona denial → Nex → Founder. [[academy-tech-task-pack-persona-safety-v0.1|Task pack]]. |
| DT-13 | Assessment submission and independent human review / Platform | DT-03, DT-04, DT-09, DT-10; evidence/assignment decisions | [[academy-candidate-execution-tests-assessment-v0.1|Assessment checks]], FDE actual run/test and human decision. [[academy-tech-task-pack-assessment-qualification-v0.1|Task pack]]. |
| DT-14 | Qualification/certificate and assigned role separation / Platform | DT-03, DT-04, DT-13; applicable FQP evidence rules | Completion/qualification/certificate distinct, role-specific authority and case safeguards. [[academy-tech-task-pack-assessment-qualification-v0.1|Task pack]]. |
| DT-15 | Support, protected trace, pause/restart and recovery / Platform | DT-03, DT-04, DT-12; support and operational decisions | [[academy-candidate-execution-tests-support-safety-v0.1|Safety checks]], sensitive access, immutable trace and Founder restart. [[academy-tech-task-pack-persona-safety-v0.1|Task pack]]. |
| DT-16 | Approved communications business events and dispatch / Platform | DT-04, DT-06, DT-08; templates/channels/providers independently approved | Permitted recipients, event evidence, idempotency and honest delivery uncertainty. [[academy-tech-task-pack-organisation-payment-invitations-v0.1|Task pack]]. |
| DT-17 | Founder-approved accessible frontend experience / Platform | Approved Founder-led frontend design; DT-03 and stable contract versions for integration | Persona-led and structured journeys, role context, keyboard/screen-reader/reduced-motion evidence; additional domain dependencies apply per journey. [[academy-tech-task-pack-experience-integration-release-v0.1|Task pack]]. |
| DT-18 | Non-production infrastructure and deployment controls / Infra | DT-01; approved infra/environment/access design | Reproducible environment, secrets references, scoped IAM, monitoring and recovery evidence; no production approval implied. [[academy-tech-task-pack-baselines-local-infra-v0.1|Task pack]]. |
| DT-19 | Integrate journeys and cross-repository revisions / Platform + Infra | DT-05–DT-18 as relevant to each full-scope journey | Versioned contracts and evidence across actor, content, payment, assessment and operations; no local/remote atomicity claim. [[academy-tech-task-pack-experience-integration-release-v0.1|Task pack]]. |
| DT-20 | Required security, privacy, recovery, accessibility and operational verification / Platform + Infra | DT-19; applicable approved test plans and environments | Negative direct DB/file/tool/privileged paths, restore, privacy and human review evidence; failed required checks block affected release. [[academy-tech-task-pack-experience-integration-release-v0.1|Task pack]]. |
| DT-21 | Separate release decision and operating handoff / Platform + Infra | DT-20; applicable legal, product, human assessment and operational gates | Authorised human reviews evidence; Founder decides applicable release; optional external assurance deferred under D-550. [[academy-tech-task-pack-experience-integration-release-v0.1|Task pack]]. |

**Parallelism:** after prerequisites and the green flag, domain work can proceed in parallel where their dependency edges do not overlap; frontend research/design is a planning activity before that flag, while implementation is not. Each parallel branch must pin compatible contract revisions and merge evidence before DT-19. This list does not authorise creating repositories, credentials, services or running code now; build task-level acceptance and remaining coverage before final PMO approval.

## 6. Gates and controls

Complete full-scope design and package planning, resolve material dependencies, prepare a coherent Tech PMO and obtain Founder approval **before development begins**. Development-time discoveries or test failures that require a change to an approved item or sequence must follow the agreed ADR/change process. No plan can guarantee every unknown in advance. Production access, real data, operations and release have separate controls; optional external assurance is deferred until successful traction under D-550 without waiving legal duties or independent human assessment. Preserve approved programme, persona, content, privacy and access safeguards. Local folder, repository and cloud resources have not been created by this document.
