---
title: "Academy Tech PMO — Executive Dashboard"
version: "0.1"
status: draft
---

# Academy Tech PMO — executive dashboard

> **Purpose:** executive status for the complete Academy build-design and Tech PMO authoring programme. This is a draft control baseline, not development authority. Category totals below are derived from the categorised [[academy-tech-pmo-authoring-and-delivery-register-v0.1|detailed register §2]] and must be reconciled with it after every meaningful action.

## 1. Executive KPIs and progress

| KPI | Current value | Meaning |
|---|---:|---|
| Authoring inventory | 34 items | Provisional planning items across 7 categories; not verified complete scope or atomic requirements. |
| 🔵 In progress | 34 | Work initiated, not approved. |
| ⚪ Not started | 0 | Detailed authoring not yet started. |
| 🟡 In review | 0 | No item submitted for design review yet. |
| 🟢 Approved | 0 | Detailed item approvals only; approved structural directions are not counted as approved detailed designs. |
| 🔴 Blocked | 0 | No formal blocker registered; open dependencies remain. |
| Percentage complete | Not yet baselined | 34/34 items are in progress, not 100% complete; inventory, item completion and weighting need a defensible baseline. |
| Development and tests | Not started | No implementation or test execution claimed. |
| Development green flag | Not granted | Completed Tech PMO requires Founder approval; release has separate gates. |

## 2. Category clusters

Status counts are mutually exclusive and refer to §2 of the detailed register. 🔵 in progress; ⚪ not started; 🟡 in review; 🟢 approved; 🔴 blocked.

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
| Frontend | 🔵 In progress (runtime selected: React + Vite, TypeScript, Vitest, Testing Library, SSR deferred; detailed design open) | Not submitted | Scaffold only, user-reported: `e2a5a8b` on Mac repo `main` (placeholder app, no screens or API integration) | Smoke test only, user-reported (1 frontend test passed); no product tests |
| API | 🔵 In progress | Not submitted | Not started | Not started |
| Workers | 🔵 In progress | Not submitted | Not started | Not started |

### Module lifecycle sub-clusters

The twelve module rows below reflect the same register items, not extra inventory. The working batches are approved under D-557 and D-559, not a completed detailed design. Development and tests remain unstarted.

| Module | Authoring | Design approval | Development | Tests |
|---|---|---|---|---|
| Auth | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Persona | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Curriculum | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Learning | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Organisations | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Entitlements | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Payments | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Assessment | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Qualifications | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Communications | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Governance | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |
| Support | 🔵 In progress | Working batches approved; detailed pending | Not started | Not started |

## 3. Decisions and dependencies requiring attention

- **Confirmed direction:** Platform and Infra repositories; vault separately; approved folder hierarchy and module groupings; modular application and initial PostgreSQL; curriculum in database with reviewed publishing; S3 direction for appropriate cloud files. These are directions, not detailed design approval.
- **Working location:** Academy-first redesign work stays under Academy for now; future functional relocation is part of the whole-vault redesign (D-555).
- **Brand direction:** [[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|QUINT and MindFleet hierarchy]] records the Founder-selected name; persona names remain distinct. This is not detailed design or evidence of implementation.
- **Connected drafting:** [[academy-connected-platform-pillar-approval-decision-v1.0|D-557]] approves the eight pillar drafts at working scope across twelve module groupings; detailed design and open choices remain.
- **Pre-product experience:** [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|D-556]] approves the AI-native mental model and Founder-controlled QUINT direction, not completed design or new authority.
- **Operation-level design:** [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]] approves the previous eight designs at working scope, not implementation or passed tests. [[academy-contract-integrity-verification-batch-approval-v1.0|D-560]] approves the further eight design items at working scope; [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] approves eight operation traces at stated working scope; [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] approves eight subsequent contract packs at working scope; [[academy-record-integrity-design-packs-approval-v1.0|D-563]] approves eight record-integrity packs at working scope; [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves eight technology/delivery briefs at decision-preparation scope; [[academy-task-verification-planning-batch-approval-v1.0|D-565]] approves task/verification planning at working scope; [[academy-tech-pmo-task-packs-approval-v1.0|D-566]] approves the eight subsequent task packs at working scope; [[academy-decision-readiness-batch-approval-v1.0|D-567]] approves decision-readiness briefs at preparation scope; [[academy-lifecycle-flows-batch-approval-v1.0|D-568]] approves eight lifecycle flows at working scope; [[academy-experience-requirements-batch-approval-v1.0|D-569]] approves eight experience discussion briefs as inputs; [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]] approves source-family designs at working scope; [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]] approves eight walkthroughs at working scope, unexecuted; [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] approves logical transaction designs at working scope; [[academy-technical-options-batch-approval-v1.0|D-573]] approves technical comparisons at preparation scope; [[academy-cross-domain-handoff-details-approval-v1.0|D-574]] approves handoff details at working scope; [[academy-exception-handling-batch-approval-v1.0|D-575]] approves exception handling at working scope; [[academy-communications-event-detail-batch-approval-v1.0|D-576]] approves communications details at working scope; [[academy-data-lifecycle-batch-approval-v1.0|D-577]] approves data lifecycle designs at working scope; [[academy-access-examples-batch-approval-v1.0|D-578]] approves access examples at working scope; [[academy-persona-interaction-batch-approval-v1.0|D-579]] approves persona briefs at discussion scope; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope; [[academy-logical-record-models-batch-approval-v1.0|D-581]] approves record models at working scope; [[academy-application-operations-batch-approval-v1.0|D-582]] approves application operation packs at working scope; [[academy-worker-candidates-batch-approval-v1.0|D-583]] approves background-work candidates at working scope; [[academy-synthetic-acceptance-batch-approval-v1.0|D-584]] approves synthetic acceptance specifications at working scope, unexecuted; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves completion criteria at planning scope; [[academy-local-design-batch-approval-v1.0|D-586]] approves local design at working scope; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope; [[academy-platform-ownership-batch-approval-v1.0|D-588]] approves Platform maps at working scope; [[academy-infra-requirements-batch-v0.1|eight preliminary infrastructure requirements packs]] approved at preliminary input scope (D-589). The frontend runtime is selected at stated scope (React + Vite, TypeScript, Vitest, Testing Library; SSR deferred); no other stack, infrastructure or deployment selection is recorded here. [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0|D-558]] governs role template and reporting direction.
- **Task planning:** the Founder-requested [[academy-tech-pmo-epic-sprint-task-plan-v0.1|four-epic, 15-sprint, 60-task plan]] is drafted for review, beginning with local configuration T01. The register's earlier DT-01–DT-21 and [[academy-tech-pmo-task-packs-index-v0.1|eight working-scope-approved task packs]] remain crosswalked inputs, not a second execution sequence. No task is started or test executed; the plan and green flag remain separate decisions.
- **Founder decisions:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]] selects India calendar and programme cutoff; [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] resolves the specified paid sponsored pre-start credit case; [[academy-credit-redemption-boundary-decision-v1.0|D-605]] sets validity at redemption; [[academy-api-platform-repository-decision-v1.0|D-606]] retains API within Platform initially. [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary for that credit; [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption pending enforceable proof. Other cases, legal/financial details and implementation remain open.
- **Current focus:** Founder has initiated the screen-by-screen frontend discussion with [[academy-frontend-design-craft-discussion-guidance-v0.1|design craft research]]; no individual screen is decided. The Founder selected React + Vite, TypeScript, Vitest and Testing Library for the first API-backed client application, with SSR deferred; exact versions and other frontend tooling remain open. [[academy-founder-discussion-handoff-approval-v1.0|D-650]] approves the [[academy-founder-discussion-handoff-v0.1|discussion handoff]]. All 34 items remain in progress; P35, final detailed design and development remain separately unapproved; D-647 holds affected redemption.
- **Detailed authoring resumed:** [[academy-build-content-version-retrieval-detail-v0.1|Curriculum logical design]] and [[academy-build-verification-strategy-v0.1|verification strategy]] were expanded directly. Source rights, policy, complete test trace and dependent technology remain open; neither item is yet submitted for final review. Product test execution is separate from test-plan authoring.
- **Open:** detailed scope/acceptance for each epic; task-specific interfaces and permissions; exact package versions; pgvector, indexing, providers and data boundaries; actual infrastructure and local setup; change authority and readiness evidence. See decision register §3 and the newer epic plan.
- **Order:** local setup is the proposed first task after the applicable Founder decision and setup discussion; subsequent task dependencies and separate deployment/release gates are in the epic plan. Existing safeguards and independent human assessment remain applicable.
- **Next:** refine provisional task coverage and unexecuted verification packs, resolve selected stack and business dependencies, and complete Founder-led frontend before infrastructure selection.

## 4. Control and reconciliation

The detailed register is the row-level source for category counts; the dashboard is the executive summary. Update **both** for every meaningful action and reconcile counts and links. The separate proposed task plan holds its execution-task sequence; do not add its 60 tasks to the 34 authoring items. These files are independently maintained, not automatically live-synchronised. Displaying zero blockers means none is formally recorded, not that no risk exists. Existing plans and verification documents remain inputs, not proof of implementation or passed tests. No local/cloud resources or application repositories are created here.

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
| Frontend scaffold (user-reported) | Recorded the Mac-repo T23 frontend scaffold at `e2a5a8b` (on `main`, based on `a8f8c52`): React + Vite placeholder with one smoke test, typecheck and build. Arena has not inspected the repo. | Scaffold only; no screens, API integration, auth, routing, design system, 3D/motion, deployment or release approval. |
| Epic-plan reconciliation | Added the draft four-epic, 15-sprint, 60-task plan and updated stale experience/infrastructure focus while keeping the register's 34 authoring counts unchanged. | Founder requested the plan; detailed task sequence and development green flag remain separate. |
