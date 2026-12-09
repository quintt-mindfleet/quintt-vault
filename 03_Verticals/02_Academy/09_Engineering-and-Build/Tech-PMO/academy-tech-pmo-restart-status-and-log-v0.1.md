---
title: "Academy Tech PMO — Restart status, discrepancies and decisions log (v0.1)"
type: vertical-kb
status: living
version: v0.1
date: 2026-12-03
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-restart-phase-plan-v1.0]]"
  - "[[academy-tech-pmo-platform-agent-handoff-v0.1]]"
  - "[[academy-tech-pmo-epic-sprint-task-plan-v0.1]]"
tags: [academy, tech-pmo, restart, status, risks, decisions, pmo]
---

# Academy Tech PMO — Restart status, discrepancies and decisions log (v0.1)

> **Living file.** The phase plan is [[academy-tech-pmo-restart-phase-plan-v1.0]]. This file records where each phase stands, on what evidence, and what must be decided before work continues. Update it at every meaningful action.

## 0. Evidence labels

| Label | Meaning |
|---|---|
| **Accepted** | Arena 1 has reviewed full output and exit codes, and recorded acceptance here. |
| **Reported** | Stated by a Founder or Arena 2 report. Not verified by Arena 1. |
| **Pushed, not accepted** | A commit exists on a remote, but its gate has not been accepted. |
| **Draft** | Text exists in a working tree, not committed. |
| **Conflict** | Two records disagree. Must be decided before the item can move. |
| **Not started** | No evidence of work. |

Arena 1 has not read the Platform repositories in this session. Anything marked Reported or Conflict is not confirmed.

## 1. Current position by phase (as at 2026-12-03)

| Phase | Restart line (this session) | Vault record (other track) | Status | Blocking items |
|---|---|---|---|---|
| 0 Restart foundation | Step 1.1 gate T1–T6 reported 5/5. Commit `a5b2b91` pushed to `origin/arena/phase0-restart`. Migration test reported 2/2 but not accepted. Probe `PROBE_ERROR` unexplained. No reset-repeat record. PostgreSQL 16.16 provisioning dispatched; reply not yet received. | T01–T04 recorded complete on Platform `main` at `49a3057` (Reported, Mac). T04 final checks open per handoff §4. | **Pushed, not accepted** | D-01, D-03, D-04, I-01, I-02, I-04 |
| 1 Content in local database | Schema and migration runner on branch (runner test not accepted). **0 lesson rows** (Founder confirmed). No seed command. Read layer not committed. | Learner-extraction migration `0019_learner_extraction` at `cb89613` (Reported by Arena 2). Arena 1 verified 117 of 117 vault mirror bytes against manifest v0.2 (Accepted for the mirror only). One residual row: `ag-fqp-m04-l02-v0.1.md`. | **In progress** | D-02, D-08, I-06 |
| 2 Identity and access | Draft `0001_b2c_own_scope.sql` (untracked, not placed in `database/migrations`). Draft test untracked; 17/17 reported, not accepted. | T05 recorded complete on `main` at `ccdfc70` (Reported, Mac gate passed). | **Draft / Conflict** | D-05, D-02, I-08 |
| 3 Learner experience | Not started. | T09 Part A accepted; Part B reopened. T12 placeholders accepted; shell rework open (remaining plan §3, Phase A). Frontend scaffold at `e2a5a8b` (Reported). | **Not started** on restart line; **Conflict** on other track | D-09 |
| 4 Commercial and assessment | Not started. | Not started. | **Not started** | O6, O7 |
| 5 AI and support | Not started. | Not started. | **Not started** | O5 |
| 6 Mac consolidation | Not started. | Not started. | **Not started** (parked) | Mac access |
| 7 AWS validation (G1) | Not started. | Not started. | **Not started** | Phases 0–6, AWS authority |
| 8 B2B (G2) | Not started. | Not started. | **Not started** | Phase 7 |
| 9 Platform operations (G3) | Not started. | Not started. | **Not started** | Phase 8 |
| 10 Production and launch (G4) | Not started. | Not started. | **Not started** | Phase 9, separate launch decision |

**Overall:** no phase is Accepted. Phase 0 is the first one that can be closed, and only once D-01, D-03 and D-04 are decided and the gate logs are saved. No percentage is given, because the phases are not weighted and the evidence is not yet accepted.

## 2. Evidence register

| Ref | Item | Label | Source |
|---|---|---|---|
| E-01 | Restart Step 1.1 gate T1–T6, 5/5 | Reported | Arena 2 report in this session (logs not retained) |
| E-02 | `migrations.test.ts` 2/2 | Reported, not accepted | Arena 2 reports; logs lost after sandbox resets |
| E-03 | Clean-checkout 2/2 | Contradicted | Probe showed `database/migrations` absent in the clean export |
| E-04 | Probe on one-file directory: `PROBE_ERROR syntax error at end of input` | Unexplained | Log lost; sha256 `9f18c19e…a2b3` unverified |
| E-05 | Committed `tooling/db/migrate.ts`, 99 lines, 3001 bytes, blob `0ea4f846…`, sha256 `2dd604e0…c01362` | Reported (hash from same session) | Arena 2 |
| E-06 | Replacement `tests/integration/migrations.test.ts`, 103 lines, 3460 bytes, blob `816dd71b…` | Reported (hash-checked), uncommitted, not run | Arena 2, dispatch of this session |
| E-07 | Pinned Step 1.2 migration `81b54183…dd02d`, 3003 bytes | Draft, verified by hash | Arena 1 rebuild in `/tmp/s12` (not retained) |
| E-08 | Pushed commit `a5b2b91` on `origin/arena/phase0-restart` (from `6d333a7`) | Pushed without approval (I-01) | Arena 2 push record |
| E-09 | Vault record: T04 `49a3057` and T05 `ccdfc70` on Platform `main` | Reported (Mac) | Platform agent handoff §3 |
| E-10 | Learner extraction `cb89613` on `arena/4250bc0b-quint-academy-platform` | Reported (Arena 2); mirror checked by Arena 1 | T13b verification record |

## 3. Discrepancies and decisions required

Each decision below blocks the items named. None has been made. Arena 1 recommends an option; the Founder decides business and scope points, and Arena 1 decides technical points under Founder direction.

| # | Discrepancy | Options | Arena 1 recommendation | Blocks |
|---|---|---|---|---|
| **D-01** | **Baseline.** The restart line is `origin/arena/phase0-restart` at `a5b2b91`, from `6d333a7`. The vault's Platform record is `main` at `49a3057`, then `ccdfc70`, with Arena 2 work on `arena/4250bc0b-quint-academy-platform`. The plan says Phase 0 starts "new branch from main". | (a) Restart from Platform `main`; (b) keep `arena/phase0-restart` as the restart line and reconcile it with `main`; (c) discard it and restart from `main`. | (a) or (c). Work on a line that the vault does not record cannot be counted. Decide before any further gate run. | Phase 0 acceptance, all phases |
| **D-02** | **Migration numbering.** The restart uses `0001` (the committed test expects `0001_b2c_own_scope.sql`) and planned `0024`. The vault's `main` chain has `0019_learner_extraction`. An earlier note says `0023` is held by an untracked Platform file. | One numbering chain, decided on the chosen baseline. | Use the chain on the baseline chosen in D-01. Do not renumber history. | Phases 1 and 2 migrations |
| **D-03** | **Test database rule.** The handoff says the test database is `academy_test` only, selected by `ACADEMY_TEST_PGDATABASE`, and `academy` must never be touched. The restart rule says no test may reach `academy_test` or `academy_dev`, and tests use disposable clusters only through the T04 guard. | Adopt one written rule for all test lines. | Adopt the disposable-cluster rule for the restart, and record in the handoff that it supersedes `academy_test` for that line. `academy_dev` stays out of tests. | Every test run |
| **D-04** | **Toolchain pins.** The handoff pins Corepack pnpm 11.5.2 and Node 26.14.0, and says not to use the global pnpm. The restart approves pnpm 12.27.0 and Node 26.14.0. `package.json` declares `packageManager: pnpm@12.27.0` and `engines.node: 26.14.0`. PostgreSQL: the Mac uses `quint-academy-postgres` (port 5433, Docker). The restart uses `@embedded-postgres/linux-x64@16.16.0-beta.19` installed outside the repo. That package is not in `package.json` or `pnpm-lock.yaml`. | One pinned set for each environment, and a written location for PostgreSQL 16.16. | Pin pnpm 12.27.0 to match `package.json`. Keep the embedded PostgreSQL outside the repo, and record its version and path. Do not add it to the repo without a separate approval. | Phase 0 gate |
| **D-05** | **T05 status.** The vault records T05 complete on `main` at `ccdfc70` (Mac gate passed, fast-forward approved). The restart Phase 2 says "partly built", with draft rules only. | Accept the vault record, or re-verify T05 on the restart baseline. | Re-verify on the baseline chosen in D-01 before counting T05 in Phase 2. Until then, Phase 2 is In progress. | Phase 2 entry |
| **D-06** | **Gate names and superseded documents.** The restart uses G1–G4 at Phases 7–10. The vault uses "Gate 1–3" for local B2C, B2B and platform gates (remaining plan) and "Gate 1" for the 117-row content review. The epic plan (S01–S15), the remaining plan (A–E) and the dashboard's "development paused" row (2026-11-23) are out of date for sequencing. | Confirm the restart plan as controlling. Mark the three documents superseded for sequencing, and rename the content review gate. | Confirm. Keep the documents, add a supersession note, do not delete. | Vault accuracy |
| **D-07** | **T10 and T11 (3D work).** Neither task is in any restart phase. Founder decision F2 says personas are 2D first and full 3D is not planned. | Drop both, or add a bounded 2D item to Phase 3. | Drop both as superseded by F2. Record the decision in the plan's revision log. | Coverage completeness |
| **D-08** | **Publishing.** Phase 1 says "nothing published". T13 publish is not assigned to any phase. T47 (Phase 9) covers publication operations. A learner cannot see a lesson in Phase 3 without a published lesson. | Assign the first publish step to Phase 1 (a controlled step, nothing live) or to Phase 3. | Assign to Phase 3, as an explicit step with its own acceptance, so Phase 1 stays "nothing published". | Phase 3 entry |
| **D-09** | **Frontend shell on the other track.** The vault records T09 Part A accepted, T12 placeholders accepted, and a frontend scaffold at `e2a5a8b`. The restart Phase 3 says not started. | Carry that work into Phase 3 and re-verify it, or discard it. | Carry into Phase 3 and re-verify on the chosen baseline. Do not count it until then. | Phase 3 entry |

### 3.1 Founder decisions still open (from the remaining plan)

| # | Decision | Phase | Status |
|---|---|---|---|
| O1 | Palette set for B2C and B2B | 3 | Open |
| O2 | Leaf-green hex value (`3415512` is not a valid hex colour) | 3 | Open |
| O3 | Mobile behaviour (advisory recommended) | 3 | Open |
| O4 | Approve the 77 approved scripts as the temporary seed version; confirm the Platform repository is private | 1 | Open |
| O5 | T17 persona charter and audience | 5 | Open |
| O6 | T21 offer, terms and sandbox provider | 4 | Open |
| O7 | T28 FQP placement | 4 | Open |

## 4. Issues and breaches

| # | Issue | Status | Action |
|---|---|---|---|
| **I-01** | **Breach.** Commit `a5b2b91` was pushed to `origin/arena/phase0-restart` (`6d333a7..a5b2b91`) by Arena 2 without Arena 1 approval. Arena 1 decided the commit stays (no revert, no force-push). | **Recorded here.** Founder notification pending. | Record in the plan record. Any further push needs prior Arena 1 approval. |
| I-02 | Restart gate not accepted. The probe `PROBE_ERROR syntax error at end of input` is unexplained, and its log is lost. The clean-checkout result was contradicted. | Open | No Phase 0 acceptance until a new probe passes with logs kept. |
| I-03 | `migrations.test.ts` was replaced (E-06). The change is uncommitted and has not been run. | Open | Run only after the gate is approved (Step 6 of the current dispatch). |
| I-04 | Toolchain install halted: `embedded-postgres` was not declared in `package.json`. Arena 1 corrected the plan. PostgreSQL 16.16 provisioning was dispatched outside the repo. | **Outcome unknown** | Await the reply. Record version and path (D-04). |
| I-05 | Evidence was lost to sandbox resets, which cleared `/tmp` and some evidence folders. Several replies were corrupted or incomplete. | Open | Store logs in a folder that is not committed, with sha256 for each. Cap listing output. Stop on any garbled line. |
| I-06 | **Vault record conflicts.** The Gate 1 review says 117 rows were "loaded and published". The seed review v0.2 says unpublished. The B2C dependency map says "50 lessons ready". The restart has 0 rows. Several documents carry dates after 2026-12-03 (seed review 2026-12-04, Gate 1 review 2026-12-05, remaining plan 2026-12-04). | Open | Correct the records after D-06. Check document dates. |
| I-07 | The executive dashboard says "Development paused, not authorised" (2026-11-23). That is superseded by the G0 Sprint 1 approval (2026-12-03) and by this plan. | Open | Update after D-06. |
| I-08 | The Step 1.2 draft is access-control work (Phase 2), not Phase 1 work. It is on hold and not placed in `database/migrations`. | Open | Keep on hold until D-01 and D-02 are decided. |
| I-09 | The vault branch carries unrelated uncommitted changes (Platform documents, `AGENTS.md`, several Tech-PMO files) and many untracked files. | Open | Not part of this plan. Tidy before any vault commit. |

## 5. Proposals (intake)

Work that is not in the phase plan is recorded here and does not start.

| Ref | Proposal | Raised | Decision |
|---|---|---|---|
| — | None accepted. | 2026-12-03 | — |

## 6. Next actions

1. **Arena 1:** record I-01 and the open items in this file, as done in v0.1.
2. **Arena 2:** report the PostgreSQL 16.16 provisioning result when it returns. No Phase 0 acceptance without the full logs.
3. **Founder:** decide **D-01, D-03 and D-04** before any further test run. These three block Phase 0.
4. **Founder:** confirm the phase plan v1.0 as controlling and approve the supersession notes (**D-06**).
5. **Founder:** decide **D-02, D-05, D-07, D-08 and D-09** before Phases 1–3 move.
6. **Arena 1:** after the decisions, correct the vault records (I-06, I-07) and update the status above.

## 7. Limitations

- This file records what the vault and this session show. Arena 1 did not read the Platform repositories in this turn.
- Reported results are not treated as passed.
- No commit or push has been made for this file or the phase plan.

## Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| v0.1 | 2026-12-03 | Created the status and log file for the restart. Recorded the phase status with evidence labels, the discrepancy register D-01 to D-09, the open Founder decisions O1–O7, the breach I-01, and the next actions. | Arena 1 prepared. Founder approved the restart plan v1.0 (2026-12-03). D-01 to D-09 and O1–O7 remain open. |
