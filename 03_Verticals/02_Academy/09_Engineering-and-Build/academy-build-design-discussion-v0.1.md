---
title: "Academy — Build Design Discussion: A Practical Starting Shape"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-component-specification-authoring-plan-v1.0]]", "[[academy-authoring-tracker-v0.1]]", "[[academy-system-and-component-architecture-v1.1]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]", "[[academy-open-decision-brief-environments-v1.0]]", "[[academy-open-decision-brief-models-v1.0]]", "[[academy-open-decision-brief-privacy-data-v1.0]]", "[[academy-test-and-readiness-gate-plan-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/academy-build-design-discussion-v0.1.md"
tags: [academy, build-design, discussion, decision-preparation, draft]
---

# Build design discussion: a practical starting shape

> **Discussion and recommendation, not a technology decision or permission to build.** The Founder approved the 20-file component/data/contract working cohort at its stated logical scope (D-460–461), then asked to proceed. This paper supports the requested build-design discussion. Approval of prior requirements does not approve the recommendations below, a physical schema, local setup, live service, development or release.

## 1. Where we are

Programme files and tutor scripts are complete, locked inputs. The selected cohort covers all 26 component responsibilities in 11 component documents, five logical data dictionaries and four logical contract groups. This is **20 approved documents in the working cohort**, not proof of an exhaustive requirements audit. Data dictionaries describe logical facts and boundaries, not an approved physical database schema; operation contracts describe logical handoffs, not final API schemas. Some decisions, such as expiry precision and privacy retention, remain open.

The next useful conversation is **how to turn those requirements into a manageable build design**, not another programme-source review. Actual unresolved conflicts and material gaps must still be handled properly; they are not dismissed by a file count.

## 2. Existing directions — do not re-decide as open

- Fresh build; old Academy code/legacy ADRs are historical by default. Preserve existing user/enrolment obligations for a separately authorised continuity assessment; do not copy production data into development.
- AWS-first and cost-conscious; fresh **local PostgreSQL** is the direction. Other data stores can be justified. Production RDS versus Aurora and infrastructure topology remain open.
- Apply approved policies in PostgreSQL for protected data held there, plus **independent controls for files, tools, APIs and actions**. No prompt, model or persona charter is an enforcement boundary. Validate isolation rather than assuming it.
- S3 is intended for approved files/audio; India is the learner-data storage and AI-processing target. The US/EU exception is for fictional educational project processing, not a general exception for learner data.
- Persona, model, service credential, human and organisation are distinct. Every protected handoff is independently authorised; denial routing, minimised trace and Founder pause/restart must survive the design.
- Existing programme and tutor-script content is not silently rewritten. Local development and later release have separate authority, evidence and human decisions.

## 3. First design choice: how many deployable pieces?

| Option | Plain-English meaning | Benefits | Risks / cost |
|---|---|---|---|
| **A. Modular application — recommended starting hypothesis** | One primary application with clearly separated internal modules and independently enforced boundaries; add a separate worker or service only when a real need is demonstrated. | Fewer moving parts, simpler local setup and debugging; lower coordination burden for a small team. | A coding mistake can cross module boundaries unless policies are enforced in PostgreSQL and independently at files/tools/actions. One deployment can affect multiple capabilities; pause scopes and isolation must be designed and tested. |
| **B. Multiple services from the start** | Split capability groups into separately deployed applications communicating over interfaces. | Independent scaling and isolation are possible where correctly engineered. | More infrastructure, security boundaries, operational effort, latency and failure cases; separate services do not automatically guarantee security. |
| **C. Decide after a bounded prototype** | Define a minimal local, synthetic-data experiment before choosing topology. | Can test developer experience and selected boundary assumptions. | Requires separately authorised environment/development, time and explicit pass/fail criteria; a prototype is not production proof. |

**Recommendation:** A as the starting design direction, not a final deployment plan. Keep clear internal boundaries for identity/policy, programme/entitlement, learning/content, assessment, persona coordination and trace/safety. A logical component is not necessarily a separate process, database or repository; use separate components where evidence requires. The stronger safeguard is independently enforced permissions and tests, not a diagram or number of services.

## 4. Other design choices to discuss next

| Decision | What is already known | Decision still needed / useful evidence |
|---|---|---|
| **Repository boundaries** | Tutor repo may broaden into a persona repository; no rename or creation is authorised. Legacy repo topology is not binding by default. | Decide how Academy application, shared persona capabilities and vault remain separated; inspect current repositories only under the relevant authority. Prevent secrets or learner data entering Git. |
| **Application stack and interfaces** | Logical contracts exist; no specific frontend/backend framework, API protocol or job system has been approved. | Compare practical options against developer capacity, maintainability, independent permission checks and cost. Decide concrete contracts and error/idempotency mechanisms, not merely product names. |
| **Physical data design** | Five approved dictionaries define logical facts, lifecycle and safeguards; local PostgreSQL direction is settled. | Specify actual tables, keys, constraints, transaction boundaries and RLS/context design after choosing the design approach. Do not turn logical facts into unrestricted collection or invent retention periods. |
| **Identity and account security** | Human, persona and service identities are separate; Cognito production choice is open. | Select trusted local testing and eventual identity mechanisms; resolve email verification/recovery and privileged access without weakening account isolation. |
| **Models, files and external services** | S3 is intended for files; provider/model choices and terms are not production-approved; Razorpay is a direction. | Select per task only after location, privacy, rights, costs and applicable testing. Independently assess fallback; no provider training on learner data without explicit approval. |
| **Existing users and production continuity** | Existing learner/enrolment obligations must be preserved; billing snapshots are not resource inventory. | Authorise an appropriately scoped, read-only inventory later, then decide migration/continuity separately. No production credentials or data needed for the initial design discussion. |
| **Readiness and operational evidence** | Candidate checks and initial gate plan exist but have not been executed or passed. | Once requirements and design are sufficiently specified, agree development-readiness files and approval; security/retention review, audio rights, human capacity, operational tests and release remain separately gated. |

## 5. Suggested sequence after this discussion

1. Decide the initial **application shape** and repository boundaries; keep implementation and environment creation separately unauthorised.
2. Turn the approved logical dictionaries and contracts into a **specific build design**: boundaries, physical data/permission approach, interfaces, error/concurrency handling, local synthetic-data strategy and choices that require further Founder or qualified decisions. Do not change locked requirements without controlled approval.
3. Agree which remaining authoring and decisions are needed for the **first development slice**; author the development-readiness package and ask for the appropriate decision. The 20-file cohort is not itself proof the whole design is finished.
4. Only after explicit authority, configure the local environment and begin development. Production access, migration, model/provider use, learner use, prepared audio and release require their own decisions and evidence.

The separate [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|earlier AG learner-assessment proposal]] and [[academy-a11-authority-followup-batch-v0.1|PR #648 review draft]] remain pending; neither is silently approved here. No expert security/legal review, test, real-data access or external-system action is claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Prepared an initial build-shape discussion and practical decision sequence; no build decision or environment action. |
