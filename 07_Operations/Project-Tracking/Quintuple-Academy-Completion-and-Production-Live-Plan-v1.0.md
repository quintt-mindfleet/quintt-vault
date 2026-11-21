---
title: "Quintuple Academy — MVP Launch & Production-Live PMO Tracker"
type: pmo-delivery-tracker
status: active
version: v4.3
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod, engineer]
related:
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
  - "[[Academy-Auth-Migration-Plan-Cognito-v1.0]]"
  - "[[Academy-Frontend-Completion-Plan-v1.0]]"
  - "[[MindFleet-Academy-Platform-Technical-Status-v1.0]]"
  - "[[Archive/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0-pre-live-rebaseline-archive]]"
tags: [quintuple-academy, pmo, mvp-launch, production-live, kpi, delivery-governance]
---

# Quintuple Academy — MVP Launch & Production-Live PMO Tracker

> **Purpose.** This is the single executive PMO control document for Quintuple Academy. It answers:
> **Are we ready for the controlled AWS-only MVP launch? What is blocked? Who owns the next outcome?
> Are we ready for broader production-live rollout?**
>
> **Reading rule.** This file records decision-useful outcomes, KPIs, workstreams, gates, risks and
> evidence links. It does not reproduce branch, CI, audit, infrastructure-inventory or test detail.
> That material belongs in its owning technical record and is linked here only when it proves a PMO
> outcome.
>
> **Update cadence — decision-only.** Update this tracker only when a KPI or workstream is accepted,
> materially blocked, handed off, released, or needs a Founder decision. Do not update it for routine
> commits, reviews, static checks or intermediate investigation.

---

## 1. Executive Dashboard

### 1.1 Release model and current decision

| Stage | Business outcome | Current decision | RAG | Stage exit authority |
|---|---|---|---|---|
| **MVP Launch** | Controlled AWS-only Academy release with restricted HTTPS/Cognito QA and a Founder-approved named learner pilot. | **NO-GO — not launch-ready.** No MVP exit KPI is accepted. | 🔴 RED | Founder accepts all MVP exit criteria and authorises the named pilot. |
| **Production-Live** | Broader learner rollout after MVP/pilot evidence confirms product, security, support, monitoring and rollback readiness. | **NO-GO — not applicable until MVP Launch is accepted.** | ⚪ GREY | Separate Founder decision after reviewing named-pilot evidence. |

### 1.2 Launch dashboard

| Dashboard measure | Current state | RAG | PMO interpretation |
|---|---|---|---|
| **MVP exit KPIs accepted** | **1 of 9** | 🔴 RED | MVP-K01 is accepted as a source-only prerequisite. The remaining eight KPIs still prevent MVP Launch. |
| **Production-Live KPIs measured** | **0 of 4** | ⚪ GREY | Measurement starts only after the controlled MVP/pilot stage is accepted. |
| **Platform execution/safety contract** | **Source-only complete.** Schema-1 base contract is at `d15dcba2ff3bd477d099fea540ca5d2566600245`; the reviewed bundle coupon reservation extension is at `academy-platform/main` `ea54e3d1fad1cc4157e1d0347b144c81fb5dbc1a` with source CI validation. | 🟢 GREEN | Establishes source contracts only. It is not deployment, execution, coupon provisioning or runtime acceptance. |
| **Canonical execution readiness** | **Source-only accepted.** `academy-infra` PR #7 was independently accepted and merged at reviewed head `c72d09c9f6ceed76d58107ae8fac13b44483305f` (merge `ce8da74f00abc158bf6e436b71908f0847bc353f`). | 🟢 GREEN | Closes the MVP-K01 source prerequisite only. It does not authorise execution, deployment, AWS/database/secrets access, migration/bootstrap action or cutover. |
| **MVP-03/MVP-04 source tranche** | **Source-only merged and independently reviewed.** Cognito-only API/frontend and API-owned private-S3 source boundaries are merged; no active Supabase/Resend vendor runtime path was found in the reviewed API/frontend source scope. | 🟠 AMBER | Estate-wide configuration/deploy/runtime negative proof, Metabase RDS migration, bundle discovery and controlled AWS-path acceptance remain open. |
| **Scope control** | Complete core learner-journey frontend redesign is MVP-critical. Non-gate Analytics/Insights/Skills/certificate-summary/streak/recommendation expansion remains frozen. | 🟠 AMBER | The MVP redesign is limited to preview, authentication, onboarding, dashboard, catalogue, payment, enrolment, learning, FDE, certificate, profile/support and clear unavailable states. |
| **Current operational authority** | Existing EC2/Aurora learner product remains the protected production baseline. | 🟢 GREEN | Do not rebuild it from an empty synthetic schema or change it to fit incomplete local/CI reconstruction. |

### 1.3 Top launch blockers

| Priority | Blocker | Impact | Accountable workstream | Immediate decision-ready next step |
|---:|---|---|---|---|
| 1 | Estate-wide AWS-only negative proof remains incomplete. The Metabase Supabase reporting source needs a separately governed least-privilege RDS migration, and configuration/deploy/runtime evidence is absent. | MVP cannot be declared AWS-only. | MVP-03 | Approve and complete the Metabase RDS migration and the controlled negative-proof plan; source review alone is insufficient. |
| 2 | AWS-path integration remains incomplete. Bundle-payment source discovery, private-S3 runtime acceptance and controlled API/frontend target-flow evidence are open. | A learner-safe paid-flow pilot cannot be authorised. | MVP-04, MVP-06, MVP-07 | Complete the bounded bundle discovery and approved target-flow acceptance pack. |
| 3 | Cognito self-service registration/SES, free-preview entitlement, lesson-audio delivery, FDE controls and release operations have not passed integrated acceptance. | A learner-safe pilot cannot be authorised. | MVP-05, MVP-08 to MVP-12 | Close each defined exit KPI; no aggregate launch claim substitutes for a failed boundary. |

### 1.4 Current PMO position

- **Canonical execution readiness is complete at source level:** the schema-1 Platform contract and
  corrected Infra runner are accepted source-only records; the reviewed Cognito/private-S3 source tranche
  for MVP-03/MVP-04 is also merged.
- **No launch decision is currently requested.** The tracker remains at MVP **NO-GO** until the remaining
  exit criteria in Section 6 are accepted.
- **No source-only outcome implies runtime authority.** The accepted source records do not authorise
  deployment, cutover, migration/bootstrap execution, Local Mac execution, AWS/production/database/secrets
  access, data mutation or a claim of AWS-only negative proof.

---

## 2. PMO Status and KPI Rules

### 2.1 Status definitions

| Status | Meaning | RAG rule |
|---|---|---|
| **ACCEPTED** | Defined outcome and acceptance evidence are complete. | 🟢 GREEN |
| **IN DELIVERY** | Approved work is active and has no unowned launch-critical blocker. | 🟠 AMBER |
| **VALIDATION PENDING** | Implementation or baseline exists; required acceptance evidence is incomplete. | 🟠 AMBER |
| **BLOCKED** | A named dependency, decision or defect prevents progress. | 🔴 RED |
| **NOT STARTED** | Work has not entered an approved delivery/validation sequence. | 🔴 RED when launch-critical; ⚪ GREY when not yet applicable. |
| **FROZEN / DEFERRED** | Intentionally outside the current stage. | ⚪ GREY |

### 2.2 KPI governance rules

1. A KPI is **ACCEPTED** only when its defined evidence is complete and the accountable owner records
   the outcome. “Source exists”, “CI passed”, “configured”, or “works locally” is not acceptance unless
   it is the explicit KPI target.
2. Unknown evidence is never assumed positive. It remains **NOT STARTED**, **VALIDATION PENDING** or
   **BLOCKED**.
3. No percentage-complete metric is used for launch decisions. Stage readiness is determined by the
   binary exit criteria in Section 6.
4. Dates are added only after a responsible owner, dependency and evidence path are agreed. This PMO
   tracker does not manufacture delivery dates.
5. Razorpay is the sole intended external production exception. All other active production functionality
   at MVP must be AWS-owned.

---

## 3. MVP Launch KPI Scorecard

**MVP definition:** a controlled AWS-only launch with Cognito self-service sign-up/sign-in, onboarding,
dashboard and a free Cognito-preview entitlement for the first two AI Governance and FDE lessons; paid
Razorpay enrolment unlocks the applicable remaining learner path. It preserves payments, enrolment,
progress, identity, private lesson-audio delivery, capstone/viva and on-demand private certificates,
RDS tenant isolation, verified-subject binding, transaction-local authenticated RLS and database-authoritative
roles; exposes only the approved restricted HTTPS/Cognito QA boundary; and proceeds to a Founder-approved
named learner pilot.

| KPI | Target / exit measure | Current state | Status | RAG | Accountable owner | Next acceptance milestone |
|---|---|---|---|---|---|---|
| **MVP-K01** Canonical execution readiness | Platform schema-1 contract and an Infra runner that consumes real Platform artifacts are independently accepted. | **Source-only accepted.** Platform contract is at `d15dcba2ff3bd477d099fea540ca5d2566600245`; reviewed `academy-infra` PR #7 head `c72d09c9f6ceed76d58107ae8fac13b44483305f` merged as `ce8da74f00abc158bf6e436b71908f0847bc353f`. No runtime action occurred. | **ACCEPTED** | 🟢 | Academy Platform + `academy-infra` | Retain source evidence; execution remains disabled and requires separate Founder authorisation, if ever proposed. |
| **MVP-K02** AWS-only estate | No active Supabase/Resend runtime, package, endpoint, configuration, CI, deploy, credential or environment trace remains at cutover. | **Source baseline merged.** Reviewed API/frontend source has no active Supabase/Resend vendor runtime path; estate-wide configuration/deploy/runtime negative proof and Metabase RDS migration remain unaccepted. | **VALIDATION PENDING** | 🟠 | `academy-api` + `academy-frontend` + `academy-infra` | Complete approved configuration/removal, Metabase RDS migration, controlled negative proof and rollback boundary. |
| **MVP-K03** Identity and transactional email | Cognito self-service sign-up/sign-in, email verification/password reset and SES delivery are accepted with canonical identity binding, database-authoritative roles and no dual-auth path. | Cognito-only source exists; self-service registration and SES configuration have not passed controlled-cutover acceptance. | **VALIDATION PENDING** | 🟠 | `academy-api` + `academy-frontend` + `academy-infra` | Accept public Cognito registration/verification, sign-in/reset, SES delivery, identity binding and rollback. |
| **MVP-K04** Critical paid-learner flow | Free preview, payment, enrolment, identity, progress, certificate regeneration and supported recovery pass end-to-end on the AWS target. | **Source baseline merged.** Cognito-only and API-owned private-S3 boundaries are reviewed; bundle payment, preview entitlement and controlled AWS-target evidence remain incomplete. | **VALIDATION PENDING** | 🟠 | `academy-api` + `academy-frontend` | Complete the bundle/preview source train, then pass controlled end-to-end acceptance cases. |
| **MVP-K05** Data and authorisation boundary | Tenant isolation, verified-subject binding, transaction-local authenticated RLS and database-authoritative roles are accepted in target flows. | Aurora/RDS is the protected baseline; target-flow acceptance is incomplete. | **VALIDATION PENDING** | 🟠 | Academy Platform + `academy-api` + `academy-infra` | Execute accepted integration/authorisation evidence against the approved path. |
| **MVP-K06** Private certificates and assets | Certificates regenerate on demand to private S3; every asset path is authorised, short-lived where applicable, and exposes no bucket credential or unrestricted object path. | **Source baseline merged.** API-owned private-S3 boundaries are reviewed and fail closed for missing bucket configuration; delivery and denial behaviour remain unaccepted. No bulk Supabase Storage copy is permitted. | **VALIDATION PENDING** | 🟠 | `academy-api` + `academy-infra` | Accept private S3 certificate/asset delivery and denial behaviour. |
| **MVP-K07** FDE controlled delivery | Browser-local Pyodide Worker plus separate TypeScript Worker, paid/enrolled access, deterministic activity identity, evidence submission and guarded practice progress are accepted. | Required Worker-only and fail-closed control evidence is not accepted. | **NOT STARTED** | 🔴 | `academy-frontend` + `academy-api` | Validate Worker isolation, entitlement/access boundaries and exact QA-write exception. |
| **MVP-K08** Release operations and restricted QA | Immutable provenance, health/alerts, backup/restore, rollback and restricted HTTPS/Cognito QA are accepted. | API provenance is partly known; Tutor/Frontend provenance and the operational acceptance set are incomplete. | **NOT STARTED** | 🔴 | `academy-infra` + service owners | Produce an approved release, restore, rollback and restricted-QA evidence pack. |
| **MVP-K09** MVP go/no-go and named pilot | MVP-K01 to MVP-K08 are accepted; Founder explicitly approves restricted launch and named pilot learners. | No-go: prerequisite KPIs remain open. | **NOT STARTED** | 🔴 | Founder & MD | Review completed MVP exit pack and decide whether to name the pilot. |

### 3.1 MVP non-negotiable scope controls

| Control | PMO rule |
|---|---|
| **Identity** | Cognito public self-service sign-up/sign-in, email verification and password reset are permitted for MVP. No dual-auth, dual-issuer/token-acceptance or self-service migration from Supabase is permitted. |
| **Free preview** | A Cognito learner may access the allowlisted first two AI Governance and FDE lessons before payment. Preview never grants paid enrolment, certificate eligibility, capstone/viva completion or unrestricted FDE server-side progress. |
| **Certificates** | Regenerate on demand to private S3 only after the established paid/enrolled completion rule. Do not bulk-copy Supabase Storage. |
| **FDE** | Browser-local Worker execution only. A successful local run plus required evidence can advance guarded practice progress; it is not server-verified correctness, assessment, viva or certificate completion. |
| **QA writes** | Fail closed except for the dedicated Cognito learner, QA tenant and exact mapped FDE activities. |
| **Production access** | Arena browser QA is HTTPS API/Cognito only—never direct DB, service-role, broad production or secret access. |
| **Production mutation** | Requires explicit Founder approval, named rollback path and post-change verification. |

---

## 4. Production-Live KPI Scorecard

**Production-Live definition:** broader learner rollout after the controlled MVP/pilot has demonstrated
product correctness, secure access, support readiness, monitored operations and recoverability. The
Founder determines the observation window from evidence; there is no automatic 7-, 14- or 30-day
promotion rule.

| KPI | Target / exit measure | Current state | Status | RAG | Accountable owner | Next acceptance milestone |
|---|---|---|---|---|---|---|
| **PL-K01** Named-pilot critical-flow success | Every named pilot learner completes the approved applicable login, course, progress, FDE, certificate/asset and support checks. | Not measurable until MVP Launch and named-pilot approval. | **FROZEN / DEFERRED** | ⚪ | Founder + product/service owners | Founder approves named pilot after MVP-K01 to MVP-K09. |
| **PL-K02** Operational stability | No unresolved launch-critical incident; monitoring, alerting, support and rollback controls operate as approved throughout the Founder-determined observation window. | Not measurable until pilot begins. | **FROZEN / DEFERRED** | ⚪ | `academy-infra` + service owners | Begin pilot observation only after MVP acceptance. |
| **PL-K03** Security and authorisation integrity | No unapproved privileged, cross-tenant, direct-storage, direct-DB or out-of-scope QA-write access finding. | Not measurable until pilot evidence exists. | **FROZEN / DEFERRED** | ⚪ | `academy-api` + `academy-infra` | Review pilot evidence and security exceptions. |
| **PL-K04** Broader-rollout decision | Founder reviews MVP/pilot evidence and explicitly authorises or declines broader learner rollout. | No decision requested. | **FROZEN / DEFERRED** | ⚪ | Founder & MD | Receive complete pilot outcome pack. |

---

## 5. MVP Delivery Workstream Register

### 5.1 Source, migration and AWS-only integration

| ID | Deliverable / outcome | Accountable owner | Status | RAG | Dependency or blocker | Next decision-ready milestone |
|---|---|---|---|---|---|---|
| **MVP-01** | Platform schema-1 execution/safety contract | Academy Platform | **ACCEPTED — source only** | 🟢 | Does not authorise execution. | Maintain canonical contract; hand off to Infra runner correction. |
| **MVP-02** | Infra runner consumes schema-1 contract and real Platform artifacts | `academy-infra` | **ACCEPTED — source only** | 🟢 | PR #7 was independently accepted and merged at reviewed head `c72d09c9f6ceed76d58107ae8fac13b44483305f`; no runtime action occurred. | Retain source evidence; do not execute or deploy without separate Founder approval and all applicable gate evidence. |
| **MVP-03** | Estate-wide removal proof for active Supabase/Resend traces | `academy-api` + `academy-frontend` + `academy-infra` | **VALIDATION PENDING — source only** | 🟠 | Reviewed source tranche removed active API/frontend Supabase/Resend vendor paths; estate-wide config/deploy/runtime proof and Metabase RDS migration remain open. | Approved Metabase RDS migration, negative-proof and rollback evidence pack. |
| **MVP-04** | AWS-path API/frontend integration | `academy-api` + `academy-frontend` + `academy-infra` | **IN DELIVERY — source only** | 🟠 | Cognito-only and private-S3 source boundaries are merged; bundle-payment discovery and controlled AWS-path integration evidence remain incomplete. | Bounded bundle discovery followed by an integrated changed-flow acceptance pack. |

### 5.2 Identity, commerce and learner continuity

| ID | Deliverable / outcome | Accountable owner | Status | RAG | Dependency or blocker | Next decision-ready milestone |
|---|---|---|---|---|---|---|
| **MVP-05** | Cognito self-service registration/sign-in, verification/password-reset and SES delivery acceptance | `academy-api` + `academy-frontend` + `academy-infra` | **IN DELIVERY** | 🟠 | Public registration, verification, canonical identity binding, reset, SES delivery and rollback must be proven without dual auth. | Controlled Cognito/SES browser and API acceptance. |
| **MVP-06** | Paid learner critical-flow acceptance: payment, enrolment, identity, progress and recovery | `academy-api` + `academy-frontend` | **NOT STARTED** | 🔴 | AWS-target end-to-end flow is unaccepted. Razorpay remains the sole external exception. | Controlled test transaction and authoritative readback. |
| **MVP-07** | Certificate regeneration and learner support recovery | `academy-api` + `academy-frontend` + `academy-infra` | **NOT STARTED** | 🔴 | Requires private-S3 authorization and supported recovery path. | On-demand certificate and recovery acceptance. |

### 5.3 Security, assets and FDE controls

| ID | Deliverable / outcome | Accountable owner | Status | RAG | Dependency or blocker | Next decision-ready milestone |
|---|---|---|---|---|---|---|
| **MVP-08** | RDS tenant/role/RLS acceptance in target flows | Academy Platform + `academy-api` + `academy-infra` | **VALIDATION PENDING** | 🟠 | Baseline exists; integrated target evidence remains incomplete. | Accepted tenant-isolation, verified-subject and transaction-local RLS proof. |
| **MVP-09** | Private S3 certificate and asset authorisation | `academy-api` + `academy-infra` | **NOT STARTED** | 🔴 | No accepted private delivery/denial proof. | Authorised delivery, no-direct-bucket and restore evidence. |
| **MVP-10** | FDE browser Worker delivery and guarded practice progression | `academy-frontend` + `academy-api` | **NOT STARTED** | 🔴 | Worker isolation, entitlement boundary, evidence and exact QA exception unaccepted. | Controlled learner and QA-path acceptance. |
| **MVP-11** | Approved English/Tamil lesson-audio delivery for the declared AI Governance and FDE launch content | `academy-api` + `academy-frontend` + `academy-infra` | **IN DELIVERY** | 🟠 | Approved assets are being produced/uploaded; manifest validation, private authorised delivery, language/lesson mapping and text-first unavailable state remain unaccepted. | Accept the approved launch manifest and private learner delivery/denial evidence. |

### 5.4 Release assurance and MVP decision

| ID | Deliverable / outcome | Accountable owner | Status | RAG | Dependency or blocker | Next decision-ready milestone |
|---|---|---|---|---|---|---|
| **MVP-12** | Release provenance, observability, backup/restore and rollback | `academy-infra` + service owners | **NOT STARTED** | 🔴 | Tutor/Frontend provenance and accepted alarm/restore/rollback evidence are incomplete. | Approved release-control evidence pack. |
| **MVP-13** | Restricted HTTPS/Cognito QA and Founder browser acceptance | Founder + `academy-frontend` + `academy-api` | **NOT STARTED** | 🔴 | Depends on the relevant integrated MVP flows. | Founder browser acceptance with no direct DB/service-role access. |
| **MVP-14** | MVP go/no-go and named pilot | Founder & MD | **NOT STARTED** | 🔴 | MVP-K01 through MVP-K08 must be accepted. | Explicit Founder pilot authorisation naming the permitted learners. |

---

## 6. Stage-Gate Decision Matrices

### 6.1 MVP Launch go/no-go

| Gate | Required state | Current state | Decision |
|---|---|---|---|
| G-MVP-01 | MVP-K01 canonical execution readiness accepted | **Satisfied — source only.** Platform contract and reviewed Infra runner are accepted; execution remains disabled. | **SATISFIED** |
| G-MVP-02 | MVP-K02 AWS-only estate accepted | Source baseline merged; estate-wide configuration/deploy/runtime negative proof and Metabase RDS migration remain incomplete. | **NO-GO** |
| G-MVP-03 | MVP-K03 to MVP-K08 integrated product, security, FDE and operational KPIs accepted | Acceptance incomplete | **NO-GO** |
| G-MVP-04 | Restricted QA and Founder browser acceptance complete | Not started | **NO-GO** |
| G-MVP-05 | Founder explicitly approves named pilot | Not requested | **NO-GO** |

**MVP Launch decision:** **NO-GO.** No source merge, configuration claim or individual passing test can override an open mandatory gate.

### 6.2 Production-Live go/no-go

| Gate | Required state | Current state | Decision |
|---|---|---|---|
| G-PL-01 | MVP Launch accepted and named pilot authorised | MVP is no-go | **NO-GO** |
| G-PL-02 | Pilot critical-flow and support evidence complete | Not applicable yet | **NO-GO** |
| G-PL-03 | Operational/security/rollback evidence reviewed with no unresolved launch-critical gap | Not applicable yet | **NO-GO** |
| G-PL-04 | Founder explicitly authorises broader rollout | Not requested | **NO-GO** |

**Production-Live decision:** **NO-GO.** The observation duration is evidence-led and set by the Founder; it is not automatically time-based.

---

## 7. RAID Register

### 7.1 Risks and issues

| ID | Type | Statement | Stage impact | RAG | Owner | Control / next action |
|---|---|---|---|---|---|---|
| **RAID-01** | Closed issue — source only | Infra PR #7 schema-1 incompatibility was corrected, independently accepted and merged as source-only at `ce8da74f00abc158bf6e436b71908f0847bc353f`. | MVP Launch | 🟢 | `academy-infra` | Retain evidence; no execution, deployment or data action is authorised by closure. |
| **RAID-02** | Risk | API/frontend source paths were corrected, but Supabase/Resend traces may persist in estate configuration, deployment, reporting or runtime without an estate-wide negative proof. | MVP Launch | 🔴 | API, Frontend, Infra | Complete Metabase RDS migration and prove absence across configuration, CI/deploy, credentials, egress and runtime evidence. |
| **RAID-03** | Risk | Cognito/SES configuration could be mistaken for controlled public registration, identity/email or preview-entitlement acceptance. | MVP Launch | 🔴 | API, Frontend, Infra | Test single issuer, self-service registration/verification, reset, canonical identity, preview boundary, delivery and rollback paths. |
| **RAID-04** | Risk | Missing release provenance, restore or rollback evidence could turn a source change into an unsafe release. | MVP Launch and Production-Live | 🔴 | `academy-infra` | Establish immutable provenance, restore evidence, alerting and release rollback controls. |
| **RAID-05** | Constraint | Existing live EC2/Aurora learner product must be protected; empty-schema reconstruction and historical replay are prohibited. | Both stages | 🟠 | All delivery owners | Use the verified production baseline and focused changed-flow evidence only. |
| **RAID-06** | Scope control | Required core learner-journey redesign and lesson-audio delivery could expand beyond defined MVP flows. | MVP Launch | 🟠 | Founder + PMO | Limit work to the approved core learner journey and declared lesson-audio manifest; keep non-gate analytics expansion frozen. |

### 7.2 Active dependencies

| ID | Dependency | Needed by | Current state | Owner / decision required |
|---|---|---|---|---|
| **DEP-01** | Corrected schema-1 Infra runner | MVP-K01 and future execution-path assessment | **Accepted — source only** | `academy-infra` PR #7 independently reviewed and merged; no runtime authority conferred |
| **DEP-02** | Accepted AWS-only replacement/removal evidence | MVP-K02 | **Validation pending — source tranche merged** | Metabase RDS migration plus configuration/deploy/runtime negative-proof and rollback evidence |
| **DEP-03** | Controlled Cognito/SES and private-S3 acceptance | MVP-K03, MVP-K06, MVP-K09 | Not started | Cross-repository integrated delivery evidence |
| **DEP-04** | Approved release/rollback and restricted-QA path | MVP-K08, MVP-K09 | Not started | Founder approval only when a complete evidence pack is ready |
| **DEP-05** | Founder named-pilot decision | Production-Live measurement | Not requested | Must follow MVP go decision; no bulk learner action beforehand |

---

## 8. Decision Log

| ID | Date | Decision | Consequence / PMO control |
|---|---|---|---|
| **DEC-01** | 2026-11-13 | Platform PR #33, including PR #34, is accepted as source-only completion at `d15dcba2ff3bd477d099fea540ca5d2566600245`. | Recognise the canonical schema-1 contract as an MVP sub-deliverable only; it does not authorise runtime activity. |
| **DEC-02** | 2026-11-13 | Infra PR #7 must consume the Platform schema-1 contract; its schema-2/`entries[]` form is not mergeable. | Correct and independently review before any execution-path decision. |
| **DEC-03** | 2026-11-13 | Cognito is invite/password-reset only; no dual-auth, bulk reset or bulk invitation. | Individual learner activity is possible only after the named-pilot decision. |
| **DEC-04** | 2026-11-13 | Certificates regenerate on demand to private S3; no bulk Supabase Storage copy. | Private authorised delivery is an MVP exit boundary. |
| **DEC-05** | 2026-11-13 | FDE is Worker-based browser-local execution with guarded practice progression only. | No server execution/grading; QA writes fail closed except for the defined learner/tenant/activity exception. |
| **DEC-06** | 2026-11-13 | This tracker is rebuilt as the single PMO control document with two stages: MVP Launch and Production-Live. | Decision-only reporting; named-pilot observation duration is Founder-determined from evidence. |
| **DEC-07** | 2026-11-13 | Do not create a new archive copy of the superseded v3.31 tracker. | The prior pre-live archive remains historic provenance; v4.0 is the current PMO authority. |
| **DEC-08** | 2026-11-13 | `academy-infra` PR #7 was independently accepted and source-only merged at reviewed head `c72d09c9f6ceed76d58107ae8fac13b44483305f` (merge `ce8da74f00abc158bf6e436b71908f0847bc353f`). | MVP-02 and MVP-K01 source acceptance are recorded. No deployment, execution, AWS/database/secrets access, migration/bootstrap action, cutover or MVP launch decision is authorised. |
| **DEC-09** | 2026-11-13 | The independently reviewed MVP-03/MVP-04 source tranche was source-only merged: `academy-api` `ad2db2331b3b143e631243d6efe94db08d73e228`, `academy-frontend` `755d5448e86d2db7c84d77db4eada92ba6cea03c`, and `academy-infra` `7eed81d5166bed4699c5e8c2ef2e875d44ab2be3`. | Records source readiness only for Cognito/private-S3 boundaries and estate removal work. It does not accept MVP-K02/K04/K06, authorise runtime/configuration action, or close bundle discovery, Metabase RDS migration or negative-proof evidence. |
| **DEC-10** | 2026-11-13 | Founder rebaselined MVP around the complete core learner journey: Cognito self-service sign-up/sign-in, free Cognito preview of the first two AI Governance and FDE lessons, paid-path completion/certification, enterprise learner-journey redesign, approved English/Tamil lesson-audio delivery, Academy30 bundle, and Metabase RDS migration. | Supersedes invite-only and frontend-freeze assumptions. Razorpay remains the approved external exception; Supabase/Resend must be fully decommissioned. Preview never grants paid enrolment, certificate, capstone/viva or unrestricted FDE server-side progress. |
| **DEC-11** | 2026-11-13 | Platform bundle coupon reservation contract is source-only merged at `academy-platform/main` `ea54e3d1fad1cc4157e1d0347b144c81fb5dbc1a`; static and authorised ephemeral PostgreSQL CI validation passed. | The contract is ready for API/Frontend/Infra source consumption only. It does not create Academy30, execute against production, or accept the bundle learner flow. |

---

## 9. Evidence and Supporting-Record Index

| Evidence class | PMO use | Supporting record / source |
|---|---|---|
| Platform source contract | Confirms source-only completion for MVP-01 and the bundle reservation source contract; neither authorises runtime action. | `academy-platform/main` schema-1 base `d15dcba2ff3bd477d099fea540ca5d2566600245`; bundle reservation extension `ea54e3d1fad1cc4157e1d0347b144c81fb5dbc1a`; PR #33/#34 and Platform CI evidence. |
| Infra runner source acceptance | Confirms source-only acceptance for MVP-02 and MVP-K01; does not authorise runtime action. | `academy-infra` PR #7, independently reviewed head `c72d09c9f6ceed76d58107ae8fac13b44483305f`, merge `ce8da74f00abc158bf6e436b71908f0847bc353f`. |
| MVP-03/MVP-04 source tranche | Confirms reviewed, source-only Cognito/private-S3 and removal-work readiness; it is not runtime/cutover proof. | `academy-api` `ad2db2331b3b143e631243d6efe94db08d73e228`; `academy-frontend` `755d5448e86d2db7c84d77db4eada92ba6cea03c`; `academy-infra` `7eed81d5166bed4699c5e8c2ef2e875d44ab2be3`. |
| Programme sequencing | Provides earlier delivery context; does not override this tracker. | [[Academy-Phase2-Execution-Plan-v1.0]] |
| Cognito design context | Provides migration design detail; this tracker governs current cutover acceptance. | [[Academy-Auth-Migration-Plan-Cognito-v1.0]] |
| Frontend/FDE design context | Provides scope detail; this tracker governs the Worker-only/FDE and release constraints. | [[Academy-Frontend-Completion-Plan-v1.0]] |
| Engineering status summary | Provides concise technical context; this tracker governs launch and rollout decisions. | [[MindFleet-Academy-Platform-Technical-Status-v1.0]] |
| Historic pre-live narrative | Historical provenance only; not current PMO status. | [[Archive/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0-pre-live-rebaseline-archive]] |

**Evidence handling rule.** Do not place credentials, secrets, connection strings, private keys, learner
records, screenshots, HAR files or raw sensitive logs in this tracker. Each accepted KPI must link to
its governed evidence record and state only the outcome required for the decision.

---

## 10. Revision Record

| Version | Date | Change |
|---|---|---|
| **v4.3** | 2026-11-13 | Recorded the Founder MVP rebaseline: public Cognito registration, free preview entitlement, complete core learner-journey redesign, approved lesson-audio delivery, Academy30 bundle and Metabase RDS migration. Retained MVP Launch/Production-Live at NO-GO and all runtime gates. |
| **v4.2** | 2026-11-13 | Recorded the independently reviewed, source-only MVP-03/MVP-04 tranche across API, Frontend and Infra. Moved MVP-03 and supporting KPI evidence to source-only validation states, kept MVP-04 in source delivery, and retained MVP Launch/Production-Live at NO-GO. No runtime authority changed. |
| **v4.1** | 2026-11-13 | Recorded the independently accepted, source-only merge of `academy-infra` PR #7. Marked MVP-02 and MVP-K01 accepted only at the source prerequisite level; kept MVP Launch and Production-Live at NO-GO and recorded that no runtime authority changed. |
| **v4.0** | 2026-11-13 | Rebuilt the former technical delivery tracker as a concise enterprise PMO control document, at Founder approval. Introduced the two-stage model (MVP Launch → Production-Live), executive dashboard, KPI scorecards, workstream register, binary go/no-go matrices, RAID, decision log and evidence index. No new v3.31 archive copy was created by Founder decision. |
