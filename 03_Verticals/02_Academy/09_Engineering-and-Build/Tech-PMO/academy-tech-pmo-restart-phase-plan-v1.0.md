---
title: "Academy Tech PMO — Restart phase plan (Phases 0–10)"
type: vertical-kb
status: active
version: v1.0
date: 2026-12-03
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
supersedes_sequencing_of:
  - "[[academy-tech-pmo-epic-sprint-task-plan-v0.1]] (S01–S15 sequence)"
  - "[[academy-tech-pmo-remaining-development-plan-v0.1]] (Phases A–E and Gates 1–3)"
  - "[[academy-tech-pmo-executive-dashboard-v0.1]] (Development row only)"
tags: [academy, tech-pmo, restart, phases, scope-control, pmo]
---

# Academy Tech PMO — Restart phase plan (Phases 0–10)

> **This is the controlling sequence for the Academy restart.** Work is done in phase order. A task outside the active phase does not start until the phase-entry rules in §3 are met and recorded. Status is kept in the companion file [[academy-tech-pmo-restart-status-and-log-v0.1]], not here. This document changes only by a numbered revision (§6).

## 1. Purpose and rules

1. **One sequence.** Phases 0–10 define what gets built and in what order. Task IDs (T01–T60, from [[academy-tech-pmo-epic-sprint-task-plan-v0.1]]) are the work items inside each phase. Sprint numbers (S01–S15) and the A–E plan are retired for sequencing.
2. **No scope creep.** Anything not listed in a phase is logged as a proposal in the status file (§7 of that file) and is not started. A proposal can enter a phase only by a recorded Founder decision and an Arena 1 update to this plan.
3. **Done means evidenced.** A phase is Done only when its *done-when* test passes with full output and exit codes, and Arena 1 records acceptance in the status file. A reported result, a code-name match, or a pushed commit is not Done.
4. **Founder gates.** Installs, AWS, deployment, real or production data, destructive git operations and any public release need explicit Founder approval recorded in the status file before they happen.
5. **Synthetic only until Phase 7.** No real learner, payment or production data is used before the approved AWS validation phase, and none is used for launch before Phase 10.

## 2. Phase summary

| Phase | Name | Tasks | Done when | Checkpoint |
|---|---|---|---|---|
| 0 | Restart foundation | T01–T04 | Clean install; tests run; reset repeats | — |
| 1 | Content in the local database | T13 (data part), T14 (read layer) | Schema and one seed command; one module per round; each round: row count matches manifest, extraction clean, nothing published | — |
| 2 | Identity and access | T05–T08 | Registration, verification, database-enforced access, internal roles; negative tests pass (unverified users refused) | — |
| 3 | Learner experience | T07, T09, T12, T14–T16 | Learner journey tested end to end on synthetic accounts | — |
| 4 | Commercial and assessment | T21–T28 | Simulated payments and human-review paths tested; no automatic pass | — |
| 5 | AI and support | T17–T20 | Denial and safe-stop tested | — |
| 6 | Mac consolidation | Founder step | Same committed migrations and seeds run on the Founder's Mac; Founder runs one approved command set; Arena 1 reports results | — |
| 7 | AWS validation | T29–T32 | Restricted AWS environment with synthetic data; working B2C build reviewed | **G1** (Founder review) |
| 8 | B2B | T33–T43 | Organisation accounts, seats, invitations, reporting reviewed | **G2** (Founder review) |
| 9 | Platform operations | T44–T51 | Admin workspaces, governance and end-to-end journeys reviewed | **G3** (Founder review) |
| 10 | Production and launch | T52–T60 | Security, privacy and accessibility tests; audio release; DNS; cutover; launch | **G4** (separate Founder launch decision) |

Phases are sequential. Phases 1 and 2 may overlap only where the status file records that the later phase's inputs are already accepted.

## 3. Phase-entry and exit rules

- **Entry to phase N:** phase N−1 is accepted in the status file (except Phase 6, which waits for Mac access), and every Founder decision listed for phase N in §4 is recorded.
- **Exit from phase N:** the *done-when* test is run on the approved toolchain (Node 26.14.0, pnpm 12.27.0, PostgreSQL 16.16), logs are saved, and the commit hash is recorded. Arena 1 then records acceptance.
- **Failing or unknown required checks** (security, privacy, payment, access, trace) stop the affected work. They do not roll into the next phase.
- **Phase 7 onward** additionally requires explicit Founder authority for any AWS, deployment or real-data action.

## 4. Phase detail

### Phase 0 — Restart foundation (T01–T04)

- **Builds:** environment and toolchain, reviewed lockfile install, isolated synthetic test fixtures, service simulators, one test entry point, safe reset.
- **Done when:** clean install; tests run; reset repeats with logs.
- **Out of scope:** any product feature, any schema change beyond the reset harness, any AWS action.
- **Founder decisions needed first:** D-01 (baseline) and D-03 (test database rule) in the status file §3.

### Phase 1 — Content in the local database (T13 data part, T14 read layer)

- **Builds:** lesson schema, a single seed command, read service for published lessons. Seed in rounds: AG M1–M8 first, then FDE, then FQP and activities. One whole module per round, all its lessons.
- **Done when (each round):** row count matches the manifest; extraction clean; nothing published.
- **Out of scope:** publishing (the publish step is not assigned to Phase 1, see D-08), learner screens (Phase 3), audio, any student access rule beyond the Phase 2 policy.
- **Founder decisions needed first:** O4 (approve the 77 approved scripts as the temporary seed version) and the seed-manifest version in use.

### Phase 2 — Identity and access (T05–T08)

- **Builds:** registration and verification (simulator channel only), sessions, database-enforced access with deny by default, separate runtime, migration and admin roles, internal roles and trace.
- **Done when:** negative tests pass, including refusal of unverified users, stale or revoked sessions and privileged bypass attempts.
- **Out of scope:** organisation, cohort, assignment and relationship scopes (Phase 8); real identity provider; any real email or SMS.
- **Founder decisions needed first:** none new. Requires D-05 (T05 status) to be resolved first.

### Phase 3 — Learner experience (T07, T09, T12, T14–T16)

- **Builds:** onboarding, shared accessible layout, persona-led home with neutral placeholders, lesson flow, formative practice, progress and resume.
- **Done when:** learner journey tested end to end on synthetic accounts, with WCAG 2.2 AA checks recorded.
- **Out of scope:** real persona artwork (Founder F1), 3D (see D-07), prepared audio release (needs approved English audio), commercial flows.
- **Founder decisions needed first:** O1 and O2 (palette and leaf-green hex) and O3 (mobile behaviour) for final tokens; placeholders can proceed without them.

### Phase 4 — Commercial and assessment (T21–T28)

- **Builds:** offer and terms in a sandbox, simulated orders, payment evidence with idempotency, entitlements and expiry, checkout, protected submissions, recorded professional review, minimum human assessment path, certificate status.
- **Done when:** simulated payment and human-review paths tested; no automatic pass or certificate issue.
- **Out of scope:** live payment provider, real charges, production pricing not yet decided, automatic formal outcomes.
- **Founder decisions needed first:** O6 (offer, terms and sandbox provider, T21) and O7 (FQP placement, T28).

### Phase 5 — AI and support (T17–T20)

- **Builds:** persona audience and charter rules, governed AI guidance, optional memory with inspect and remove, support route, denial, pause and safe-stop controls.
- **Done when:** denial and safe-stop tested, including a denied request staying denied after a later re-check.
- **Out of scope:** live AI provider in production, any persona outside the approved charters.
- **Founder decisions needed first:** O5 (T17 persona charter and audience).

### Phase 6 — Mac consolidation (Founder step)

- **Builds:** nothing new. The same committed migrations and seeds are run on the Founder's Mac.
- **Done when:** the Founder runs one approved command set and reports full output; Arena 1 compares it with the restart results.
- **Status:** parked until Mac access is confirmed.

### Phase 7 — AWS validation, checkpoint G1 (T29–T32)

- **Builds:** cost and environment comparison (T29), restricted AWS validation environment with synthetic data (T30), integrated B2C journey tests (T31), Founder review of the working B2C build (T32).
- **Done when:** Founder review of the working B2C build is recorded (G1).
- **Entry:** Phases 0–6 accepted, local tests passing, and explicit Founder authority for AWS.
- **Out of scope:** real users, real payments, production data, public access.

### Phase 8 — B2B, checkpoint G2 (T33–T43)

- **Builds:** organisation accounts and representatives, registration and reviewer workflow, organisation home, programme and seat requests, seat allocation and invitations, sponsored learner journey, sponsor reporting, credit accounting and held redemption, faculty nomination, restricted E2 deployment (T43).
- **Done when:** Founder review recorded (G2); cross-account and seat-privacy negative tests pass.
- **Founder decisions needed first:** D-604 and D-647 holds (already recorded in the vault) remain in force for affected redemption.

### Phase 9 — Platform operations, checkpoint G3 (T44–T51)

- **Builds:** role-scoped platform home, organisation review and delegation, commercial, support and sensitive-access operations, faculty and assessor workspace, auditor workspace, oversight and continuity, integration of all journeys (T51).
- **Done when:** Founder review recorded (G3); negative scope tests pass for each role.

### Phase 10 — Production and launch, checkpoint G4 (T52–T60)

- **Builds:** privacy, security, accessibility, performance and recovery tests (T52); legacy copy assessment and cutover plan (T53); domain and route confirmation (T54); release decision packet (T55); authorised cutover (T56); monitoring and support (T57); backup and recovery exercises (T58); AWS spend review (T59); post-launch backlog (T60).
- **Done when:** the separate Founder launch decision (G4) is recorded.
- **Authority:** T56 needs separate production, data and DNS authority. Nothing in this phase runs without it.

## 5. Task coverage

Every task T01–T60 has exactly one primary phase below, except where noted. "Status" is not stated here; see the status file.

| Task | Short name | Phase | Note |
|---|---|---|---|
| T01 | Local development configuration | 0 | |
| T02 | Repository baselines and permissions | 0 | |
| T03 | Reviewed lockfile and reproducible toolchain | 0 | |
| T04 | Synthetic fixtures, simulators, safe reset | 0 | |
| T05 | Registration, login, sessions, verification, recovery | 2 | Status conflict, D-05 |
| T06 | Operation context and PostgreSQL policy, separate roles | 2 | |
| T07 | Onboarding, account, preferences, privacy notice, memory entry | 2 and 3 | Listed in both phases in the restart plan |
| T08 | Internal roles, trace, minimum operational support | 2 | |
| T09 | Shared layout, palette/type, accessible navigation | 3 | Part A accepted on the other track; see D-09 |
| T10 | Inspect existing QUINT 3D source; asset brief | **Unassigned** | D-07 |
| T11 | Candidate 3D masters and web assets | **Unassigned** | D-07 |
| T12 | Persona home, Explore, learning shell | 3 | Placeholders accepted on the other track; see D-09 |
| T13 | Versioned curriculum, source lineage, protected file interface | 1 (data part) | Publish step not assigned, D-08 |
| T14 | Discovery, free preview, entitlement-dependent path | 1 (read layer), 3 | |
| T15 | Lessons, audio interface, progress, recovery | 3 | |
| T16 | Formative practice, FDE scenario selection | 3 | |
| T17 | Persona audience, charter, source and model boundaries | 5 | Founder decision O5 |
| T18 | Lumi interaction and optional memory | 5 | |
| T19 | Orbi support and human route | 5 | |
| T20 | Persona denial, Nex/Masterpod, pause and safe-stop | 5 | |
| T21 | Offer, terms, sandbox provider, transaction evidence | 4 | Founder decision O6 |
| T22 | Orders, payment evidence, idempotency, reconciliation | 4 | |
| T23 | Programme entitlements, validity, expiry | 4 | |
| T24 | Plans, checkout, purchase and renewal, communications intent | 4 | |
| T25 | Protected assessment and evidence submissions | 4 | |
| T26 | Recorded AI-conducted professional review | 4 | |
| T27 | Minimum assigned human assessment path | 4 | |
| T28 | FQP placement and portion for this epic | 4 | Founder decision O7 |
| T29 | Cost and environment comparison (AWS) | 7 | |
| T30 | Restricted AWS validation environment | 7 | Needs AWS authority |
| T31 | Integrated B2C journey tests | 7 | |
| T32 | Founder review of working B2C build | 7 | Checkpoint G1 |
| T33 | Organisation account and representative context | 8 | |
| T34 | Organisation registration and reviewer workflow | 8 | |
| T35 | Organisation onboarding, home, support routes | 8 | |
| T36 | Programme and seat requests, quote, payment evidence | 8 | |
| T37 | Seat allocation, invitations, acceptance | 8 | |
| T38 | Sponsored learner onboarding and access | 8 | |
| T39 | Sponsored assessment and results handoff | 8 | |
| T40 | Sponsor reporting and learner-change workflows | 8 | |
| T41 | Credit accounting and held redemption | 8 | D-647 hold |
| T42 | Faculty nomination and pathway status | 8 | |
| T43 | Restricted E2 deployment and review | 8 | Checkpoint G2 |
| T44 | Role-scoped platform home | 9 | |
| T45 | Organisation review, role and delegation | 9 | |
| T46 | Commercial, credit, support, sensitive-access operations | 9 | |
| T47 | Content operations, versions, publication, communications | 9 | Publish operations sit here, D-08 |
| T48 | Faculty and assessor workspace | 9 | |
| T49 | Auditor workspace and privacy operations | 9 | |
| T50 | Oversight, denied-request review, continuity | 9 | |
| T51 | Integration of all journeys and workspaces | 9 | Checkpoint G3 |
| T52 | Privacy, security, accessibility, performance, recovery checks | 10 | |
| T53 | Legacy copy assessment and cutover plan | 10 | |
| T54 | Domain, routes, callbacks, cutover plan | 10 | |
| T55 | Release decision packet | 10 | |
| T56 | Authorised production cutover | 10 | Separate authority |
| T57 | Operational monitoring and support | 10 | |
| T58 | Backup restoration, patches, recovery exercises | 10 | |
| T59 | AWS spend review | 10 | |
| T60 | Product improvements and subsequent backlog | 10 | |

## 6. Change control for this plan

- Revisions are numbered (v1.1, v1.2 …). Each revision records what changed, who approved it, and the date.
- A change to phase order, phase scope, done-when tests, or a checkpoint needs a recorded Founder decision and an Arena 1 revision.
- A change to a task's internal steps that stays inside its phase is recorded in the status file, not here.
- Work found outside the plan goes to the proposal list in the status file. It does not start until it is placed in a phase here.

## Change log

| Revision | Date | Change | Approval |
|---|---|---|---|
| v1.0 | 2026-12-03 | Created the restart phase plan (Phases 0–10) from the Founder's agreed restart sequence. Mapped T01–T60. Recorded two unassigned tasks (T10, T11) and one unassigned publish step (T13). Named the controlling sequence and the documents it supersedes for sequencing. | Founder approved the restart sequence and this plan (2026-12-03). Arena 1 prepared the document. Plan decisions D-01 to D-09 are tracked in the status file and remain open. |
