---
title: "Academy Tech PMO — Arena 2 content audit follow-up reconciliation"
type: vertical-kb
status: review
version: v0.2
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-current-content-coverage-audit-request]]"
  - "[[academy-tech-pmo-arena2-content-audit-reconciliation-2026-12-20]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, content, audit, reconciliation]
---

# Arena 2 content audit follow-up — Arena 1 reconciliation

## 1. Evidence status and date caveat

This reconciliation is based on the follow-up report supplied by Arena 2 in chat. Arena 1 has not independently inspected the Academy development checkout, re-run its counts/checksums, or accessed a database. Findings are attributed to the Arena 2 report except where the current Vault checkout itself was inspected.

The report identifies Arena 2 repository HEAD `20da8c68f7dcbf4f23f0355f2822773c712ed55b` with a committer date of 2026-12-26 and audit environment time on 2026-12-26. The controlling session date is 2026-12-20. These dates conflict. Until Arena 2 confirms the source snapshot and date context, treat the stated HEAD and all repository evidence as a report about a claimed snapshot, not a date-verified current baseline. Do not backdate or silently alter the status ledger.

No PMO task or phase is marked Verified or Accepted by this note. No policy, seed, publication, learner-release, or phase decision is made.

## 2. PMO visibility discrepancy

Arena 2 again reports that the three PMO documents are absent from its connected Google Drive view. Arena 1 confirms they exist in the Vault checkout and that the audit request was created there. The Arena 2 result establishes only that those files were not visible through its connected Drive snapshot/queries; it does not establish that the records do not exist in the authoritative Vault.

The prior push of the audit request and the first reconciliation was rejected because the remote Vault branch had advanced and substantial local working-tree changes overlap that remote commit. Therefore, Arena 2's lack of visibility is consistent with an unpublished/local-only Vault change, but the exact reason the pre-existing phase plan/status log were not in its Drive view remains unresolved. Do not recreate or relocate the controls from Arena 2. Restore a common, authoritative source view before the next audit handoff.

## 3. Reconciled static findings (Arena 2 reported)

- Manifest v0.3: 516 rows; reported executable target selection totals 129 = 52 `seed` + 16 `seed-fqp-lesson` + 49 `seed-practice` + 12 `seed-scenario`.
- Earlier 117-row path: 52 + 16 + 49; the report identifies `selection.ts` and associated loader/gate as a 117-row selection path while a separate target-seed/runbook path includes 12 scenarios.
- Reported 129/129 md5 equality among manifest, `drive-index.tsv`, and `content-seed/from-drive/` is a static input-integrity claim, not evidence of database loading.
- Reported content/preview coverage includes held-disposition materials. The original 56-held-source composition is corrected: 9 AG lessons + 5 FDE project activities + 21 FQP practices + 12 AG/AG-FQP module overviews + 9 programme-level sources (six programme definitions and three FQP programme-level sources). Three previously counted programme-definition sources were not represented. One represented source is identified as `faculty-internal-hold`.
- Reported source/provenance exceptions: 26 stale practice paths, 41 stale checksum-report rows, 9 AG lessons without local mirror; assessment projection metadata overstates manifest status for four documents; FDE-FQP overview status/content are contradictory.
- The report identifies raw markdown fixture imports containing internal-exclude markers/internal tutor sections. This is static import-graph evidence only; no build artifact or runtime exposure was inspected.
- Database-loaded state, publication authorisation, and learner-release readiness remain unestablished. No DB or runtime operation was performed in the follow-up.

These findings are planning evidence only until the identified current repo snapshot and source references are independently reviewed.

## 4. Material seed-authority issue

The follow-up reports that the visible `academy-tech-pmo-content-seed-instructions-v0.2.md` authorises a 66-lesson pass (50 `seed` + 16 `seed-fqp-lesson`) and does not define practice or scenario selection. It also reports that:

- 117 rows are included in a separate legacy selection path;
- 129 rows are included in the target-seed path and runbook, adding 12 scenarios;
- the publication allowlist excludes `seed-scenario`;
- v0.3 changes all 12 scenario rows from v0.2 `hold-draft` and changes their md5 values.

If accurate, this is a material control inconsistency. The report does not establish an approval for the 49 practice rows or 12 scenario rows. The prior historical 117-row figure was also not itself a final authoritative approval; it described historical selected rows. Keep all competing sets visible and do not choose one by code precedence. **No seed run, migration, publication, or database work is authorized by these findings.** A Founder/PMO determination is needed on the controlling seed scope and the intended relationship between manifest, instruction, loaders, runbook, and publication allowlist.

## 5. Policy and exposure matters retained open

1. **Held materials in preview:** the corrected 56-source mapping and separate assessment projections warrant content-owner and technical review. Manifest hold status is not reversed by preview presence. No publication or learner-serving permission follows from development-review access.
2. **FDE access:** the report says the Vault source permits a two-lesson written/prepared-audio preview followed by verified AG completion, while a reported repository direction says AG/FDE are open-enrolment. This remains unresolved; exact controlling Founder decision and current source status must be located. Do not implement either policy based only on this report.
3. **FQP:** AG-FQP completion eligibility and FDE-FQP selection by Quintuple remain distinct rules; development fixtures do not prove enforcement. Keep the FDE-FQP locked/approval-ready/draft language conflict explicit.
4. **Internal fixture text:** the reported eager raw imports are not production-release evidence, but their potential inclusion in a client bundle is a release/security issue. No build was performed; require an appropriately authorised static bundle audit before any deployment/release review.
5. **Stale provenance:** confirm whether the 26 path entries and 41 checksums are stale against current Vault sources before correcting or retiring reports. Do not call these content corruption without evidence.

## 6. PMO sequence and next evidence gates

The controlling restart phase plan remains unchanged: Phase 6 is void under D-52; its clean-state reproducibility check remains a Phase 7 entry condition. The Mac database activity remains a proposed local integration/reproducibility gate within the existing phase sequence, not a reinstated phase, pending explicit Founder confirmation and a formal plan amendment if required.

Before Phase 0 verification or Phase 1 migration/seed implementation resumes:

- establish a shared authoritative Vault source for Arena 1 and Arena 2, including the current audit request, phase plan, and status ledger;
- reconcile the 66/117/129 seed-scope conflict and scenario/practice approval with the Founder/PMO;
- verify the follow-up evidence against a date-confirmed development repo snapshot, especially manifest row IDs, held-source mapping, policy references, and static import findings;
- maintain separate status/evidence for repository implementation, local database migration/seed verification, publication, and learner release;
- record the FDE/FQP policy decisions and any publication gates before affected implementation begins.

No further task/phase status edit is made here. Arena 1 should update the sole status ledger only after these prerequisites and evidence are resolved.

## 7. Non-actions

This reconciliation did not inspect or modify the Academy development repository, access a database, run tests/builds, run migrations/seeds, publish content, deploy, or change a phase/task status. It adds no authority to do any of those actions.
