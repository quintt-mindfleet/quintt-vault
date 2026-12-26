---
title: "Academy Tech PMO — Arena 2 Phase 3 repository-content review dispatch"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-current-content-coverage-audit-request]]"
  - "[[academy-tech-pmo-arena2-content-audit-reconciliation-correction-v0.3]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, content, repository-api, dispatch]
---

# Arena 2 Phase 3 repository-content review dispatch

## Objective

Enable Founder review of the complete Phase 3 Academy programme journeys using the content already held in the development repository and its repository-backed API/data layer. Arena 2 development is intentionally DB-independent. Treat repository content as the development data source and as the controlled source from which later Mac database migrations/seeds will be validated. This is a Phase 3 development/review task, not a database, publication, or release task.

This dispatch responds to the user's clarified intent: **all programme lessons must be available for Phase 3 Founder inspection without a database and without enrolment/entitlement restrictions obscuring the development review.** Do not expand this task into learner enrolment, commercial policy, publication, or launch decisions.

## Repository/source identity

Before work, record the current platform repository, branch, exact HEAD, worktree state, and toolchain. The previous audit reports platform branch `arena/47675e82-quint-academy-platform` at `20da8c68f7dcbf4f23f0355f2822773c712ed55b`; confirm the actual current checkout before relying on that snapshot. Read the latest Vault branch `arena/1ea74784-quintt-vault`, especially the controlling restart plan/status ledger and the audit request/reconciliation correction. If a Vault record is not in the branch's latest commit, report the source mismatch and use the accessible authoritative record; do not assume Drive is the only Vault source.

## Scope

### Required content inventory and mapping

Use authoritative Vault content sources and manifest v0.3 (or a later controlling version) to map each Phase 3 programme item to the repository:

- four programmes and all 21 modules;
- all 77 lesson IDs and full learner-safe lesson bodies;
- all 82 practice/activity IDs and their prompts/instructions and required response/feedback structure;
- 12 FDE scenarios and their mapping to the five FDE project activities;
- programme/module overviews needed by the reviewed screens;
- any Phase 3 assessment/learning-path payload required by a journey screen.

The prior audit reports 77/77 lesson bodies and 82/82 practice IDs resolve in repository fixtures, 12 rendered overviews, four programme payloads, and seven static assessment projections. It also reports 8 authored module overviews not represented, one FDE M1 overview unrepresented, three programme-definition sources unmapped, and held lesson/practice content present in development fixtures. Re-check these against the confirmed current platform HEAD and exact source mappings; do not assume earlier counts are runtime verification.

For each item, record stable ID, Vault source/version, manifest disposition, repository data/fixture path, repository-backed service/API mapping, route/screen, required state/media, and whether Founder can inspect the complete learner-safe content. Separate missing from present-but-not-wired, present-but-gated, partial, stale, and internal-only.

### Phase 3 development-review behavior

- Make every learner-safe lesson and activity needed for the Founder’s Phase 3 review reachable through the repository-backed development path. This is developer/reviewer access, not learner entitlement.
- Do not hide content from the Founder’s development review because of enrolment, payment, cohort, or entitlement state. Keep such business rules separate from the development-review data path.
- Preserve visible, factual development-review cues; do not imply a learner is enrolled, entitled, paid, certified, or released.
- Do not expose `agent_scope: internal-exclude`, faculty-only, protected assessor, secret, or other non-learner material through learner-facing payloads or browser bundles. Use only the learner-safe portions required for review. Do not copy internal notes into fixtures.
- Repository-backed sources should use stable IDs and consistent content shape so they can inform later migrations/seeds. Do not connect to a DB, create a second competing content source, or change the accepted historical 129-row DB evidence.

## Work sequence

1. **Read-only baseline:** verify the latest platform HEAD and generate a complete source-to-screen/API inventory. Reconcile the known audit exceptions. No database required.
2. **Implement only evidenced Phase 3 gaps:** if lesson/activity content is missing or not reachable, implement the smallest repository-backed data/API/UI slice to make it reviewable. Do not refactor unrelated access, enrolment, payment, release, or Phase 4+ flows.
3. **Validate without DB:** run appropriate repository-only tests, typecheck/build if supported by the current toolchain, and frontend/API integration checks using the repository-backed data path. Do not start a database or use Supabase. Report exact commands, exit codes, and limitations. A static source presence check alone is not enough to claim route-level reachability.
4. **Return evidence:** provide a matrix by programme/module/content kind with expected count, present count, reachable count, missing/gated/partial counts, source paths, API paths, route paths, and test evidence. Include screenshots or route-level output only if safely produced without DB and without leaking internal content.

## Constraints and authority

- Arena 2 owns all development-repository edits and tests. Arena 1 does not edit the platform repository.
- No DB connection, migration, seed, publication, deployment, secret provisioning, or real learner data.
- Do not alter the Vault, manifest dispositions, Founder decisions, historical Phase 1 records, D-52, or D-146.
- Phase 6 remains void under D-52. The Mac DB migration/seed verification step is later and separate; this dispatch does not redefine it.
- Keep approval/manifest disposition and developer-review reachability as separate attributes. A content hold against production seeding/release does not automatically prohibit a Founder-only development review of a learner-safe approved lesson; internal-only source material remains excluded.
- Do not mark a PMO task/phase Verified/Accepted. Return results to Arena 1 for reconciliation.

## Acceptance evidence for this dispatch

A satisfactory Arena 2 report will establish, from the actual current repository tree and no database:

1. Every expected Phase 3 learner-safe lesson body (77/77 unless the authoritative source inventory has changed) resolves by stable ID and can be reached in the repository-backed frontend path for Founder review.
2. Every in-scope activity/practice item is either reachable with its required content/state or explicitly mapped to a documented, non-Phase-3 exclusion; no silent omission.
3. Programme/module overview, scenario, and assessment payload gaps are enumerated and classified by whether Phase 3 screens need them. Missing items are not hidden behind enrolment gates.
4. Internal-only material is not exposed through learner-facing payloads/bundles.
5. Repository-only tests and route/API checks demonstrate the behavior; no database state is assumed.
6. No changes were made to learner enrolment, commercial, publication, or production-release policy.

This is a proposed development dispatch for the already-active Phase 3 repository-backed review objective. It does not authorize database work or override a more specific Founder/PMO gate recorded in the controlling status ledger.
