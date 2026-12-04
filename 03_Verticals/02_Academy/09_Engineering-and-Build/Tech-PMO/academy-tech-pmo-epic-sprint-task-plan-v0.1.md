---
title: "Academy Tech PMO — Epic, Sprint and Task Execution Plan"
type: vertical-kb
status: draft
version: v0.1
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-tech-pmo-authoring-and-delivery-register-v0.1]]", "[[academy-tech-pmo-executive-dashboard-v0.1]]", "[[academy-tech-pmo-task-packs-index-v0.1]]", "[[academy-experience-epic-map-and-validation-plan-v0.1]]", "[[academy-infrastructure-local-and-epic-planning-baseline-v0.1]]", "[[academy-product-scope-and-first-release-boundary-v0.8]]"]
tags: [academy, tech-pmo, epics, sprints, tasks, founder-validation, draft]
---

# Academy Tech PMO — Epic → Sprint → Task

> **Founder-requested plan, draft for review and green-flag decision.** This is the proposed single execution sequence, not permission to run a task, install software, create repositories, change AWS or DNS, access existing learner data, deploy or release. The four-epic mental model and local-first planning baseline were previously discussed and approved at their recorded scope; detailed sprint/task allocations, ordering, criteria and any later amendment need Founder review. Publication is not approval. Existing locked authorities, applicable safeguards and separate release decision remain in force. All tasks are **planned / not started**; no tests have been run by this plan.

## 1. What this plan does

- Converts the existing [[academy-experience-epic-map-and-validation-plan-v0.1|destination/epic map]], [[academy-tech-pmo-task-packs-index-v0.1|eight task packs]], and [[academy-implementation-slices-batch-v0.1|25 working implementation slices]] into one dependency-aware backlog. The prior DT-01–DT-21 sequence is retained in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|register]] as a **historical planning crosswalk**, not a second current sequence (§8).
- **Task T01 is local development configuration**, as the Founder directed. It contains non-destructive inspection and repository/access prerequisites as part of that task; no setup occurs until the applicable authority and environment decisions are agreed. If a prerequisite is unresolved, stop and return evidence rather than silently skip it or touch the legacy installation.
- Epic 1 is the direct B2C experience and foundations, Epic 2 the B2B additions, Epic 3 the complete platform and final-release preparation, and Epic 4 production continuity. Epics 1–3 include **restricted Founder validation** on AWS when separately authorised, not public launches or feedback-led redesigns.
- A sprint is an **ordered work package**, not a promise of a two-week duration, a staffing assumption or a committed delivery date. Estimate only after machine, dependencies and capacity are known. Parallel tasks must have satisfied predecessors and non-conflicting contracts/branches; integration and review still happen at the named checkpoint.
- The Founder considers the existing authoring sufficient to begin development. Use approved working inputs rather than demanding a blanket new authoring programme. Reconcile genuine unresolved questions at the task where needed; do not represent unreviewed matters as approved. The existing [[academy-founder-discussion-handoff-approval-v1.0|D-650]] calls for a completed Tech PMO and a separate Founder development green flag; whether to revise that gate or approve the completed plan is the Founder's decision, not implied by this request. Production data, provider effects, deployments and release require their respective separate authority.

## 2. Working model and task contract

**Founder:** decides scope and open choices, authorises applicable action and reviews each epic; relays instructions and evidence. **This Arena account (planning/verification):** consults vault, writes narrow task prompt, independently inspects available code/evidence, reports limitations and updates the vault. **Coding agent:** OpenCode on the local machine or second Arena account in its accessible GitHub workspace performs only the authorised task, returns evidence and stops on a hold. The Founder can switch agents; versioned repositories and this vault, not a chat's memory, carry state. No assumption is made that this Arena can access the Founder's computer, private cloud or the other agent's session.

Before each task, this account supplies: task ID and outcome; exact source/decision versions; repository, branch/revision and allowed paths; prerequisites and permitted environment; non-goals and authority limits; steps appropriate to that task; acceptance and negative cases; safe stop/rollback; report template. The agent returns changed files and diff/commit/PR if applicable, commands and exit status, actual tests and results, environment/versions without secrets, incomplete checks, risks and next action. **Reported evidence is not independently verified** until checked; unavailable access is reported. Never relay passwords, secret values, private learner records or protected content in chat or Git.

**Universal completion rule:** a task is done only after its scoped output, relevant positive and negative checks, evidence and limitations are recorded and this account verifies what it can. Founder acceptance is separately recorded where required. Failing/unknown required security, privacy, payment, policy or trace checks stops the affected action; a stub, screenshot, queued event or model assertion is not proof. Synthetic data and simulated providers by default; do not copy production into local/test. A sprint is complete only when its required tasks and integration checks pass or a documented Founder-approved scope change specifies otherwise.

**Change control:** routine corrections that stay within the authorised task can be documented in the task evidence; material changes to approved rules, provider choice, architecture, scope or sequencing stop at the affected boundary. This account proposes the impact, alternatives and evidence, the Founder decides under applicable controlled amendment/ADR process, and the plan/register is updated before resumption. No undocumented workaround overrides a locked source.

## 3. Sprint overview

| Epic | Sprint | Outcome / exit review | Primary working inputs |
|---|---|---|---|
| E1 B2C | S01 Local foundation | T01 local setup and T02–T04 repo, tooling and repeatability evidence. | [[academy-tech-task-pack-baselines-local-infra-v0.1|Local/infra pack]], [[academy-infrastructure-local-development-v1.0|local requirements]] |
| E1 | S02 Identity and policy | Secure direct context, protected data and onboarding skeleton with negative tests. | [[academy-tech-task-pack-identity-policy-v0.1|Identity/policy pack]], [[academy-experience-identity-onboarding-v1.0|identity interaction]] |
| E1 | S03 Experience and asset foundation | Shared accessible UI and controlled 3D asset pipeline; candidate identities and production approval remain separate. | [[academy-experience-design-start-v0.1|Experience references]], [[quintuple-visual-foundation-batch-review-v0.1|draft foundation]] |
| E1 | S04 Content and learning | Verified preview and eligible direct learning, audio and practice. | [[academy-tech-task-pack-curriculum-learning-v0.1|Curriculum/learning pack]] |
| E1 | S05 Persona, support and safety | Governed AI guidance, memory and support with enforceable boundaries. | [[academy-tech-task-pack-persona-safety-v0.1|Persona/safety pack]] |
| E1 | S06 Direct commercial | Synthetic order/payment/entitlement integration and truthful access. | [[academy-tech-task-pack-entitlement-credit-v0.1|Entitlement pack]], [[academy-tech-task-pack-organisation-payment-invitations-v0.1|payment/communication pack]] |
| E1 | S07 Direct assessment and evidence | Human-assessed direct learner journey and qualification interfaces. | [[academy-tech-task-pack-assessment-qualification-v0.1|Assessment/qualification pack]] |
| E1 | S08 Founder validation | Isolated AWS validation, integrated synthetic E1 walkthrough and Founder review. | [[academy-experience-epic-map-and-validation-plan-v0.1|Epic map]] |
| E2 B2B | S09 Organisation identity/review | Authorised org, representative and reviewer workflows. | [[academy-experience-organisation-verification-v1.0|Verification requirements]] |
| E2 | S10 Seats, invitations and sponsor journey | Programme, seat, paid/quote, invite and scoped sponsored learning. | [[academy-experience-organisation-seats-invitations-v1.0|Seats/invitations]] |
| E2 | S11 Reporting, faculty nominations and validation | Scoped reporting, held credit, nominations and Founder review. | [[academy-experience-sponsored-learner-reporting-v1.0|Reporting]], [[academy-credit-redemption-capability-hold-decision-v1.0|D-647 hold]] |
| E3 Platform | S12 Platform operations | Role-bound platform home, identity, content, commercial and support operations. | [[academy-frontend-major-pages-and-persona-navigation-v0.1|P01–P13 inventory]] |
| E3 | S13 Governance and assigned workspaces | Denial, safety, privacy, faculty/assessor and auditor workflows. | [[academy-authorization-architecture-v1.6|Authorization]], [[academy-experience-faculty-qualification-work-v1.0|faculty requirements]] |
| E3 | S14 Integrated validation and release preparation | Cross-context security/recovery/accessibility evidence, Founder review and separate release/cutover decision. | [[academy-test-and-readiness-gate-plan-v1.1|Gate plan]] |
| E4 Continuity | S15 Operate and improve | Post-production runbooks, support, maintenance and planned improvements. | [[academy-observability-operations-batch-v1.1|Operations requirements]] |

## 4. Canonical task sequence and proposed acceptance

**Legend:** `P` = Platform repository; `I` = Infra repository; `P+I` = coordinated revisions; `D` = decision/approval or documentation through Founder/this Arena, not a coding agent's unilateral action. `—` means no earlier task, **not** removal of the green-flag and per-action gates. Dependencies are minimum edges; each task also requires applicable sources, authorised environment and the task contract above. Earlier working DT IDs are trace references only (§8). All verification below is **to be performed**, never claimed as passed here.

### Epic 1 — B2C and shared foundations

**S01 — Local baseline**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T01 | **Local development configuration**: non-destructive preflight; agree scoped Platform/Infra location and access; prepare fresh isolated OrbStack/Compose PostgreSQL profile and synthetic fixture path after required approvals. / P+I | — | Record actual hardware/tools, exact permitted paths and chosen compatible versions; repeat startup and clean stop; no real data, secrets or legacy-db modification; halt if access/version/authority unknown. |
| T02 | Establish or confirm Platform/Infra repository baselines and permissions within authorised scope; vault separate. / P+I | T01 | Prove correct repositories, initial revisions, branch/access expectations and no secrets; preserve experimental repos. T01 may inspect before T02 but cannot assume creation rights. |
| T03 | Create reviewed version/lockfile and reproducible application/test toolchain for approved local scope. / P | T01, T02 | Record supported runtime, package licences and exact versions, clean install and version verification; compare candidates before pinning. |
| T04 | Add isolated synthetic fixtures, service simulators, repeatable test entry points and safe reset procedure. / P | T01–T03 | Repeat setup/test/reset; show outbound real emails, charges and production credentials are disabled; destructive actions scoped to authorised development objects. |

**S02 — Identity, policy and onboarding**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T05 | Direct registration, login, session, verification and recovery states; local identity simulator first. / P | T04 | Unverified users denied programme info and lessons; verified/expired/interrupted state truthful; account-safe recovery. Real provider flow tested separately after selection. |
| T06 | Define trusted operation context and independently enforced PostgreSQL policy; separate runtime, migration and admin roles. / P | T05 | Direct DB, pooled-context reset, stale/revoked context and privileged bypass negative tests with synthetic users; fail closed on missing checks. |
| T07 | Direct onboarding, account and preferences, privacy/notice and optional-memory entry points. / P | T05, T06 | S13/S14/S16 direct context, truthful saves/errors and separate mandatory records; required fields and re-entry decisions need Founder review. |
| T08 | Authorised internal roles, trace and minimum operational support for E1. / P | T06 | Scoped access, attributable audit evidence and denied/unavailable distinctions; no blanket administrator or persona privilege. |

**S03 — Experience and 3D asset foundation**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T09 | Implement shared layout, palette/type roles and direct accessible navigation from approved visual references. / P | T03–T07 | Responsive, keyboard, focus, screen-reader and reduced-motion checks; correct known generated copy/status defects, not just reproduce PNGs. |
| T10 | Inspect existing QUINT 3D source and prepare persona/QUINT asset brief and rights/performance plan. / D | T01 | Inventory access and permitted use, geometry/rigging/size/format if actually inspectable; the ~212 MB OBJ remains a concept and has not been inspected. Decide storage and licensing without adding large source assets or assuming conversion. |
| T11 | Produce/edit candidate 3D masters and efficient web assets for Founder-selected personas/QUINT; define reusable interfaces and static/reduced-motion fallbacks. / P+D | T09, T10 | Founder reviews identities/geometry; assess animation, fidelity, device performance and provenance. Placement/order for four personas vs QUINT remains open; do not claim flat 2D images automatically become finished 3D models or require voice/lip-sync. |
| T12 | Integrate persona home, Explore and direct learning visual shell with selected placeholders or approved assets. / P | T09; T11 as available | S03/S04 navigation and AI identification work without depending on model availability; visible persona direction respected. Flag placeholders; exact final-asset acceptance for E1 is a Founder decision. |

**S04 — Direct learning and content**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T13 | Versioned published curriculum, source lineage and protected file interface. / P | T06, T08 | Approved source version and authorised publish/read; object access independently checked; no unapproved source ingestion. |
| T14 | Direct AG/FDE discovery, free-preview and entitlement-dependent learning path. / P | T07, T12, T13 | First two AG/FDE lessons preview only after verification; FDE beyond preview requires verified full AG completion and applicable entitlement. |
| T15 | Lessons, prepared-audio interface, progress and recovery. / P | T13, T14 | S05/S06 sequence and same-account resume; authorised file access and written fallback; actual approved English audio/QC required for learner release. |
| T16 | Formative practice and FDE scenario selection/change/work handoff. / P | T14, T15 | S08 truthful save/retry and controlled change; no silent deletion, no automatic code execution or formal pass. |

**S05 — Persona, support and safety**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T17 | Resolve applicable persona audience/charter and source/model boundaries for current epic. / D | T06, T13 | Controlled Founder decisions and authorised source/provider/India processing evidence before real data/model use; free-preview Lumi introduction is not teaching. |
| T18 | Implement authorised Lumi interaction and optional memory controls behind provider interface. / P | T15, T17 | Entitled teaching only; inspect/correct/remove optional memory, stop personalisation; test unavailable checks and account separation with simulation. |
| T19 | Implement Orbi support and human route, truthful request state and consent/sensitive access boundaries. / P | T08, T17 | Simulate real creation vs failure, minimised handoff and independently authorised human path; no implied live service. |
| T20 | Enforce persona denial → Nex/Masterpod → Founder review and pause/safe-stop/restart controls. / P | T08, T17 | Actual denial remains denied; later execution rechecks authority; permission or required trace failure stops affected action; restart requires Founder approval. |

**S06 — Direct commercial**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T21 | Decide applicable direct offer, terms, sandbox provider and transaction evidence contract for validation. / D | T05 | Founder/authorised decision; prices, terms and payment provider are not invented. Internal examples are visibly synthetic. |
| T22 | Orders, payment evidence, idempotency and reconciliation. / P | T06, T21 | Duplicate/forged events, timeout and unknown payment tested; no additional charge or access solely from browser redirect. |
| T23 | Programme entitlements, validity, expiry and direct purchase/access status. / P | T14, T22 | Verified payment versus activation separate; applicable India-calendar rules and FDE eligibility tested, free preview does not start paid clock. |
| T24 | Plans, checkout, purchase and renewal UX plus communications intent. / P | T21–T23 | C01–C03 synthetic success/pending/failure, truthful notifications and pre-commitment terms; live charge or sending separately authorised. |

**S07 — Assessment and direct qualification**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T25 | Protected assessment/evidence submissions and factual receipt/status. / P | T06, T15, T16 | S09 read/submit scope, protected artifacts, interrupted retry, duplicate and receipt-not-created cases tested. |
| T26 | Recorded AI-conducted Professional Review with notice, recovery and protected evidence. / P | T17, T25 | S10 explicitly disclosed text review; no automatic formal outcome; test interruption and authorised evidence boundaries. |
| T27 | Minimum assigned human assessment work path and outcome, feedback, completion and certificate separation. / P | T08, T25, T26 | S11: independent human assignment/decision, no AI pass/issuance, result corrections and separately controlled issuance; qualified human review and actual certificate route remain separate. |
| T28 | Decide self-funded FQP candidate placement and implement the portion approved for the current epic; plan remainder before public release. / D+P | T27 | S15 scope is not silently deferred or dropped. AG FQP study requires verified full AG completion; experienced FDE pathway has distinct entry, qualification and assignment. |

**S08 — E1 restricted AWS validation**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T29 | Compare Fargate/EC2 full cost and select validation environment, region, IAM, secrets, network, logs and recovery design for the authorised scope. / D+I | T01–T04 | Include ALB/network/NAT, database, storage, transfer, AI/logs, credits and ineligible costs; service and India routing verified; no forecast or provider selection assumed. |
| T30 | Create restricted AWS validation environment and deploy versioned E1 candidate only after explicit cloud/deployment authority. / I+P | T29, T08 | Isolated synthetic data and credentials, restricted access, safe sandbox destinations, observable deployment/rollback and actual cost; no production or public DNS changes. |
| T31 | Integrate B2C journey and run positive, denial, accessibility, privacy, direct DB/file and recovery tests. / P+I | T12, T16, T18–T20, T24, T27, T30; T28 decision | Record exact revisions, commands and outcomes; clearly separate simulations, outstanding provider/audio/3D evidence and unavailable tests. Failures block affected validation. |
| T32 | Founder reviews working E1 deployment and evidence; accept or return defects before E2. / D | T31 | Recorded feedback, defects, residual decisions and change authority; restricted review is not public release or automatic approval of later scope. |

### Epic 2 — B2B organisation and sponsored learner

**S09 — Organisation and authority**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T33 | Add organisation account, authorised representative context and independent role assignment. / P | T06, T32 | Separate emails/records from B2C; test cross-org, personal-account and stale-role denial. |
| T34 | Implement organisation registration and authorised reviewer evidence/verification workflow. / P | T08, T33 | B01/P03: organisation and representative authority distinct from email; pending/timeout is not verified; reviewer decision trace. |
| T35 | Organisation onboarding/home and account/support routes. / P | T12, T19, T33, T34 | B02/B08 and N05/N06, factual access/verification state; no representative permission from persona or selector. |

**S10 — Sponsored lifecycle**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T36 | Organisation programme/seat requests, standard and quote flow, payment evidence. / P | T22, T23, T34 | B03: up to 25 learners standard, above 25 quote; terms and verification before commitment; no invented prices or payment success. |
| T37 | Seat allocation and invitation issue, acceptance, expiry, cancellation and dispatch. / P | T33, T36 | B04: 168 elapsed hours from issue/queue, before-expiry acceptance, last-seat races, retries and issue/delivery/acceptance separation. |
| T38 | Sponsored learner login/onboarding, content and Tutor reuse under distinct account and entitlement. / P | T15, T18, T23, T37 | S01–S08/S16 sponsored: independently recheck account and access, no direct-history transfer, free-preview teaching denied. |
| T39 | Sponsored assessment/review and results handoff. / P | T25–T27, T38 | S09–S11 scoped learner access, independent assigned human outcome; sponsor cannot access private evidence by default. |

**S11 — Reporting, nomination and E2 validation**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T40 | Authorised sponsor reporting and scoped learner-change workflows. / P | T33, T38, T39 | B05/B06: privacy-negative tests; suspension distinct from removal; calculate only approved rules, no private chats/raw answers/faculty notes by default. |
| T41 | Programme-specific credit accounting and held redemption presentation. / P | T36, T40 | D-647: affected time-limited redemption remains disabled until expiry-at-commit enforceability is proven and separately approved. Unknown/held status truthful; no invented override. |
| T42 | Organisation faculty nomination and pathway status. / P | T28 decision, T33, T34 | B07: nomination, human selection, qualification and assignment separate; no self-appointment or invented criteria. |
| T43 | Deploy restricted E2 candidate, run cross-account/seat/privacy and reviewer walkthrough, obtain Founder review. / P+I+D | T30, T35, T37–T42 | Record deployment authority, synthetic evidence, test results, review/defects; no automatic public release or live transactions. |

### Epic 3 — Complete platform and final release preparation

**S12 — Platform operations**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T44 | Role-scoped platform home and account/organisation operations. / P | T08, T33, T43 | P01/P02: Founder, Super Admin and Operations Admin context differs; permitted searches do not expose private data. |
| T45 | Complete organisation review, role/delegation and access/exception operations. / P | T34, T44 | P03–P05: current authority, appointment provenance, revocation and individual exceptions; audit and negative scope tests. |
| T46 | Complete commercial, payment/credit, support and sensitive access operations. / P | T19, T22, T41, T44 | P06/P07: independently verified facts and required consent/controlled exceptions; held redemption remains blocked absent proof/approval. |
| T47 | Complete authorised content operations, versions, publication and operational communications/reporting. / P | T13, T24, T44 | P08/P13: author/reviewer/publisher separation; current source/version, notices and delivery status verifiable. |

**S13 — Governance, assigned workspaces and safety**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T48 | Design and implement assigned faculty/assessor workspace and qualification/assignment administration. / P+D | T27, T28 decision, T42, T44 | P09/S15: human decisions, programme-specific evidence, role and assignment boundaries; no qualification-as-appointment. Complete before required public use. |
| T49 | Design and implement purpose-limited read-only auditor workspace and privacy/policy operations. / P+D | T08, T44 | P10: separately authorised audit scope, sensitive-data minimisation, no admin inheritance; design and review pending. |
| T50 | Complete platform oversight, denied-request review and continuity workspace. / P | T20, T44 | P11/P12: actual denied request remains denied; review/recheck and pause/restart evidence. No universal manual approval of ordinary AI replies. |

**S14 — End-to-end validation, continuity and separate release**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T51 | Integrate complete B2C, B2B and P01–P13 journeys and assigned workspaces; conduct Founder E3 review. / P+I+D | T31, T43, T45–T50 | Actual restricted deployment, coherent synthetic end-to-end journeys, defects and Founder decision recorded; no public access implied. |
| T52 | Execute required privacy, security, accessibility, performance, trace, concurrency, audio, recovery/restore and operational checks. / P+I+D | T51 | Actual evidence, named responsible human roles and unresolved risks; direct database/file/tool, tenant isolation and restore included. Qualified reviews as applicable; no pass from checklists alone. |
| T53 | Assess local legacy copy and plan/rehearse separately authorised continuity, backup, mapping, cutover and rollback. / D+P+I | T51 | Verify completeness/currency and preserved obligations before access or migration; local copy alone is not proof of recoverability. No real data copied to lower environments by default. |
| T54 | Confirm proposed `www.academy.quintt.co.in`, old `learn.quintt.co.in` route, links, callbacks, certificates and safe redirect/cutover plan. / D+I | T52, T53 | Domain ownership, path/query and webhook handling, session/security, staged rollout and rollback; no DNS/redirect change before separate authority. |
| T55 | Prepare release decision packet; Founder decides public launch separately. / D | T52–T54 | Approved scope, residual risks, operations/support, pricing/terms, providers, audio, human capacity, recovery and applicable legal/security evidence documented. Internal epic validation is not release. |
| T56 | Execute an explicitly authorised production cutover and independently verify rollback/critical journeys. / P+I+D | T55 plus separate production/data/DNS authority | Record actual actions, approval, effects, evidence and safe rollback/forward-repair; do not claim rollback reverses payments or disclosure. No cutover follows from this plan alone. |

### Epic 4 — Continuity and improvement

**S15 — Operate and evolve**

| ID | Task / scope | Needs | Evidence of completion / hold |
|---|---|---|---|
| T57 | Run operational monitoring, support, incidents and factual communications under assigned responsibility. / P+I+D | T56 | Duty roster and response ownership actually assigned, incident log, privacy-minimised telemetry and actionable alerts; do not claim round-the-clock service without capacity. |
| T58 | Schedule and evidence backup restoration, security patches, dependency updates and recovery exercises. / P+I | T56 | Version/recovery evidence, restore integrity, access checks, safe rollout and change review; backups alone are not proof of recovery. |
| T59 | Review AWS spend, credit runway, capacity and infrastructure alternatives with actual usage. / D+I | T56 | Verify eligible/ineligible charges and budgets, measure against workload; no unmeasured guarantee of six-to-eight-month runway. |
| T60 | Manage product/3D/experience improvements, cross-product reuse and subsequent release backlog. / D+P+I | T56 | Separate consent, policy, compatibility, asset/rights and change decisions; record evidence and Founder priorities, preserve current obligations. |

## 5. Boundaries, decision gates and parallelism

- **Green flag G0:** Founder reviews the completed PMO, determines whether to approve it and explicitly authorises starting development under applicable gate. The separate local/OpenCode/Arena 2 access discussion comes next, before a precise T01 execution prompt. Exact tool versions and permitted paths are selected/verified at T01/T03; unresolved later choices need not be invented for local synthetic setup, but cannot be bypassed when their task depends on them.
- **Internal checkpoints G1/G2/G3:** T32, T43 and T51 record Founder validation of each epic. E1/E2 require minimum human operations, trace, safe stop and relevant access enforcement now; a full E3 dashboard is not a prerequisite for every earlier function. No public users or real payments follow from internal validation.
- **Public gate G4:** T55–T56 are separate decisions and actions. Safeguards, obligations, migration, audio, privacy/security, accessibility and operational capacity remain applicable. E4 follows production, but basic security, monitoring, support, backup and recovery are required earlier where appropriate.
- **Feature holds:** D-647 remains active; don't enable affected time-limited credit redemption merely because T41 is planned. Distinct FQP/assessor/auditor designs, persona charter reconciliation and actual legal/commercial/provider decisions remain open. Exact public scope remains [[academy-product-scope-and-first-release-boundary-v0.8|the locked first-production boundary]] unless controlled amendment decides otherwise.
- **Parallel work:** after T04, assets (T10–T11), identity-compatible UI (T09), and service/provider decision preparation may proceed in parallel with non-overlapping changes and explicitly pinned interfaces; no shared lockfile/schema edits without coordination. T14/T17/T31 integrate the respective dependencies. T33–T43 follow E1 Founder review; T44–T56 follow E2 Founder review. Other reordering requires explicit Founder review when it changes an approved sequence or boundary.
- **Asset scope:** Founder has not decided whether all four persona masters and QUINT must be ready for E1 or which to prioritise; T10–T12 make that visible. Draft foundation studies are not approved final treatments. Accessible still/reduced-motion fallback is necessary, not a replacement for the desired 3D direction.

## 6. Operational status and handoff

| Dimension | Status at plan creation |
|---|---|
| Epic/sprint/task plan | Draft complete for Founder review; **not approved to execute**. Four epics, 15 sprint groupings, 60 planned task IDs. No calendar, duration, budget or named coding-agent assignment inferred. |
| Execution | 60 planned, 0 evidenced started/completed; this is task inventory, not a project-percentage or proof that all requirements are exhaustively covered. |
| Detailed authoring register | [[academy-tech-pmo-authoring-and-delivery-register-v0.1|34-item register]] still has its own statuses; existing working approvals are real, not equal to final detailed-item approval. Update it and the dashboard without conflating their counts with 60 tasks. |
| Task and verification evidence | No product tests, environment, access, software installation or release executed here. Candidate tests, synthetic fixtures, code paths and actual owners must be confirmed at the relevant task. |
| Account setup | OpenCode/local and Arena 2/GitHub access model discussed in principle, not inspected/configured. Founder will relay prompts/results; this Arena verifies only accessible artifacts. |

Use this file as the **single proposed task-status sequence** on acceptance: add per-task progress/evidence and revise in place; dashboard summarises it and the separate authoring register continues to govern its own 34 rows. Avoid parallel task trackers. A coding-agent switch requires the Founder to provide the latest relevant repository revision, task state, accessible source links and unresolved issues, not credentials. Each execution status must identify evidence location and verification level; no silent status promotion.

## 7. Founder review — decisions remaining

1. **Approve, revise or defer this Epic → Sprint → Task plan** and explicitly decide the development green flag under the applicable process. Approval of planning alone need not authorise T01 execution or AWS work.
   - **Recorded 2026-12-03 (Founder):** G0 is granted for **Sprint 1 only** (T01–T04). T01 execution still waits for item 2 below. Later sprints need their own approval. The plan numbering T01–T60 governs from now on; earlier Mac-repo commits are mapped to it, not treated as plan tasks. The completion target is **all four epics**, with execution gated by G1–G4, and E4 follows production. The completion target does not authorise AWS, real data, payments, or release.
2. Confirm the **agent setup and safe T01 access/authority** in the next discussion: actual local machine, repo locations, software inspection/installation boundaries, how each agent shares code and evidence, branch policy and secure credentials. Do not ask for secret values in chat.
   - **Recorded 2026-12-03 (Founder):** Platform changes continue to land directly on `main` in the Mac repo (no per-task branch/PR policy yet). Preflight is allowed, but each installation needs separate confirmation before it runs. OpenCode runs on the Mac and the Founder relays prompts and results; Arena does not access the Mac directly. The infra repo (`quint-academy-infra`) may be inspected read-only for T02 preparation, with no changes. Secret values are never shared in chat.
3. Decide **3D asset priority and E1 acceptance** (four personas and QUINT, or an agreed phased order); direct FQP/S15 timing; actual identity/order and commercial/model/provider decisions at their dependent task. These are not reasons to invent a placeholder as final or defer required human governance.
4. Assign actual human operational/assessment/review ownership when needed; specify timing/cost only after evidence. Confirm separate permissions before non-production AWS deployments, model/provider tests, real data or production cutover.

## 8. Trace to existing DT task packs

The earlier 21 DT entries are kept in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|register]] and [[academy-tech-pmo-task-packs-index-v0.1|task packs]] as historical/provisional working inputs. Their indicative successor mapping below does not alter source rules or claim one-to-one exact equivalence. T01 is first notwithstanding earlier DT-01-before-DT-02 ordering; prepare a controlled amendment if that historical planning order is treated as binding.

| Earlier work | New task references |
|---|---|
| DT-01–02 repositories and local | T01–T04 |
| DT-03–04 identity / policy | T05–T08, T33, T45 |
| DT-05–08 organisation, payment, entitlement, invitation | T21–T24, T33–T38, T45–T46 |
| DT-09–10 curriculum / learning | T13–T16, T38, T47 |
| DT-11 credit | T40–T41, T46; D-647 hold remains |
| DT-12 / DT-15 persona, support, safety | T17–T20, T49–T50 |
| DT-13–14 assessment / qualification | T25–T28, T39, T42, T48–T49 |
| DT-16 communications | T24, T37, T43, T47 |
| DT-17 frontend | T07, T09–T12, T14–T16, T24–T27, T35, T38–T40, T44–T50 |
| DT-18 non-production infrastructure | T29–T30, T43, T51 |
| DT-19 integration | T31, T43, T51 |
| DT-20 verification | T31, T43, T52–T54 |
| DT-21 separate release / operations | T55–T60 |

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 1.22 (L-01 and I-01 accepted, 2026-12-03) | Platform `30fcfed` (local API run entry, `/v1/health`, run guide; 3 tests) and `dcce3cc` (approved-inputs folder, empty manifest, validation test) on the session branch; main unchanged at `15c59b9`. 22 files / 94 tests passing in sandbox. Arena 1 recommends code-visibility option D (out-of-band script that calls the same request-code function and prints the code, guarded to academy_test, like `role-change.sh`). It keeps the server secret-free. Option D adds a new script beyond the approved L-01 scope, so it needs the Founder's confirmation before Arena 2 builds it. Status: no unblocked plan task remains for Arena 2. Waiting on approved content uploaded to `docs/approved-inputs/` (T09, T13, T15), and Founder decisions on T07, T17, T21, T28. | L-01 and I-01 reports. |
| 1.21 (Founder approvals, 2026-12-03) | Approved: (1) `docs/approved-inputs/` in the Platform repo for approved copies of lesson scripts and visual references, each with source path, version and SHA-256; (2) a local API run entry point (server start, health route, run guide), outside the plan and limited to that scope. Arena 2 can't read the vault repo's approved content; the transfer route is a Founder choice: a GitHub web upload from any browser, or a read-only Arena 2 probe of the vault repo limited to the approved script and reference files (not the plan or register). Open: how a one-time code is made visible during a local manual test, since the simulator channel is in-process only. | Founder approvals. |
| 1.20 (T08-C accepted, 2026-12-03) | Platform `f671ee2` on the session branch. Safe-stop guard now fails closed on flag-read error (503 `store_unavailable`); failure injected by a reversible privilege change, restored in `finally`. Write-route cross-check: every learner-state write is guarded; no unmapped write. 20 files / 89 tests passing in sandbox. T06 and T08 are complete in the sandbox; Mac consolidated gate pending. Development now waits on decisions: approved-inputs folder (T09, T13, T15); Founder decisions on T07 onboarding fields, T17 persona charter, T21 commercial terms and provider, T28 FQP placement; and authorisation for a local API run entry point, which is outside the plan and is needed before the Founder can test locally. | T08-C report. |
| 1.19 (T08-B report and Mac deferral, 2026-12-03) | Platform `7bd0c9e` on the session branch (main unchanged at `15c59b9`). Migration `0013_internal_operations.sql`; internal functions; `role-change.sh` with traced role changes; safe stop with 7 learner-state write routes guarded; 20 files / 88 tests passing in sandbox; no existing assertion changed. Mac is unavailable to the Founder, so all Mac checks, including the consolidated gate for T06–T08 and the main fast-forward for those commits, wait until Mac access returns. Arena work continues on Arena 2. Fix required before closing T08: the safe-stop check must fail closed if the flag read errors (T08-C). Blocked, awaiting Founder decision: a single approved-inputs folder in the Platform repo for lesson scripts (needed for T13 and T15) and visual references (needed for T09). | T08-B report; Founder note. |
| 1.18 (T08-A design review, 2026-12-03) | Platform `main` fast-forwarded `ccdfc70` → `15c59b9` (approved process; Arena 2 confirmed). T08-A design approved with changes. C1: add the Epic 1 safe stop required by G1 notes: a `learner_writes_enabled` control, set only by operations_admin with a reason and traced; while off, learner-state writes (including writes made during GET /home and /entitlements) return 503 `writes_paused`; auth and internal routes are unaffected. C2: DB-tooling role grants and revocations must each write a trace row (`role_change`, reason required, operator identity recorded), so role changes are attributable. C3: denied paths return values and never raise, so denied trace rows commit; tested. All seven open questions accepted at the recommended answers. Residuals (staff authentication strength, owner-level TRUNCATE on the trace, no retention) go to Founder review. Next: T08-B implementation. | T08-A design report; Arena 1 review. |
| 1.17 (Mac checkpoint, 2026-12-03) | Mac checkpoint passed on Platform `15c59b9` (Node 26.14.0). `db:reset:local` ran with the new reset step; `academy_admin` is NOLOGIN; `test:local` run twice: 20 files / 71 tests passing, toolchain test included; typecheck exit 0. T06 is accepted as complete for Epic 1 purposes. Main fast-forward to `15c59b9` requested under the approved process. Next: T08 design (internal roles, trace, minimum operational support), design-only first. Open: lesson-script source path into the Platform repo (not yet decided by the Founder). | Mac checkpoint report. |
| 1.16 (T06-C fixes, 2026-12-03) | Platform `15c59b9` on the session branch. F1: admin role is created idempotently by the reset script, which connects as the container bootstrap `postgres` superuser; verified in the sandbox by a stubbed run and a SQL mirror, since Docker cannot run in the sandbox; role confirmed NOLOGIN after two resets. F2: policy guard test added. 19 files / 70 tests passing in sandbox (toolchain excluded). Diff additive in tests. Because the reset path changed and only the sandbox has verified it, one Mac checkpoint is requested: `db:reset:local`, role check, and `test:local` on `15c59b9` with Node 26.14.0. Main fast-forward to follow after that checkpoint, subject to approval. | Arena 1 review of T06-C report. |
| 1.15 (T06-B implementation, 2026-12-03) | Platform `78f9517` on the session branch (not `main`): migration `0012_identity_enforcement.sql`; code generated and hashed in SQL; session tokens stored as hashes; session created only by successful verification; `POST /v1/auth/session` removed; 19 files / 69 tests passing in sandbox (toolchain excluded). Accepted with two fixes before merge. F1: `academy_admin` exists only through the Docker init script, which does not re-run on the Mac's existing volume, so provisioning must be idempotent in the reset path. F2: add a test that no policy references `academy.email`. Residual, accepted for now: `setContext` still writes `academy.email` from request input, but no policy reads it; removing it changes an assertion and needs approval. Mac gate deferred to Gate 1 unless F1 cannot be verified in the sandbox. | Arena 1 review of T06-B report. |
| 1.14 (T06-A design review, 2026-12-03) | Design approved with required changes before implementation (T06-B). R1: the database generates and hashes codes; callers never supply hashes; plaintext code is returned only to the API for delivery. R2: session tokens stored as SHA-256 hashes, since the inspect role can read the table. R3: app and inspect roles lose SELECT on `verification_code_hash`. R4: sessions are created only by a successful code verification, in the same function; `identity_create_session` is removed; login for a verified account uses a `login` code mode (D2). R5: catalogue and lesson-preview policies require a verified live session, not just a non-empty token (T05 plan: unverified users are denied programme info and lessons). R6: create the plan-named `academy_admin` role now, NOLOGIN with no grants; T08 adds grants. Migration `0012_identity_enforcement.sql`; 0001–0011 untouched. Implementation pushes to the Platform session branch; `main` only after Arena 1 review. | T06-A design report; Arena 1 review. |
| 1.13 (P-INV-01 inventory, 2026-12-03) | Platform history confirmed linear: 30 commits, the T16–T21 commits are ancestors of `ccdfc70` (the earlier four-commit view was a shallow clone). Inventory: migrations 0001–0011; roles created outside migrations (`tooling/local/init/01-roles.sh`); 24 RLS policies. Identity policies do not check session expiry, revocation or verified state, and `identity_account_app` trusts the `academy.email` setting without a token. Inspect role reads all identity rows (`USING (true)`). No audio interface in code; no S3 dependency. `apps/api` has no `listen()`; `modules/learning`, `payments`, `assessment` contain README only. Decision: T06 is the critical path (most later tasks depend on it). T06 proceeds in two phases: design only first (no code), then Arena 1 review, then implementation with migration `0012_identity_enforcement.sql`. Open: the lesson-script source path into the Platform repo, because Arena 2 cannot read the vault. | P-INV-01 report; Arena 1 mapping. |
| 1.12 (Founder decisions and Arena 2 report, 2026-12-03) | Founder: Arena 1 takes all decisions and updates the vault; Arena 2 is the coding agent for Platform and Infra (implement, test, prepare for local pull). AWS is out of scope until local tests pass. Audio is produced and approved by the Founder's team and uploaded to S3; Platform uses the `Audio/` object keys in filename dictionary v0.3, with a configured base URL; learner access stays entitlement-checked. Faculty and duty-roster roles wait for the live platform; development is Founder-led. Arena 2 report: Platform `main` fast-forwarded 49a3057 → ccdfc70 (approved). Port 5433 is the disposable embedded PostgreSQL, not an HTTP preview; `apps/api` has no listen() entry point. Open before the next task: Arena 2's clone shows only four commits on `main`; confirm the T16–T21 history is an ancestor of ccdfc70. Next: read-only inventory mapped to T06–T31 before any implementation prompt. | Founder decisions; Arena 2 report. |
| 1.11 (Founder decisions, 2026-12-03) | T05 Mac gate passed on Platform `ccdfc70` (Node 26.14.0): typecheck exit 0; `test:local` 19 files / 61 tests on two consecutive runs, including toolchain test. Approved: (1) working model: Arena 1 plans and verifies from the vault; Arena 2 implements and runs its own gate; Arena 2 reports include commit hash, `git show --stat` and exact test summaries; (2) Arena 2 develops against embedded Postgres without a Mac return each turn; the Mac is used only at gate milestones; (3) the embedded Postgres access is temporary and development-only; (4) fast-forward Platform `main` to `ccdfc70` after the gate. Milestone structure (user proposal: Gate 1 B2C with internal AWS deployment, Gate 2 B2B, Gate 3 platform owner, public launch separate) is under discussion, not approved. | Founder decisions. Mac gate was run once, for T05 only. |
| 1.10 (T05 sandbox implementation, 2026-12-03) | Platform `21b6a1f`: identity lifecycle, verification channel, logout and recovery; 18 files / 55 tests passing in sandbox (Node 22, embedded PostgreSQL 16 beta; toolchain test excluded). Arena review: assertion changes limited to wiring plus the (a)–(i) cases. Decided follow-up before the Mac gate: attempt limit (5 wrong attempts invalidate a code), remove `ACADEMY_DEV_VERIFY_CODE` from `.env.example`, no default for `ACADEMY_PGDATABASE`, and record that RLS expiry checks are a T06 item. | Sandbox evidence only. T05 not complete until the Mac gate passes on the final commit. |
| 1.9 (Sprint 2 approval, 2026-12-03) | Founder approved Sprint 2 (T05–T08) at the gate. T05 implementation is authorised now under the scope in `academy-tech-pmo-t05-identity-scope-v0.1.md` v0.2. Each later task still needs its own prompt and evidence. | Founder approval. Not a production or release approval. |
| 1.8 (T05 scope, 2026-12-03) | Arena decisions D1–D12 for T05 recorded in `academy-tech-pmo-t05-identity-scope-v0.1.md`: Postgres store; email plus one-time code with no password or IdP; hashed 15-minute codes; 7-day sessions with logout; "interrupted" means verification pending; recovery is code re-request with a 60-second cooldown and non-disclosure; organisation verification not persisted; RLS unchanged. | Arena technical decisions for implementation. Not a production approval or provider selection. Implementation waits for the Founder's go-ahead. |
| 1.7 (Founder decisions, 2026-12-03) | Database: embedded Postgres 16 in the Arena 2 sandbox for daily implementation, with the Founder's Mac database as the periodic gate. Branches: each Arena 2 instance keeps its session branch open for the whole development (Platform `arena/4250bc0b-quint-academy-platform`; Infra its own instance branch), and merges into `main` as required. | Founder decisions recorded. Feasibility of the sandbox database is still to be checked by Arena 2. |
| 1.6 (working model, Founder direction, 2026-12-03) | Development remains local-only in posture (no deploy, no AWS, no real data), hosted on GitHub. Platform and Infra both work on `main`; no clones or extra branches; branch protection and branch-based development start after Academy development is complete. Database access for remote implementers is an open decision (Mac-run tests, embedded Postgres in the implementer's sandbox, or neither); exposing the Mac database is not recommended. | Founder direction recorded. The database-access option is not decided. T05 inventory prompt is drafted but not yet relayed. |
| 1.5 (T04 complete, 2026-12-03) | Arena 2 Platform review of fresh clone at `49a3057` passed all checks: `postgres-roles` role key is after the `...testDatabase()` spread; per-file `user:` counts did not increase; the `tests/integration` diff changes only connection configuration (no assertion, test name, SQL or fixture change); README states `academy_test` only and lists the guard prefixes; no `.env` in the commit. Git status clean. | T04 complete. Evidence: user-reported Mac runs (test:local 19 files / 47 tests twice) plus git-history review by Arena 2. No database-backed check was run in this review. T05 inventory next. |
| 1.4 (agent switch, 2026-12-03) | OpenCode usage limit reached during the final T04 read-only check. Platform handoff written to `academy-tech-pmo-platform-agent-handoff-v0.1.md`. A separate Arena 2 instance will be dedicated to Platform and another to Infra. Infra stays on standby with no active task. | Handoff only. T04 remains conditional on the two open checks. No T05 scope approved yet. |
| 1.3 (T04 committed, user-reported, 2026-12-03) | Committed and pushed `49a3057` to `main`: test database isolation, guarded reset and synthetic fixtures. Reported: resets run twice; `test:local` 19 files / 47 tests twice; typecheck clean; negative guards refuse; unset-env refusal; container, volume and `academy` unchanged. Ambient `AWS_*` variables in the verification shell were unset there, so the guard remains active for normal developer shells. | T04 complete, conditional on one open check: confirmation that the `tests/` diff changes only connection configuration. Arena will not record T04 as fully complete until that is shown. |
| 1.2 (T04 scope revision, 2026-12-03) | T04 stopped before changes: 18 integration test files hardcode `academy` and truncate it. Revised decision: tests never target `academy`. They run only against a dedicated `academy_test` database, selected by a required environment variable, and the migration and reset scripts are parameterised with the same guard. The `academy` database is left untouched. | Arena technical decision. Authorised scope widened to `tests/integration`, a shared test-database helper, `tooling/local/migrate.sh`, the new scripts, root scripts and the README. Test logic and assertions must not change. Commit and push to `main` only after all checks pass. |
| 1.1 (T03 complete, user-reported, 2026-12-03) | Frozen install from `pnpm-lock.yaml` at `e2a5a8b`; no lockfile or manifest change; direct versions match the expected set; 159 licensed packages reviewed; no install-time scripts; ten `prepare` scripts not run by install; no ignored required build; API typecheck clean and 19 files / 47 tests passing; frontend typecheck clean, 1 test passing, build succeeded; `git status` clean. | T03 complete at the toolchain-verification scope. Evidence user-reported. T04 next. |
| 1.0 (T03 licence decision, 2026-12-03) | T03 stopped at the licence gate on two MPL-2.0 packages: `lightningcss@1.33.0` and `lightningcss-darwin-x64@1.33.0`. Frozen install succeeded at e2a5a8b; 159 licensed packages reviewed (MIT 137, ISC 6, Apache-2.0 6, BSD-3-Clause 5, BSD-2-Clause 2, BlueOak-1.0.0 1, MPL-2.0 2). | Arena accepts MPL-2.0 for these two build-time transitive packages only, as unmodified tooling and not vendored into the repo. Any other flagged licence still stops the gate. T03 resumes at lifecycle-script review and verification. |
| 0.9 (T02 complete, user-reported, 2026-12-03) | Platform `e2a5a8b` on `main`, clean, remote `main` matches; Infra `cc018af` on `main`, clean, remote `main` matches; both HTTPS remotes without embedded credentials; `.env` and `.env.*` ignored in both; one tracked template `tooling/local/.env.example` (not opened); no other git repositories in the parent folder. Push permission untested. | T02 complete at read-only baseline scope. Evidence user-reported. T03 next. |
| 0.8 (T01 complete, user-reported, 2026-12-03) | Round 3 passed: `quint-academy-postgres` cleanly stopped and restarted with the volume kept; healthy within the window; `pg_isready` accepting connections; database list unchanged (`postgres`, `template0`, `template1`, `academy`). Provenance timestamps consistent (volume 14:09:39Z, container created 14:09:40Z, started 14:09:41Z). The first poll failed only because `status` is read-only in zsh. | T01 complete at the approved scope. Evidence is user-reported; Arena has not inspected the Mac directly. T02 next. |
| 0.7 (Arena decision, 2026-12-03) | Global pnpm symlink left unchanged during T01. Every Platform command runs with the pinned Node 26.14.0 bin first on PATH. Round 3 approved: clean stop and restart check of `quint-academy-postgres`, no `down`, no `-v`, no volume or container removal. | Arena technical decision, to be relayed by the Founder. The symlink is a machine-wide change outside T01 scope; revisit at T03 when the toolchain is pinned. |
| 0.6 (T01 verification, user-reported, 2026-12-03) | Non-destructive verification of the existing `quint-academy-postgres` (compose project `quint-academy-local`, service `postgres`, image `postgres:16-bookworm`, port 5433, volume `quint-academy-pg-data`, healthy, `pg_isready` accepting connections). Database list: `postgres`, `template0`, `template1`, `academy`; no unexpected user database. No data queried, no secrets read, no changes. | Verification evidence only. Repeat startup and clean stop are not yet executed and need separate confirmation. Container creation time reported as 2026-12-03 14:09Z versus 21 hours uptime; to be checked against the host clock before relying on provenance. |
| 0.5 (Founder decision, 2026-12-03) | Reuse the existing `quint-academy-postgres` container and `quint-academy-pg-data` volume as the dedicated Academy local development database, rather than creating a new isolated profile. Verification must be non-destructive: compose labels, image, port, database names and health only; no row contents, secrets or legacy databases. | Founder decision. This supersedes the "fresh profile" wording for T01 for this database only; a clean reset remains a separate, explicitly confirmed T04 step. No destructive action authorised. |
| 0.4 (T01 preflight, user-reported, 2026-12-03) | Mac preflight at Platform `e2a5a8b` (clean, `main`), Infra `cc018af` (read-only), Node 26.14.0, Corepack pnpm 11.5.2, Docker 29.8.2 / Compose v5.5.0 / OrbStack 2.2.5. Planned container `quint-academy-postgres` and volume `quint-academy-pg-data` already exist and are running on port 5433; the legacy Supabase DB was not touched. | Preflight only; no installs, no compose changes, no data inspected. Fresh-profile decision on the existing volume is open with the Founder. |
| 0.3 (Founder decision, 2026-12-03) | Recorded the access/authority answers: `main` for Platform commits, preflight with per-install confirmation, OpenCode on the Mac relayed by the Founder, read-only infra inspection for T02 preparation. | Founder decision. T01 may proceed in preflight form only; installs and any service startup need separate confirmation. |
| 0.2 (Founder decision, 2026-12-03) | Recorded G0 for Sprint 1 only (T01–T04); T01–T60 numbering governs; completion target is all four epics, with gates unchanged. | Founder decision. Execution of T01 still waits for the local/agent access and authority discussion; no later sprint is approved. |
| 0.1 | Prepared one four-epic, 15-sprint, 60-task plan with local setup first, task-level dependencies and acceptance, working-model relay, safety/release gates, 3D work and historical DT crosswalk. | Founder requested the plan. It is ready for discussion and potential approval; no task execution, green flag or public release is implied. |
