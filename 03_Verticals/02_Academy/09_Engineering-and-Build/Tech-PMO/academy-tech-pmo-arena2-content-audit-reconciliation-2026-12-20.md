---
title: "Academy Tech PMO — Arena 2 content coverage audit reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-current-content-coverage-audit-request]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, content, audit, reconciliation]
---

# Arena 2 content coverage audit — Arena 1 reconciliation

## 1. Purpose and evidence status

This note reconciles the Arena 2 report titled **“Academy current-content and screen/API coverage audit”**, supplied in chat. Arena 1 has not independently inspected the Academy development repository, connected to a database, or rerun any source/hash/runtime check. Findings below are therefore attributed to the report unless independently verified against Vault files available in this checkout.

This is a reconciliation note, not a verification or acceptance record. It does not amend the controlling phase plan, authorize development, database access, migrations, seed, publication, learner release, or deployment. No task or phase is promoted to Verified/Accepted.

## 2. Controlling PMO source-location discrepancy

Arena 2 reports that the three PMO documents named in its connected Google Drive were absent. They are present in the current Vault checkout at:

- `03_Verticals/02_Academy/09_Engineering-and-Build/Tech-PMO/academy-tech-pmo-current-content-coverage-audit-request.md`
- `03_Verticals/02_Academy/09_Engineering-and-Build/Tech-PMO/academy-tech-pmo-restart-phase-plan.md`
- `03_Verticals/02_Academy/09_Engineering-and-Build/Tech-PMO/academy-tech-pmo-restart-status-and-log.md`

The audit request was created in this Vault checkout and supplied as Arena 2's specification. Its statement that it could not find these records in its Drive does not establish that they are absent from the authoritative Vault; it establishes a source/mount/synchronization discrepancy between the Arena 2 Drive view and this Vault repository. Do not recreate, relocate, or replace controlling documents on the basis of that result. Before the next audit, Arena 2 should identify which exact Vault snapshot/source it accessed and verify the records there, or report the access limitation explicitly.

The Arena 2 report also records an audit timestamp of 2026-12-26 and a session header of 2026-12-22. These are later than the controlling session date of 2026-12-20. Treat the audit date and HEAD recency as unverified metadata pending confirmation from the source environment; do not silently backdate or use it to revise the ledger chronology.

## 3. Findings provisionally usable for planning

Subject to review of the cited source files and exact commit, Arena 2 reports:

- Manifest v0.3 has 516 rows; its selected seed set is 129 rows (52 `seed`, 16 `seed-fqp-lesson`, 49 `seed-practice`, 12 `seed-scenario`).
- Selected 129 seed inputs reportedly match across manifest, `drive-index.tsv`, and the local mirror; this is a source-integrity result only, not a database-load result.
- Repository programme trees reportedly contain 4 programmes, 21 modules, 77 lesson units, and 82 practice actions; source/fixture resolution is broader than the seed selection.
- The report identifies 56 held-disposition documents represented in preview surfaces, and reports 26 held practice files, 8 authored but withheld module overviews, assessment projections without DB/API persistence, and no audio assets.
- Static content API routes are reported as read-only development surfaces. No current runtime or database state was tested.
- The report explicitly states no test/build, DB connection, migration, seed, publication, or deployment was performed.

These are Arena 2's reported static findings. They do not establish current runtime behavior, database contents, full source approval, publication authority, or learner-release readiness. The 129/129 correlation and other counts require targeted reproduction from the identified `20da8c6` tree before being treated as verified evidence.

## 4. Material issues requiring source-level clarification

1. **Manifest dispositions versus preview visibility.** The report says held content appears in development preview. This warrants a non-mutating path-by-path review against the approved development-review access boundary and any internal-exclude markings. Do not infer that preview visibility authorizes seeding or publication. If internal-only text is included in a browser bundle, assess exposure risk from source/bundle evidence before any deployment; no immediate code change is authorized by this note.
2. **FDE access-policy discrepancy.** The report identifies a conflict between a reported repository direction for open enrolment and Vault FDE source language requiring a two-lesson preview followed by verified AG completion. Keep both claims visible with exact source/decision references. The report does not resolve the discrepancy; Founder decision is required if Vault sources do not establish a controlling decision.
3. **FQP access and FDE-FQP status.** Reported eligibility/selection differences, held practice dispositions, and the locked-but-qualified FDE-FQP overview must be reconciled against authoritative Vault decisions and content-owner status. Do not normalize these into a single publish/access state.
4. **Assessment projection metadata.** Reported `locked` labels in code versus manifest `review-needed`/`hold-non-lesson-review` require exact path/row verification. Preserve manifest hold state; a code projection must not elevate approval.
5. **Stale source maps and verification output.** The reported 26 stale practice paths and 41 old checksum rows should be verified against manifest v0.3 and actual source mappings. If confirmed, record them as provenance/report currency defects, not content corruption absent evidence.
6. **Other report counts and completeness claims.** Verify counts, scope, and referenced paths before turning them into ledger evidence. In particular distinguish 82 practice action identifiers from 75 distinct content files, 20 authored module overviews from 12 rendered, and the report's 56 held-preview documents from the broader 516-row manifest.

## 5. PMO interpretation and gates

The report supports the conclusion that full programme coverage and release readiness are **not established**. It does not prove all repository-side content representation is complete, and it provides no DB-loaded evidence. The 117 historical selected rows and the later 129-row report must not be treated as equivalent scope: the report attributes 12 scenario rows as an additional selection, which requires confirmation against the current manifest and controlling seed instructions.

Keep the current phase plan in force. Phase 6 remains void under D-52. The proposed Mac database step should remain a proposed named local integration/reproducibility gate within the existing sequence unless the Founder explicitly amends the plan. Arena 2 code/test evidence, local Mac migration/seed verification, publication, and learner release must remain distinct statuses.

No Phase 0 verification or Phase 1 migration/seed implementation should resume until:

- Arena 2 confirms the exact current repo commit and source snapshot used and supplies the detailed evidence paths/lines for material findings;
- the PMO source discrepancy is resolved sufficiently for both arenas to use the same controlling spec and Vault snapshot;
- Arena 1 reconciles the content manifest and screen/API matrix into the status ledger; and
- unresolved Founder decisions and holds remain explicit rather than being treated as implementation approval.

## 6. Next read-only reconciliation requested from Arena 2

Before any implementation work, request a narrow follow-up report (no code changes) that:

- confirms whether the three PMO documents are now visible from the same Vault snapshot supplied by Arena 1, and identifies the exact path/source revision;
- confirms audit HEAD `20da8c6`, branch, tree state, and timestamp from the repository itself;
- provides row-level manifest ID/disposition ↔ fixture/seed/API/UI mapping for the 56 reported held-preview items and the 129 seed items, with exact paths/line ranges;
- substantiates the FDE and FQP policy conflict with source/decision identifiers, without deciding it;
- confirms the 12 scenario selections versus manifest v0.3 and the historical 117-row selection; and
- provides any source-level evidence needed to reproduce counts and checksum claims, while remaining read-only.

## 7. Non-actions and disposition

Arena 1 did not independently connect to or inspect the development database, run tests/builds, run migrations/seeds, publish content, or alter the development repository. This reconciliation added no acceptance status and makes no content-policy decision. Use it as a provisional PMO review record; update the sole status ledger only after source verification and explicit decision handling.
