---
title: "Academy Tech PMO — Executive Dashboard"
version: "0.1"
status: draft
---

# Academy Tech PMO — executive dashboard

> **Purpose:** executive summary of Tech PMO planning and the Academy implementation baseline. This dashboard is not a task ledger or development authority. The 34-item counts below describe the separate historical planning/authoring register only. The [[academy-tech-pmo-restart-phase-plan|Restart Phase Plan]] is the sole delivery sequence; the [[academy-tech-pmo-restart-status-and-log|Restart Status and Log]] is the sole phase/task implementation ledger. The 60-task [[academy-tech-pmo-epic-sprint-task-plan|Epic → Sprint → Task document]] is a historical task-definition/crosswalk input only. The [[academy-tech-pmo-task-packs-index|task-pack index]] supplies scoped inputs, not duplicate statuses. The current implementation evidence baseline was reconciled by Arena 1 from Arena 2's read-only audit at `b3b22c9`; the sole current status ledger records 29 Implemented — unverified, 24 Pending, and 7 Blocked tasks. No task is Verified or Accepted on that fresh rebuild.

## 1. Executive KPIs and progress

| KPI | Current value | Meaning |
|---|---:|---|
| Authoring inventory | 34 items | Provisional planning items across 7 categories; not verified complete scope or atomic requirements. |
| 🔵 In progress | 34 | Historical planning/authoring-register label only; not implementation progress or a rating of Founder-approved technical sources. |
| ⚪ Not started | 0 | Detailed authoring not yet started. |
| 🟡 In review | 0 | No item submitted for design review yet. |
| 🟢 Approved | 0 | Detailed item approvals only; approved structural directions are not counted as approved detailed designs. |
| 🔴 Blocked | 0 | No formal blocker registered; open dependencies remain. |
| Percentage complete | Not calculable | Current implementation statuses are evidence classes, not weighted completion. 29 tasks have implementation evidence but remain unverified; 24 have no implementation evidence in the audit; 7 are blocked. None is Verified/Accepted on the audited fresh rebuild. |
| Repository implementation baseline | **Reconciled — Arena 2 commit `b3b22c9`** | Current task evidence/status is in the sole Restart Status and Log; the dated audit reconciliation is linked there. Docker/database and test/build runtime verification remain unavailable. |
| Development dispatch | Gate B0 reconciled; task-specific gates remain | The audit grants no new permissions. Dispatch only within the controlling phase plan and applicable Founder/task authority; DB-dependent work awaits the documented database handoff/runtime. |
| Verification / release | Separate gates | Implementation presence, passed checks, Founder acceptance, deployment and public release are distinct statuses. |

## 2. Category clusters

Status counts are mutually exclusive and refer only to §2 of the historical 34-item planning/authoring register. They do not rate or revoke the Founder's approval of technical source documents, and they are not implementation statuses. 🔵 in progress; ⚪ not started; 🟡 in review; 🟢 approved; 🔴 blocked. Current implementation evidence is in the separate Restart Status and Log; Gate B0 was reconciled from the Arena 2 report at `b3b22c9`.

| Cluster | Total | ⚪ | 🔵 | 🟡 | 🟢 | 🔴 | Next focus |
|---|---:|---:|---:|---:|---:|---:|---|
| Academy | 3 | 0 | 3 | 0 | 0 | 0 | Map whole scope and controlled inputs. |
| Platform · Apps | 3 | 0 | 3 | 0 | 0 | 0 | Agree boundaries and detailed design. |
| Platform · Modules | 12 | 0 | 12 | 0 | 0 | 0 | Finish detailed interfaces, decisions and approval evidence. |
| Platform · Packages | 2 | 0 | 2 | 0 | 0 | 0 | Agree boundaries and detailed design. |
| Platform · Data and delivery foundations | 5 | 0 | 5 | 0 | 0 | 0 | Agree boundaries and detailed design. |
| Infra | 5 | 0 | 5 | 0 | 0 | 0 | Preliminary requirements inputs only; derive detailed choices after build design. |
| Tech PMO | 4 | 0 | 4 | 0 | 0 | 0 | Validate inventory and create canonical delivery sequence. |

### App lifecycle sub-clusters

These are a lifecycle view of the three Apps rows in the register, **not additional items** in the category totals. Separate dimensions must not be combined into a single completion percentage.

| App | Authoring | Design approval | Development | Tests |
|---|---|---|---|---|
| Frontend | Historical authoring record; verify against approved Vault sources | As recorded in linked decisions; not a code status | See sole status ledger | See sole status ledger |
| API | Historical authoring record; verify against approved Vault sources | As recorded in linked decisions; not a code status | See sole status ledger | See sole status ledger |
| Workers | Historical authoring record; verify against approved Vault sources | As recorded in linked decisions; not a code status | See sole status ledger | See sole status ledger |

### Module lifecycle sub-clusters

The twelve module rows below reflect the same register items, not extra inventory. The Founder-approved Vault sources govern each module. Current implementation/test evidence is recorded only in the Restart Status and Log; these rows are not a second task-status ledger.

| Module | Authoring | Design approval | Development | Tests |
|---|---|---|---|---|
| Auth | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Persona | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Curriculum | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Learning | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Organisations | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Entitlements | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Payments | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Assessment | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Qualifications | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Communications | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Governance | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |
| Support | 🔵 In progress | Founder-approved Vault sources govern | See sole status ledger | See sole status ledger |

## 3. Decisions and dependencies requiring attention

- **Confirmed direction:** Platform and Infra repositories; vault separately; approved folder hierarchy and module groupings; modular application and initial PostgreSQL; curriculum in database with reviewed publishing; S3 direction for appropriate cloud files. These are directions, not detailed design approval.
- **Working location:** Academy-first redesign work stays under Academy for now; future functional relocation is part of the whole-vault redesign (D-555).
- **Brand direction:** [[quint-mindfleet-brand-hierarchy-controlled-decision|QUINT and MindFleet hierarchy]] records the Founder-selected name; persona names remain distinct. This is not detailed design or evidence of implementation.
- **Connected drafting:** [[academy-connected-platform-pillar-approval-decision-v1.0|D-557]] approves the eight pillar drafts at working scope across twelve module groupings; detailed design and open choices remain.
- **Pre-product experience:** [[academy-pre-product-experience-and-quint-oversight-decision|D-556]] approves the AI-native mental model and Founder-controlled QUINT direction, not completed design or new authority.
- **Operation-level design:** [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]] approves the previous eight designs at working scope, not implementation or passed tests. [[academy-contract-integrity-verification-batch-approval-v1.0|D-560]] approves the further eight design items at working scope; [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] approves eight operation traces at stated working scope; [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] approves eight subsequent contract packs at working scope; [[academy-record-integrity-design-packs-approval-v1.0|D-563]] approves eight record-integrity packs at working scope; [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves eight technology/delivery briefs at decision-preparation scope; [[academy-task-verification-planning-batch-approval-v1.0|D-565]] approves task/verification planning at working scope; [[academy-tech-pmo-task-packs-approval-v1.0|D-566]] approves the eight subsequent task packs at working scope; [[academy-decision-readiness-batch-approval-v1.0|D-567]] approves decision-readiness briefs at preparation scope; [[academy-lifecycle-flows-batch-approval-v1.0|D-568]] approves eight lifecycle flows at working scope; [[academy-experience-requirements-batch-approval-v1.0|D-569]] approves eight experience discussion briefs as inputs; [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]] approves source-family designs at working scope; [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]] approves eight walkthroughs at working scope, unexecuted; [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] approves logical transaction designs at working scope; [[academy-technical-options-batch-approval-v1.0|D-573]] approves technical comparisons at preparation scope; [[academy-cross-domain-handoff-details-approval-v1.0|D-574]] approves handoff details at working scope; [[academy-exception-handling-batch-approval-v1.0|D-575]] approves exception handling at working scope; [[academy-communications-event-detail-batch-approval-v1.0|D-576]] approves communications details at working scope; [[academy-data-lifecycle-batch-approval-v1.0|D-577]] approves data lifecycle designs at working scope; [[academy-access-examples-batch-approval-v1.0|D-578]] approves access examples at working scope; [[academy-persona-interaction-batch-approval-v1.0|D-579]] approves persona briefs at discussion scope; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope; [[academy-logical-record-models-batch-approval-v1.0|D-581]] approves record models at working scope; [[academy-application-operations-batch-approval-v1.0|D-582]] approves application operation packs at working scope; [[academy-worker-candidates-batch-approval-v1.0|D-583]] approves background-work candidates at working scope; [[academy-synthetic-acceptance-batch-approval-v1.0|D-584]] approves synthetic acceptance specifications at working scope, unexecuted; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves completion criteria at planning scope; [[academy-local-design-batch-approval-v1.0|D-586]] approves local design at working scope; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope; [[academy-platform-ownership-batch-approval-v1.0|D-588]] approves Platform maps at working scope; [[academy-infra-requirements-batch|eight preliminary infrastructure requirements packs]] approved at preliminary input scope (D-589). The frontend runtime is selected at stated scope (React + Vite, TypeScript, Vitest, Testing Library; SSR deferred); no other stack, infrastructure or deployment selection is recorded here. [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0|D-558]] governs role template and reporting direction.
- **Task planning and implementation baseline:** the [[academy-tech-pmo-restart-phase-plan|Phase 0–10 Restart Plan]] controls delivery sequence and its companion [[academy-tech-pmo-restart-status-and-log|Status and Log]] is the only current implementation ledger. The DT-01–DT-21 register, eight [[academy-tech-pmo-task-packs-index|approved working-scope task packs]], and 60-task Epic → Sprint → Task document are historical/crosswalk inputs, not competing plans or status trackers. Current implementation evidence was reconciled from Arena 2 commit `b3b22c9`; use the sole Restart Status and Log for T01–T60. Do not repeat historical completion claims as current without matching commit-specific evidence.
- **Founder decisions:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]] selects India calendar and programme cutoff; [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] resolves the specified paid sponsored pre-start credit case; [[academy-credit-redemption-boundary-decision-v1.0|D-605]] sets validity at redemption; [[academy-api-platform-repository-decision-v1.0|D-606]] retains API within Platform initially. [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary for that credit; [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption pending enforceable proof. Other cases, legal/financial details and implementation remain open.
- **Current control step:** Gate B0 has been reconciled from Arena 2 commit `b3b22c9`; this dashboard now rolls up the sole Restart Status and Log. Next, resolve the database-runtime handoff and run only the checks permitted by the controlling phase/task gates. The 34 authoring-register statuses are a separate historical planning dimension; they do not indicate code completion or revoke the Founder-approved technical sources. D-647's affected redemption hold remains applicable unless the cited authority is changed.
- **Detailed authoring resumed:** [[academy-build-content-version-retrieval-detail|Curriculum logical design]] and [[academy-build-verification-strategy|verification strategy]] were expanded directly. Source rights, policy, complete test trace and dependent technology remain open; neither item is yet submitted for final review. Product test execution is separate from test-plan authoring.
- **Open:** detailed scope/acceptance for each epic; task-specific interfaces and permissions; exact package versions; pgvector, indexing, providers and data boundaries; actual infrastructure and local setup; change authority and readiness evidence. See decision register §3 and the newer epic plan.
- **Order:** local setup is the proposed first task after the applicable Founder decision and setup discussion; subsequent task dependencies and separate deployment/release gates are in the epic plan. Existing safeguards and independent human assessment remain applicable.
- **Next:** refine provisional task coverage and unexecuted verification packs, resolve selected stack and business dependencies, and complete Founder-led frontend before infrastructure selection.

## 4. Control and reconciliation

The [[academy-tech-pmo-restart-phase-plan|Restart Phase Plan]] controls delivery sequence and the [[academy-tech-pmo-restart-status-and-log|Restart Status and Log]] is the single row-level source for implementation statuses/evidence. The register is authoritative only for its separate planning/authoring rows and category counts. The task-pack index is an input locator, not a status register. Arena 2's dated repository audit supplies the initial evidence; Arena 1 has reconciled it into the status log, and this dashboard rolls up that ledger. Never copy task statuses into the register or task packs. Approved Vault technical sources remain the task authorities; implementation, tests, acceptance and release are separate evidence dimensions. Zero blockers means none is formally recorded, not that no risk exists.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| Founder decision — plan G0 (2026-12-03) | G0 granted for Sprint 1 only (T01–T04). The T01–T60 plan numbering governs; the completion target is all four epics, with gates G1–G4 unchanged. T01 waits for the access and authority discussion. | No later sprint approved; no task executed by this entry; AWS, real data, payments and release remain separately gated. |
| Founder decision — T01 access (2026-12-03) | Platform commits stay on `main`; T01 begins as preflight with per-install confirmation; OpenCode on the Mac via the Founder; infra read-only for T02 preparation. | Access decision only; no installs, services or repo changes executed yet. |
| T04 complete (2026-12-03) | Commit `49a3057` on `main`: test isolation to `academy_test`, guarded reset, synthetic fixtures. Mac runs user-reported; git-history review by Arena 2 passed. | T04 complete. T05 inventory next. |
| T03 complete (user-reported, 2026-12-03) | Frozen lockfile install at `e2a5a8b`; direct versions match; MPL-2.0 accepted for two build-time packages; API 47 tests and frontend 1 test passing; typecheck and build clean. | T03 complete at toolchain scope. T04 next. |
| T02 complete (user-reported, 2026-12-03) | Platform `e2a5a8b` and Infra `cc018af` on `main`, clean, matching remotes, no embedded credentials, env files ignored. | T02 complete at read-only baseline scope; push permission untested. T03 next. |
| T01 complete (user-reported, 2026-12-03) | Local Postgres verified, stopped cleanly, restarted, healthy, database list unchanged; provenance timestamps consistent. | T01 complete at approved scope; evidence user-reported. T02 next. |
| T01 verification (user-reported, 2026-12-03) | Existing `quint-academy-postgres` verified read-only: compose facts match, healthy, database `academy` present with no unexpected user databases. | Verification evidence only. Repeat startup and clean stop still need confirmation; container provenance timestamp to be checked. |
| Founder decision — reuse local DB (2026-12-03) | Reuse the dedicated `quint-academy-postgres` / `quint-academy-pg-data` for Academy local development instead of a new profile, after non-destructive verification. | Decision only; no verification or destructive action executed yet. Clean reset is a separate confirmed step. |
| T01 preflight (user-reported, 2026-12-03) | Platform `e2a5a8b` clean; Infra `cc018af` read-only; Node 26.14.0, Corepack pnpm 11.5.2, Docker/Compose/OrbStack present. Existing `quint-academy-postgres` and `quint-academy-pg-data` are running. | Preflight only. Fresh-profile decision on the existing planned volume is open; no installs or setup executed. |
| Frontend implementation evidence | See sole status ledger | Historical reports cite a scaffold at `e2a5a8b`; Arena 2 must match it to the current repository and T-task evidence before any current completion claim. |
| Prior Epic-plan record | Historical four-epic/15-sprint/60-task sequence retained as a task-definition/crosswalk artifact only. | Sequencing and status authority now reside in the Restart Phase Plan and Restart Status and Log. |
| 2026-12-20 — Gate B0 reconciliation | Replaced Gate B0-pending roll-up with the Arena 1 reconciliation of Arena 2 commit `b3b22c9`: 29 Implemented — unverified, 24 Pending, 7 Blocked; zero current-tree task verification/acceptance. | Dashboard rolls up the sole Restart Status and Log; phase acceptance and Founder permissions unchanged. |
