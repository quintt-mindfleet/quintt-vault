---
title: "Edu OS — Frontend Rebuild Decision & Implementation Plan"
type: vertical-kb
status: living
version: v0.3
last_updated: 2026-08-25
owner: Anand Ganesan (Founder & MD)
engineering_owner: ctopod / Codify Agent
classification: Internal — Authoritative Execution Plan
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-Build-Sequencing-v0.1]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-Frontend-Design-and-Spec-Inventory-v0.1]]"
  - "[[Edu-OS-Curriculum-Rebuild-Decision-and-Implementation-Plan-v0.1]]"
  - "[[Edu-OS-Frontend-Experiential-Design-Invariants-v0.1]]"
  - "[[Edu-OS-Refactor-Plan-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P004-B2C-Surface-Excision-v0.1]]"
  - "[[Edu-OS-ADR-P005-Institution-Provisioning-and-Student-Identity-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Frontend-Rebuild-Decision-and-Implementation-Plan-v0.1.md
tags: [edu-os, frontend, rebuild, academy-reference, phase-6, implementation-plan, ctopod]
---

# Edu OS — Frontend Rebuild Decision & Implementation Plan

> This record makes the current frontend direction durable. It is the execution plan for the EDU OS frontend rebuild and is intentionally separate from curriculum authoring. Curriculum redesign is now a parallel governed EDU OS workstream recorded in [[Edu-OS-Curriculum-Rebuild-Decision-and-Implementation-Plan-v0.1]]. No implementation decision in this record permits a canonical change, a backend contract rewrite, or a deployment.

## 1. Decision

EDU OS will undergo a **controlled frontend presentation and route-composition rebuild inside the existing `edu-os-frontend` repository**. The current Academy frontend is the reference implementation for the shell, learner information architecture, component language, motion discipline, responsive behavior, and governance-visible presentation. Academy is **not** copied wholesale and does not replace EDU OS’s broader institutional product surface.

The rebuild preserves the EDU OS system boundary: the frontend consumes governed API contracts; tenant, identity, role, consent, aggregate-only, and audit guarantees remain enforced by the API, platform, and inference layers. The frontend may render governance state, but it must not recreate governance policy in client code.

This decision changes the interpretation of the older Phase-6 wording “migrate/wire/extend of the BUILT shell” into **presentation-layer rebuild plus contract-preserving integration**. It does not change the locked 8-layer architecture, five-repository topology, R39 experiential invariants, EDU OS intelligence line, ADR-P002 authorization model, or ADR-P004 institutional-only boundary. The curriculum rebuild is now a parallel workstream with its own source, authoring, asset, assessment, and ingestion gates; the frontend consumes its stable structured contract rather than authoring content inside the frontend lane. R33 and R40 require maintenance reconciliation as execution evidence accumulates; neither is silently treated as updated by this record.

## 2. Why this decision is necessary

The synced vault describes a broad 5+1 EDU OS product: Student, Faculty, Compliance, Management, Admissions/Lifecycle, and Master Orchestrator. The architecture places their UI modules in one frontend repository and their governed capabilities across the API, tutor, platform, and infra repositories. The current EDU OS frontend therefore cannot be discarded as if it were only a learner app.

The code baseline shows a different problem. `edu-os-frontend` contains the broader route surface and real query seams, but its root composition remains coupled to demo/stub providers, tour overlays, pathname-selected sidebars, and legacy shell infrastructure. The Academy frontend has the cleaner reusable shell and learner composition, but still contains Academy-specific B2C routes and product assumptions that are forbidden in EDU OS. The engineering target is consequently not “copy Academy” and not “keep EDU shell”; it is **port Academy’s proven experience pattern while preserving and rehousing EDU OS capability**.

The current local verification baseline is part of this decision record. The EDU OS frontend build passes, but typecheck fails on two strict-null errors in `src/routes/admin.roster.tsx`; its browser suite fails before useful execution because of Playwright dependency/configuration mismatch and missing Supabase test environment variables. The backend API typechecks/builds but its local tests lack environment variables. The platform typechecks only after a legacy peer-dependency bypass and its RLS-equivalence test fails closed when Postgres is unavailable. These are gates to repair, not reasons to claim the product is green.

## 3. Governing constraints

| Constraint | Binding rule for this rebuild |
|---|---|
| Repository topology | One EDU OS frontend repository. Persona separation is by route and role guard, not by frontend repo fork. |
| Academy relationship | Academy frontend is an experience reference and source of reusable presentational patterns. Its B2C product routes are not imported. |
| Backend/platform boundary | Preserve EDU OS API/platform capability and governance seams. Frontend calls the API; it does not read the database or tutor directly. |
| Governance | Render abstention, citations, audit references, consent state, refusal states, escalation, k-floor/aggregate semantics, and credential gates where applicable. |
| Data grain | Management and government remain aggregate-only. Guardian remains comprehension-only. No behavioural or predictive surfaces may be introduced. |
| Institutional boundary | No pricing, payment, self-enrollment, self-issued B2C certificate, or Academy self-service assumptions. Institution-provisioned login remains the EDU OS model. |
| Curriculum | Curriculum authoring and source transformation are governed by the separate curriculum rebuild plan. Frontend work consumes the stable structured contract and may not invent curriculum content or silently change source/assessment semantics. |
| Deployment | No Fly.io, Cloudflare, hosted API, hosted database, or production deployment in this workstream. Local build and rendered verification only. |
| Design workflow | OpenCode/Codify creates structure, route composition, contracts, wiring, and tests first. Visual polish is applied only to structured surfaces. |
| Change discipline | Locked canon is not edited here. Any required canonical change becomes a proposal to Strategy. Function-local and active vertical execution records may be updated directly under assert-gated discipline. |
| Verification | Build, typecheck, browser rendering, API contract, and database/security proof are separate gates. A green build does not substitute for rendered or hosted proof. Curriculum contract and content QA are separate gates. |

## 4. Target frontend architecture

The target app has five explicit layers.

| Layer | Responsibility | Authority boundary |
|---|---|---|
| Root/session composition | Resolve session and role context, select public versus authenticated shell, establish error boundaries | Auth/API session contracts; no client-fabricated tenant or role authority |
| Application shell | Responsive navigation, role-conditioned destinations, identity, governance status, accessibility | Route allowlist and role context; no hidden persona access |
| Containers/routes | Fetch data, bind contracts, manage loading/error/empty/refusal states, trigger mutations | Codify-owned; all endpoint and governance logic remains here |
| Presentational components | Academy-derived visual system, learner scenes, cards, tables, progress, governance blocks, motion | Pure typed props/events; no fetch, auth, tenant, or policy logic |
| Verification surface | Unit/contract/browser evidence, route matrix, screenshot/render checks, failure-state checks | Build discipline; no “looks right” acceptance without behavior evidence |

The component-contract firewall is mandatory. A presentational component may be replaced or visually polished only if its typed prop/event contract remains stable. Data-fetching and governance logic do not move into generated or visually polished leaf components.

## 5. Implementation sequence

Execution proceeds in packets. Each packet must follow: read-only discovery → explicit assertions → minimal write set → one logical commit → local verification → push to the repository remote. A packet aborts before write if its expected file counts, repository root, branch, or clean-state assertions fail.

### Packet 0 — Register and baseline lock

**Purpose:** establish the implementation record, freeze the route/capability inventory, and record current gate failures.

**Actions:** confirm the current `edu-os-frontend` repository root and branch; snapshot route-to-capability mapping; snapshot Academy reference files; record current typecheck/build/browser-test state; define the OpenAPI/client boundary for post-freeze institutional endpoints; update R40/R33 maintenance references only after the first implementation evidence exists.

**Exit gate:** baseline manifest committed; no target capability is unowned; known failures are listed with owners and do not disappear into chat context.

### Packet 1 — Root composition and shell rebuild

**Disposition:** REBUILD presentation layer; preserve route destinations and role authority.

**Actions:** replace the EDU OS root composition with the Academy-style authenticated-shell pattern; remove root-level dependence on `StubProvider`, `StubCaveatBanner`, tour-first composition, and pathname-driven contextual sidebar heuristics where their responsibilities are not part of a governed route; introduce one responsive shell with explicit role-conditioned navigation; retain EDU OS student, faculty, institution-admin, guardian, government, school, escalation, and policy destinations in a route matrix.

**Exit gate:** all allowed routes resolve through the intended shell; public/auth routes have no authenticated navigation; role-inappropriate routes render explicit refusal/redirect states; no route silently disappears.

### Packet 2 — Academy-aligned design system and presentational primitives

**Disposition:** REBUILD/KEEP by component.

**Actions:** converge EDU OS styling on the Academy token vocabulary and presentational patterns; establish typed primitives for shell navigation, cards, KPI/metric cells, progress, empty/loading/error states, lesson chrome, governance pill, citation, abstention, audit microline, escalation, and refusal; remove legacy aliases only after their consumers are migrated; keep all semantic governance colors and no-timer rules intact.

**Exit gate:** component inventory and prop contracts recorded; no data fetch or authorization logic in presentational components; accessibility keyboard/focus states visible; token and component ownership unambiguous.

### Packet 3 — Student learner-experience rebuild

**Disposition:** REBUILD/WIRE.

**Actions:** rebuild dashboard, progress, course/module navigation, lesson player, assessment, mastery state, and tutor presentation using EDU OS query/client functions. Port Academy’s three-level learner information architecture and scene-based lesson presentation only where the EDU OS contracts support it. Render the binary mastery loop, concept remediation, section-scoped re-teach, escalation, citations, abstention, audit reference, and no-visible-timer pacing. Consume the stable structured curriculum contract produced by the separate curriculum rebuild workstream; do not author or silently rewrite curriculum content inside the frontend.

**Exit gate:** the local learner slice runs against controlled API fixtures or a local backend; dashboard→module→lesson→assessment→mastery/re-teach is navigable; grounded, abstained, error, and refusal states are rendered; no mock fallback remains in the exercised product path.

### Packet 4 — Institutional surfaces inside the same shell

**Disposition:** EXTEND/WIRE, with REBUILD presentation where needed.

**Actions:** rehouse faculty, escalation, institution-admin roster, school analytics, government aggregate analytics, and guardian mastery inside the new shell. Preserve EDU OS endpoint shapes and role/refusal semantics. Represent backend-incomplete surfaces honestly rather than fabricating operational data. Keep the government and management screens structurally incapable of rendering individual rows; keep guardian surfaces structurally limited to comprehension/mastery/certificate facts.

**Exit gate:** route/role matrix passes; admin provisioning surfaces explicit 403/refusal states; government/management render aggregate-only data; guardian renders no behavioural or predictive fields; all institutional calls use the selected typed-client boundary.

### Packet 5 — Void-surface removal and contract convergence

**Disposition:** VOID only for forbidden or obsolete surfaces; REBUILD/WIRE for retained capabilities.

**Actions:** remove Academy/B2C remnants, pricing/payment/self-enrollment/self-issued certificate assumptions, demo-only student fallbacks, and obsolete stub/tour machinery from product paths. Converge post-freeze institutional endpoints onto the frozen OpenAPI/generated-client boundary or record an explicit contract amendment before use. Do not delete an EDU OS capability merely because its current screen is incomplete.

**Exit gate:** forbidden B2C string/surface scan is clean; no unintended mock/stub fallback is reachable; no hand-kept contract drift remains unrecorded; route/capability matrix has a disposition for every removed file and route.

### Packet 6 — Hardening and local release candidate

**Disposition:** EXTEND.

**Actions:** repair strict typecheck; make Playwright dependency/configuration single-version and environment-complete; add deterministic route and governance rendering tests; add accessibility and responsive checks; run local build plus rendered browser verification; produce a release-candidate manifest and a known-limitations record.

**Exit gate:** typecheck green; lint policy green or classified warnings; build green; browser suite green; rendered shell and learner journey inspected; no deployment performed; commit history and remote are current.

## 6. Surface disposition matrix

| Surface cluster | Target disposition | First packet | Preservation rule |
|---|---|---:|---|
| Root route and app shell | REBUILD | 1 | Replace composition; retain route/role coverage. |
| Student dashboard/progress | REBUILD/WIRE | 3 | Preserve EDU queries and governed states; use Academy layout language. |
| Course/module/lesson | REBUILD/WIRE | 3 | Preserve EDU curriculum/access contracts; no content rewrite. |
| Tutor answer surface | REBUILD/WIRE | 3 | Citation, abstention, audit, style, and escalation are mandatory. |
| Assessment/mastery/remediation | REBUILD/WIRE | 3 | Use server scoring and binary concept state; no local grading. |
| Faculty and escalation | EXTEND/REBUILD | 4 | Preserve teaching-scope and human-escalation rules. |
| Institution admin roster | EXTEND/REBUILD | 4 | Preserve `provision_membership()` and explicit DB refusal semantics. |
| School analytics | EXTEND/REBUILD | 4 | Aggregate cohort view only; no individual resolution. |
| Government channel | EXTEND/REBUILD | 4 | Use aggregate release functions/proof apparatus only. |
| Guardian | EXTEND/REBUILD | 4 | Comprehension-only, verified relationship and consent gates. |
| Policy/legal/accessibility pages | KEEP/REBUILD presentation | 1/2 | Keep institutional truth; align shell and visual system. |
| Payments/pricing/self-onboarding/B2C certificate | VOID | 5 | Do not reintroduce ADR-P004-forbidden surfaces. |
| Curriculum content and ingestion | SEPARATE PARALLEL WORKSTREAM | CR-0/CR-1; learner-surface convergence after contract freeze | Curriculum source, authoring, assets, assessments, and ingestion live in the separate curriculum rebuild plan; frontend consumes the stable structured contract. |
| Internal observability UI | DEFER | — | Separate from governed EDU OS product-DD surface unless explicitly routed. |

## 7. Quick-build order after Packet 0

The first usable vertical slice is deliberately narrow:

1. Root composition and Academy-aligned shell.
2. Student dashboard and progress using EDU OS data functions.
3. Course/module/lesson navigation and lesson chrome.
4. Tutor governance rendering: grounded answer, citation, abstention, audit, escalation.
5. Typecheck/browser gate repair.

The curriculum source baseline and mechanical extraction may run in parallel with this learner slice, but the frontend must not consume an unapproved content contract. Only after the learner slice is locally rendered and verified should institutional pages be moved into the new shell. This sequencing maximizes leverage while limiting the risk of spending design effort on surfaces whose contracts or role boundaries are still unclear.

## 8. Explicit non-goals and abort conditions

The following are outside this frontend implementation plan: curriculum authoring and curriculum ingestion implementation inside the frontend repository (they are governed by the separate curriculum rebuild plan); backend schema redesign; new inference providers; Fly.io/Cloudflare/hosted deployment; production configuration changes; payment or pricing; B2C enrolment; autonomous role/tenant decisions; client-side grading; behavioural or predictive inference; and a second EDU OS frontend repository.

Execution must abort before write if the target repository is not `quintt-mindfleet/edu-os-frontend`, the branch is not the intended feature branch, the working tree is not clean, expected source-file counts differ without a refreshed discovery record, the route/capability manifest has fewer entries than the current baseline, a proposed deletion lacks a disposition, an API call lacks a frozen/approved contract path, or a generated component changes a typed container contract.

## 9. Durable ownership and reporting

Codify Agent owns code implementation. Brain/ctopod owns architecture interpretation, packet boundaries, assertions, risk flags, and status reconciliation. AG remains the copy-paste conduit and the sole end-session trigger. Every completed packet pushes its logical commit to the selected GitHub repository; after any vault or repository push, AG must re-sync this project before the next reasoning cycle.

The next durable record after this plan is the Packet-0 baseline manifest. It must record the exact checked-out repository heads, route/capability matrix, client-contract decision, current test failures, and the packet owner. It must not contain a chat-only assumption.

## 10. Status

| Item | Status at this record |
|---|---|
| Frontend rebuild direction | Decided: single-repo controlled rebuild using Academy as experience reference |
| EDU OS backend/platform preservation | Decided: preserve; no backend redesign in this plan |
| Curriculum redesign | Explicitly deferred to separate review |
| Deployment | Explicitly deferred; local/GitHub implementation only |
| Packet-0 baseline manifest | Next action; not yet authored |
| Packet-1 shell rebuild | Planned; blocked on Packet 0 |
| R33/R40 status reconciliation | Owed after Packet-0 evidence; not silently assumed complete |

## References

[1]: [[Edu-OS-System-Architecture-v0.1]]
[2]: [[Edu-OS-Scope-and-Build-Status-Map-v0.1]]
[3]: [[Edu-OS-Build-Sequencing-v0.1]]
[4]: [[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]
[5]: [[Edu-OS-Frontend-Design-and-Spec-Inventory-v0.1]]
[6]: [[Edu-OS-Frontend-Experiential-Design-Invariants-v0.1]]
[7]: [[Edu-OS-Refactor-Plan-v0.1]]
[8]: [[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]
[9]: [[Edu-OS-ADR-P004-B2C-Surface-Excision-v0.1]]
[10]: [[Edu-OS-ADR-P005-Institution-Provisioning-and-Student-Identity-v0.1]]
[11]: https://github.com/quintt-mindfleet/academy-frontend/tree/main "Academy frontend reference repository"
[12]: https://github.com/quintt-mindfleet/edu-os-frontend/tree/main "EDU OS frontend repository"
[13]: https://github.com/quintt-mindfleet/edu-os-api/tree/main "EDU OS API repository"
[14]: https://github.com/quintt-mindfleet/edu-os-platform/tree/main "EDU OS platform repository"

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.3 | 2026-08-25 | **Contradiction closure.** Reconciles the remaining Packet-3, surface-matrix, quick-build, and non-goal text so curriculum rebuild is an active parallel governed workstream. Frontend consumes the stable structured contract; curriculum authoring and ingestion do not occur inside frontend packets. | Brain / ctopod with Founder direction |
| v0.2 | 2026-08-25 | **Scope reconciliation.** Curriculum redesign is now an active parallel governed workstream, linked to the durable curriculum rebuild plan. The frontend lane remains responsible for rendering the stable structured curriculum contract, not authoring or silently changing curriculum content. | Brain / ctopod with Founder direction |
| v0.1 | 2026-08-25 | Initial durable decision and implementation plan. Records single-repo controlled frontend rebuild; Academy as experience reference only; preservation of EDU OS institutional capabilities and governance boundaries; curriculum and deployment exclusions; packetized implementation sequence; surface disposition matrix; assertions, gates, ownership, and Packet-0 next action. | Brain / ctopod with Founder direction |

*This record is an execution plan. It does not authorize code or deployment by itself; each packet requires its own discovery, assertions, commit, verification, and push.*
