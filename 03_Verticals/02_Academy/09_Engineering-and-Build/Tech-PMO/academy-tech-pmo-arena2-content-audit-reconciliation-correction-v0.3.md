---
title: "Academy Tech PMO — Arena 2 content audit reconciliation correction"
type: vertical-kb
status: review
version: v0.3
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-current-content-coverage-audit-request]]"
  - "[[academy-tech-pmo-arena2-content-audit-reconciliation-2026-12-20]]"
  - "[[academy-tech-pmo-arena2-content-audit-follow-up-reconciliation]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, content, audit, reconciliation, correction]
---

# Arena 2 content audit — correction to prior Arena 1 reconciliation

## 1. Why this correction exists

Arena 2's follow-up report rev. 2 cites the mainline Restart Status and Log, including D-23, D-25, D-31 and D-46. Those are controlling ledger records and materially correct several claims in Arena 1's earlier review notes. This note records the correction; it does not replace the mainline status ledger or independently verify Arena 2's repository inspection.

Arena 2 reports its evidence cut-off as 2026-12-26 and its Vault branch as `899b4dd4977fd1caad5800ec8697f7d83fb1efc0`. The controlling session date in this work context is 2026-12-20. Treat the supplied later timestamp/HEAD chronology as unverified until reconciled; do not backdate the report or alter ledger dates. The branch content and report are still useful as user-supplied evidence, but the date conflict limits claims about which snapshot was current.

## 2. Corrections to the prior reconciliations

### 2.1 Historical Phase 1 seed authority and evidence

The earlier Arena 1 follow-up note said the 49 `seed-practice` rows and 12 `seed-scenario` rows lacked approval and required a Founder decision. That statement was incomplete and conflicts with the controlling mainline status ledger:

- **D-23** records Founder acceptance of the 129 rows loaded in `academy_dev`, expressly identifying 117 seed rows plus 12 scenario rows.
- **D-25** records the rebuild with 129 clean rows, residual 0, published 0, and confirms the Phase 1 data acceptance stands on those 129 rows.
- **D-31** records Arena 1 Phase 1 acceptance at `f9abf43`, with 129 rows itemized as 52 `seed`, 16 `seed-fqp-lesson`, 49 `seed-practice`, and 12 `seed-scenario`; it also records 23 migrations, clean 129, residual 0, unpublished 129, and 28/28 tests on the then-approved package toolchain.

Accordingly, the 49 practice rows and 12 scenario rows were **historically accepted within the recorded Phase 1 scope**. They are not an unauthorised addition merely because the earlier v0.2 seed instruction describes a 66-lesson pass or because a later code selection helper retains a 117-row path. The old 66-row instruction and the 117-row helper are historical/process or code-path discrepancies that must be reconciled to the later D-23/D-25/D-31 decisions; they do not erase those recorded decisions.

This corrects the prior review note's conclusion that a new Founder decision is needed to establish whether those historical 49 practice and 12 scenario rows were approved. It remains appropriate to reconcile the instruction, current manifest, loader paths, runbook, and publish helper so they represent the controlling decisions consistently.

### 2.2 Historical database evidence is present; current-tree state is unverified

The prior Arena 1 note described database-loaded state as not established without distinguishing history from current state. Correct statement:

- Historical Phase 1 database evidence and acceptance are recorded at `f9abf43` in D-31 and supporting D-23/D-25 entries.
- That evidence is tied to the historical `academy_dev` database and commits/run records. It does **not** prove that the current Arena 2 tree at the reported `20da8c6` was migrated, seeded, or tested, nor establish current database contents.
- The Arena 2 follow-up performed no DB connection/write and cannot refresh that historical evidence.

Therefore say **historical Phase 1 load/acceptance exists; current-tree/database state is not established by this audit**.

### 2.3 Publication approval versus publication execution

The earlier reconciliation said no publication authorization exists. The mainline ledger records **D-46**, a Founder approval on 2026-12-12 to publish the 129 loaded curriculum rows under D-16, subject to rerunning the learner-text ledger (Gate 1 §10) and the database trigger refusing rows with residuals, absent body, or review flags.

Correct distinction:

- **Approval:** D-46 records scoped publication authorization, conditional on its stated gate.
- **Execution:** D-31 records 0 published content rows; the audit supplies no current evidence that the D-46 learner-text re-run or publication execution occurred.
- Four `lesson_preview` rows from migration 0009 are separately recorded and are not evidence that the 129 curriculum rows were published or released.
- D-08 keeps publication out of Phase 1; D-46 is a separate later scoped approval, not blanket release authority.

Thus “no publication approval exists” is withdrawn. The valid status is “scoped, conditional Founder approval is recorded; gate completion and execution are not established here.” Do not run publication based on this note.

### 2.4 Corrected held-item composition and coverage gaps

Arena 2's revised mapping corrects the earlier composition. It reports 56 preview-linked held sources comprising:

- 9 AG lessons (`hold-lesson-internal-note`);
- 5 FDE project activities (`hold-embedded-internal`);
- 21 FQP practices (`fqp-hold`);
- 8 AG module overviews (`hold-non-lesson-review`);
- 4 AG-FQP module overviews (`fqp-hold`);
- 6 programme-definition sources (`hold-non-lesson-review`);
- 2 FQP programme overviews (`fqp-hold`); and
- 1 FDE-FQP qualification candidate brief (`faculty-internal-hold`).

Three programme-definition sources previously included in the tally are reported as unmapped, not represented in the payload. The report additionally identifies 8 withheld overview rows and one unrepresented FDE M1 overview. Keep distinctions between manifest row, file, action ID, fixture, and rendered surface; the 56 figure is a report-derived source count, not a release or seed count.

The report's broader static result remains provisional: it describes 77 lesson units and 82 practice actions, of which 68 lessons and 56 actions are in the 129 selection, with 12 rendered module overviews, 4 programme payloads, and 7 assessment projections. If confirmed, this shows the preview surface is broader than the DB seed scope. No database/API runtime proof was produced by the read-only audit.

### 2.5 Policy and provenance findings remain unresolved

The correction does not decide:

- the FDE access-policy discrepancy between the current Vault source and reported repository direction;
- AG-FQP eligibility or FDE-FQP selection enforcement;
- the FDE-FQP overview's locked/approval-ready/draft contradiction;
- whether the 56 held sources may remain in development-review preview;
- the reported 26 stale practice paths, 41 stale checksum-report entries, 9 AG lessons lacking a local mirror, assessment projection status metadata, internal fixture text in raw imports, or zero audio assets.

These are evidence/policy/release questions distinct from historical seed approval. A held manifest disposition is not undone by preview or historical database presence; conversely, a source remaining on hold does not retroactively erase the historical D-23/D-31 acceptance of its stated 129-row scope unless a controlling decision says so.

## 3. Reconciliation hierarchy and current conclusions

Apply the PMO control hierarchy:

1. Founder-approved technical decisions and the mainline Restart Status and Log govern accepted historical decisions and status.
2. The Restart Phase Plan governs sequencing; Phase 6 remains void under D-52.
3. The Arena 1 audit request and reconciliation notes on this branch are review records. They cannot override D-23/D-25/D-31/D-46 or silently amend the plan.
4. Arena 2's audit is source-evidence input, not phase acceptance or execution authority.

Correct current conclusions:

- Historical Phase 1 accepted scope: 129 rows, including 49 practice and 12 scenario rows; recorded historical clean, unpublished database state at D-25/D-31.
- Current Arena 2 tree/database state: not established by the read-only audit.
- Scoped publication authorization: D-46 recorded, conditional; gate completion and publication execution not evidenced here.
- Complete current repository/preview content and screen/API coverage: not established; the audit reports substantive gaps/holds and requires source verification.
- Learner release readiness: not established.
- No new seed or publication authorization is conferred by the audit or this correction.

## 4. Required PMO follow-through

1. Treat this note as correction to Arena 1's earlier branch reconciliation conclusions; do not use the earlier “no approval for 49 practices/12 scenarios” or “no publication approval” claims without this correction.
2. Keep the mainline status ledger unchanged unless a new status update is warranted by verified evidence. If updated, preserve D-23/D-25/D-31/D-46 as historical records and add a dated current-tree reconciliation rather than rewriting them.
3. Reconcile seed instruction v0.2, the 117-row selection helper, the 129-row target-seed path, manifest v0.3, the runbook, and publication allowlist against the recorded later decisions. This is a documentation/code-coherence task; it is not authority to run a seed or publish.
4. Resolve the report timestamp/source revision mismatch before recording the claimed `20da8c6` audit as current-date evidence.
5. Keep Phase 6 void under D-52. Treat any local Mac integration/reproducibility gate as a proposal requiring explicit confirmation and plan amendment where required.
6. Do not resume Phase 0 verification or Phase 1 implementation solely on this report. Any resumption remains subject to the controlling phase plan, status-ledger gates, and explicit task/environment authority.

## 5. Non-actions

This correction does not independently inspect the development repository or database; it does not execute tests, builds, migrations, seed, publication, or deployment; it does not change FDE/FQP policy; and it does not mark any current task or phase Verified/Accepted. It does not amend the controlling phase plan or status ledger. It corrects Arena 1's review interpretation using the existing mainline decisions and the Arena 2 follow-up supplied in chat.
