---
title: "Academy Platform Repository Audit — Arena 2"
type: vertical-kb
status: evidence
version: v1.0
date: 2026-12-20
owner: Arena 1 reconciliation
classification: Internal
related:
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
  - "[[academy-tech-pmo-repository-audit-baseline]]"
tags: [academy, tech-pmo, repository-audit, baseline, arena-2]
---

# Academy Platform Repository Audit — Arena 1 reconciliation

## 1. Provenance and limits

This reconciliation is based on the complete read-only Arena 2 audit report pasted by the Founder in chat on 2026-12-20. Arena 2 reported repository `quintt-ai/quint-academy-platform`, branch `arena/2c33b052-quint-academy-platform`, HEAD `b3b22c92402ff71cd2c89a9ee59548db6db74aa7`, clean worktree, remote `origin`, and a fresh rebuild/squashed history. Arena 2 reported no edits and no tests, typecheck, build, migration, seed, restore, or verification run.

Arena 1 has reconciled the report against the controlling Vault Restart Phase Plan and the T01–T60 definitions in the Restart Status and Log. This Vault checkout does not contain or provide access to the separate Quintt-AI platform repository. Therefore, source paths, symbols, counts, and implementation details below are attributed to the Arena 2 report, not independently re-opened in the Vault checkout. No claim is made that the Mac database was available to Arena 2 or restored there.

## 2. Reconciliation rule

The Arena 2 report is a repository inventory, not a task acceptance report. **Implemented — unverified** means relevant implementation evidence is reported in the current tree, while required behavior/acceptance was not independently run or proved. Notes identify partial scope. **Pending** means the report found no implementation evidence for the defined task; it does not prove that no one ever worked on it. **Blocked** is used only where a documented open decision or explicit authority gate prevents progress. No task is marked Verified or Accepted from this source audit.

The prior Phase 1 and Phase 2 acceptance records remain historical records for their named earlier commits/scope. The audited platform tree is reported as a fresh rebuild at `b3b22c9`; the earlier acceptance cannot automatically be carried forward to this tree. Phase acceptance requires the current phase done-when evidence and the existing acceptance authority.

## 3. Task-to-evidence reconciliation

| Task | Baseline status | Arena 2 evidence and remaining acceptance gap |
|---|---|---|
| T01 | Implemented — unverified | `tooling/local/compose.yaml`, `compose.arena-mirror.yaml`, `scripts/arena-mirror.sh`, fixtures and reset tooling reported present. Docker was unavailable in Arena 2; clean install/reset repetition not run. |
| T02 | Implemented — unverified | Arena 2 reports repository identity, branch, HEAD, remote and clean status. Separate permission/authorization scope was not tested. |
| T03 | Implemented — unverified | pnpm workspace, lockfile and toolchain/build configuration reported present. No install, typecheck or build was run in Arena 2. |
| T04 | Implemented — unverified | Synthetic fixtures, simulators, disposable database guards, test entry points and reset scripts reported present. No tests or reset cycle run. |
| T05 | Implemented — unverified | `modules/auth` identity/session/verification/recovery implementation and migrations 0012, 0026, 0027, 0034 reported present. Integration tests listed but not run. |
| T06 | Implemented — unverified | Request context, role setup, RLS policies and SQL enforcement reported in API, migrations and `tooling/local/init/01-roles.sh`. Database behavior and negative tests not run in this environment. |
| T07 | Implemented — unverified | Account, onboarding/profile, privacy notice and optional-memory API/store/SQL paths reported present. Tests not run. |
| T08 | Implemented — unverified | Internal roles, action trace, account status/session revocation and safe-stop implementation reported present. Tests not run. |
| T09 | Implemented — unverified | Frontend prototype and substantial screen/component tree reported present. The specific approved shared-layout/accessibility criteria are not proven by file presence; accessibility and end-to-end checks were not run. |
| T10 | Pending | Audit reports a `quint-mark.glb` asset, but no evidence that the task's source inspection, persona/QUINT brief, rights or performance plan is complete. |
| T11 | Pending | Existing binary assets do not establish task-specific candidate 3D masters, optimized web assets, reusable interfaces or reduced-motion/static fallbacks. No such evidence was identified in the report. |
| T12 | Implemented — unverified | Learner-home and Academy frontend entry points/components reported present. Exact persona-home/Explore/learning-shell acceptance and approved asset integration were not validated; tests not run. |
| T13 | Implemented — unverified | Versioned content schema, manifests, lineage/extraction/publish tooling and protected content mechanisms reported present. Scope is partial against the full task; no current database state or protected file behavior was verified. |
| T14 | Implemented — unverified | Catalogue, preview, entitlement and lesson-read paths reported present. FDE discovery and the full entitlement-dependent journey remain only partially evidenced; tests not run. |
| T15 | Implemented — unverified | Preview lesson/body, progress/recovery and audio allowlist implementation reported present. Audio evidence is limited to 13 segments for AG M1 L1; general prepared-audio coverage and end-to-end acceptance are not proven. |
| T16 | Implemented — unverified | Practice exercise API/store/schema and tests reported present. FDE scenario selection/change/work-handoff behavior is not evidenced; tests not run. |
| T17 | Blocked | No persona implementation evidence reported; Founder decision O5 (persona audience/charter) remains open in the controlling status log. |
| T18 | Implemented — unverified | Optional-memory controls are reported in API/SQL. Authorized Lumi interaction/provider integration is not evidenced; relevant tests not run. |
| T19 | Implemented — unverified | Support request intake/store/API reported present. Human routing, truthful lifecycle states and all consent/sensitive-access boundaries are not demonstrated; tests not run. |
| T20 | Implemented — unverified | Safe-stop and internal denial/control mechanisms reported present. Persona denial-to-Nex/Masterpod and Founder-review flow is not evidenced; tests not run. |
| T21 | Blocked | No payment/offer implementation reported; Founder decision O6 (offer, terms, sandbox provider) remains open in the controlling status log. |
| T22 | Pending | No orders, payment evidence, idempotency or reconciliation implementation evidence reported. |
| T23 | Implemented — unverified | Preview entitlement/catalogue paths reported present. Purchase, validity/expiry and full access-status lifecycle are not evidenced; tests not run. |
| T24 | Pending | No plans, checkout, purchase/renewal or communications-intent implementation evidence reported. |
| T25 | Pending | No protected assessment/evidence-submission implementation evidence reported. |
| T26 | Pending | No recorded AI-conducted Professional Review implementation evidence reported. |
| T27 | Pending | No assigned human-assessment/outcome/feedback/completion/certificate-separation implementation evidence reported. |
| T28 | Blocked | No FQP placement implementation evidence reported; Founder decision O7 remains open in the controlling status log. |
| T29 | Pending | No AWS cost/environment comparison or selected validation design evidence reported. Do not infer an AWS decision. |
| T30 | Blocked | No AWS validation environment/deployment evidence reported. The controlling plan requires separate explicit Founder authority before AWS/deployment action. |
| T31 | Implemented — unverified | Many integration/security/privacy-related test files and frontend e2e specs reported present. No tests were run; complete integrated B2C, accessibility, direct DB/file and recovery acceptance is not established. |
| T32 | Blocked | No deployed working E1 candidate or Founder review evidence reported; depends on authorized Phase 7 validation. |
| T33 | Implemented — unverified | Organisation-intent/read/refusal paths and internal role primitives reported. Authorised representative context and independent organisation role assignment are not evidenced. |
| T34 | Pending | No organisation registration/reviewer verification workflow evidence reported. |
| T35 | Implemented — unverified | An organisation API route and support primitives are reported, but organisation onboarding/home/support lifecycle is not established. |
| T36 | Pending | No organisation programme/seat request, quote or payment-evidence flow reported. |
| T37 | Implemented — unverified | Invitation endpoint/refusal path is reported. The audit explicitly says acceptance/join flow and verified-organisation state machine are absent; expiry, cancellation and dispatch are not evidenced. |
| T38 | Pending | No distinct sponsored-learner access/onboarding/content journey evidence reported. |
| T39 | Pending | No sponsored assessment/review/results handoff evidence reported. |
| T40 | Pending | No scoped sponsor reporting or learner-change workflow evidence reported. |
| T41 | Pending | No programme credit accounting or held redemption implementation evidence reported. |
| T42 | Pending | No organisation faculty nomination/pathway implementation evidence reported. |
| T43 | Blocked | No restricted E2 deployment or Founder review evidence reported; requires applicable AWS/deployment authority and Phase 8 completion. |
| T44 | Implemented — unverified | Internal account/trace API operations are reported, but a role-scoped platform home and complete organisation operations workspace are not evidenced. |
| T45 | Implemented — unverified | Internal role assignment/account-status primitives are reported. Organisation review, delegation, exception and access workflows are not demonstrated. |
| T46 | Implemented — unverified | Support and sensitive internal operations primitives are reported. Commercial/payment/credit operations are not evidenced. |
| T47 | Implemented — unverified | Versioned content and simulated publish pipeline are reported. Authorized content-operations workspace, operational communications and reporting are not evidenced. |
| T48 | Pending | No faculty/assessor workspace, qualification or assignment administration evidence reported. |
| T49 | Pending | No purpose-limited auditor workspace/privacy-operations evidence reported. |
| T50 | Implemented — unverified | Safe-stop and trace primitives are reported. Oversight workspace, denied-request review and continuity workspace are not evidenced. |
| T51 | Pending | Audit identifies no complete B2C/B2B/P01–P13 journey integration; workers and most domain modules are placeholders. No integrated acceptance evidence. |
| T52 | Implemented — unverified | Test suites exist for several security/privacy/accessibility/recovery concerns, but no test was executed and full required coverage (including performance/concurrency/restore) is not established. |
| T53 | Pending | No legacy-copy assessment or separately authorized continuity/cutover/rollback plan evidence reported. |
| T54 | Pending | No approved production domain/route/callback/certificate/redirect cutover evidence reported. |
| T55 | Pending | No current release decision packet evidence reported. |
| T56 | Blocked | No production cutover evidence reported. Requires separate explicit production/data/DNS authority under the controlling plan. |
| T57 | Pending | No operational monitoring/support implementation or operating evidence reported. |
| T58 | Implemented — unverified | Mirror snapshot/restore/verify scripts, encryption/checksum handling and dedicated Compose service are reported. Arena 2 had no Docker or snapshot; the current Mac database was not restored there. Recovery/restore acceptance for the current database remains unverified. |
| T59 | Pending | No AWS spend/credit/capacity review based on actual usage reported. |
| T60 | Pending | No subsequent-release product/3D/experience improvement backlog evidence mapped to this task reported. |

## 4. Phase-level reconciliation (current tree, not acceptance)

| Phase | Current repository evidence from the audit | Current acceptance conclusion |
|---|---|---|
| B0 | Complete read-only source inventory supplied by Arena 2 at `b3b22c9`; task mapping reconciled here against the controlling plan. | Arena 1 baseline reconciliation recorded. Runtime and database verification remain separate blockers. |
| 0 | Local tooling, toolchain, fixtures and reset guards are present. | Not accepted: clean install, tests and repeatable reset were not run. |
| 1 | Content schema, migration/manifest/loader/publish code is present; report identifies a 117-row seed selection. | Current DB counts/migration state are unknown in Arena 2. Earlier Phase 1 records remain historical and are not automatically accepted for fresh rebuild `b3b22c9`. |
| 2 | Identity, session, role and RLS implementation is present in source and migrations. | Not re-verified on the audited tree: database-backed suites were not run. Earlier Phase 2 acceptance remains historical for its recorded commit/scope. |
| 3 | Frontend prototype and preview/progress/practice code exist; learning-path hierarchy is partial. | Not accepted on current tree: no tests, accessibility run or end-to-end journey evidence. |
| 4 | Preview entitlement exists; payment and assessment capabilities have no implementation evidence. | Not accepted; O6/O7 decisions remain open. |
| 5 | Support and safe-stop controls exist; persona provider/interaction implementation is not evidenced. | Not accepted; O5 remains open. |
| 6 | Void under D-52; reproducibility check remains a Phase 7 entry condition. | No change. |
| 7 | No AWS environment or deployment evidence. | Not started/accepted; explicit authority and prerequisite evidence required. |
| 8 | Organisation/invitation refusal scaffolds only; substantive B2B workflows not evidenced. | Not accepted. |
| 9 | Internal operations primitives exist; complete workspaces and integrated journeys are not evidenced. | Not accepted. |
| 10 | No release, production cutover, monitoring or full operational acceptance evidence; mirror tooling is only a partial T58 input. | Not accepted; applicable Founder gates remain. |

## 5. Cross-cutting findings and blockers

- Arena 2 reports the repo tree clean at `b3b22c9`, but this is a fresh rebuild with a squashed history. Prior commit-level acceptances are preserved as historical evidence; re-establish current-tree acceptance against current code and checks.
- The repository contains substantive code, schema and test suites; it is not accurate to mark all tasks absent or “not started.” It is equally inaccurate to mark tasks/phases complete: the audit ran no tests/build/typecheck/database checks.
- Reported source footprint: API (27 routes plus health), only `modules/auth` implemented among domain modules, 33 migrations (0001–0034 with 0023 absent), 22 tables, 2 views, 117-row content selection, frontend prototype with 19 unit tests and 7 Playwright specs, 53 integration tests. These counts are Arena 2 report claims and remain unexecuted/unverified here.
- Docker is not installed/available in the Arena 2 environment; the current Mac database snapshot, counts/checksum artifacts, passphrase and mirror `.env` values were not transferred. Therefore current database contents, migration markers, RLS behavior and table counts are not established by this audit.
- The report says there is no authoritative T01–T60 crosswalk in the platform repository. The task mapping in §3 uses the Vault Restart Phase Plan and Status and Log definitions; it does not infer task IDs from similarly named test labels.
- No repository files or database state were changed by Arena 2. This reconciliation changes only the Vault PMO status/evidence documents.

## 6. Reconciliation outcome

Gate B0 is reconciled for **repository implementation inventory** at commit `b3b22c9`. The task ledger now records `Implemented — unverified`, `Pending`, or `Blocked` with evidence limitations, instead of treating all T01–T60 as unknown. No task is marked `Verified` or `Accepted`; no phase is promoted to accepted based solely on code presence. The next separate unblock is to make the current Mac database snapshot and secure inputs available to an Arena environment with Docker, then perform the documented restore/verify workflow. Runtime checks should be performed only under the applicable task/phase permissions.
