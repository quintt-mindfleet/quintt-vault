---
title: "Academy Tech PMO — T13b verification and rule correction (v0.1)"
type: vertical-kb
status: decision-recorded
version: v0.1
date: 2026-12-04
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, arena-2, t13b, verification, publish-gate]
---

# T13b verification and rule correction (v0.1)

Arena 2 reported T13b at Platform commit `cb89613` (branch `arena/4250bc0b-quint-academy-platform`). This record gives Arena 1's verification, the decision it leads to, and the corrected rule set for re-run as T13b-r1.

## 1. What Arena 2 reported

- 117 rows processed; 116 CLEAN; 1 residual (`ag-fqp-m04-l02-v0.1.md`, learner-body line 15, pattern `Founder-approved`).
- Rule totals: 24 blockquotes removed; 117 CHANGELOG sections removed; 161 wiki links transformed; 101 approval blocks processed; 8 blank-line runs collapsed.
- The 24 flagged rows are extraction-clean but stay blocked by `review_flags`.
- Migration `0019_learner_extraction.sql` adds the stored body, status and rules. Publish refuses residual or not-run rows in both the CLI and the database. Read service returns `learner_body` only for published rows.
- Verify report: 117 rows, generated from captured Drive observations (`content-seed/drive-observations.tsv`), not a fresh live query.
- Lost policies: the log shows migration `0002` replayed after `0012`, failing on `s.token`. Migration `0002` drops both app policies before recreating them. The invoking command is not identified.
- Root suite 188 passed, 1 failed (`toolchain.test.ts` Node-26 check; sandbox Node v22.22.3). Typecheck passed.

## 2. What Arena 1 verified (vault mirror, read-only)

| Check | Result |
|---|---|
| Vault mirror bytes vs manifest v0.2 MD5, all 117 load rows | 117 of 117 match. No missing files. |
| Residual `ag-fqp-m04-l02-v0.1.md` | Line 4 of the source carries the bold label "**Founder-approved and locked written lesson.**" with learner-facing sentences in the same paragraph ("All scenarios in this lesson are fictional; practice is formative…"). The label is internal and must be removed; the fictional and formative sentences are learner-safe and are kept. |
| Arena 1 independent run of the rules, residual scan on the learner body | Not clean. Hazards below remain after Arena 2's stated rules. |

Learner-body hazards Arena 2's residual pattern does not cover (checked by Arena 1 on the vault mirror after the stated rules):

1. **Links to the private vault repository, learner-visible.** Six `seed` FDE lessons (`fde-m01-u01-l01` to `fde-m01-u02-l03`) carry "Adapted from [...](https://github.com/quintt-mindfleet/quintt-vault/…)" provenance lines. The pattern `github.com` and `quintt-vault` is not in the residual list.
2. **Founder-review wording outside the first five blocks, not caught by "Founder-approved".** Examples: "**Founder-reviewed and approved written lesson.** The Founder approved…" (FDE lessons, 81 files contain a Founder-review or draft reference somewhere in the learner body), "Draft for Founder review" (the 8 FDE FQP files), "Earlier draft references describe the pre-approval stage" (FDE F1 and practice files), and "Status: Founder-approved" inside the AG case-identity line.
3. **Approval label in mixed paragraphs.** The eight AG FQP lessons, three AG case files and nine AG practice files keep "**Founder-approved and locked…**" or "**Founder-approved practice content.**" as a lead-in sentence in a paragraph that also carries learner-facing text. Arena 2's residual check passes these only if the lead-in was removed with the paragraph; Arena 2 must report which.

Arena 1's count is not a reproduction of Arena 2's code. It shows that Arena 2's residual pattern is too narrow and that its "116 CLEAN" overstates the result for the learner body.

## 3. Decision (Arena 1)

- **Rejected for publish readiness:** the "116 CLEAN" result. The T13b extraction is accepted in principle, but the residual pattern and the sentence-level rules must be corrected and re-run.
- **Founder decision (2026-12-04), recorded:** internal notes are stripped from the learner text of all 117 rows. The 24 flagged rows are cleared (`review_flags` set to 0) only after T13b-r1 passes with zero residuals and Arena 1 verifies the re-run. Publishing remains a separate owner decision; no row is published by this work.
- **Still blocked until T13b-r1 verified:** all 24 flagged rows.
- **Not published:** no row is published by this work. Learner release is a separate Founder decision.
- **Migration 0002 replay (defect logged):** the cause is recorded. It is not fixed in this round. Mac consolidation uses the clean reset path only. Migration `0002` must not be replayed on an evolved database, and `migrate.sh` is not run on an evolved database. Defect owner: migration tooling, to be fixed before the Mac merge.
- **Lost policies:** `identity_account_app` and `identity_session_app` were restored in the sandbox. No further reset is authorised without a report first.

## 4. Relayable prompt: T13b-r1 (for Arena 2)

```
ROLE: Arena 2, Platform repository. Implement, test and report. Do not deploy.

BRANCH: arena/4250bc0b-quint-academy-platform, on cb89613. Keep apps/api/src/server.ts out of commits. Keep google_drive/ untracked. Do not touch main, auth, infrastructure, AWS, or migrations 0001–0019 (except the 0019 comment fix below).

GOAL: learner bodies for all 117 rows contain no internal text. Re-run extraction from the committed mirror, not from stored bodies.

A. EXTRACTION RULES (add to the existing rules; keep the rest)
1. Remove any blockquote line that matches the authoring pattern (existing).
2. Remove the CHANGELOG section (existing).
3. Replace wiki links (existing).
4. Remove the bold lead-in sentence of any paragraph whose text matches "Founder-approved", "Founder-reviewed", "Founder reviewed", "approved and locked", "Draft for Founder review" or "Status: Founder-approved". If the paragraph has learner-facing sentences after the lead-in, keep those sentences and remove only the lead-in. Learner steps and instructions are never removed.
5. Remove every sentence in the learner body that contains the word "Founder" (case-insensitive), anywhere in the body. Remove every sentence that contains "Earlier draft references", "pre-approval", "PR #", "github.com", "quintt-vault", or "Draft for Founder review".
6. For markdown links whose URL contains "github.com" or "quintt-vault", keep the link text only if it is learner-facing; otherwise remove the whole line. Report which.
7. Keep "authorise", "internal quality note", "internal" and "approved" wherever they describe the subject matter (for example "an internal quality note" in a lesson about evaluation). Do not remove them unless they match rules 4–6.
8. Collapse blank-line runs (existing).

B. RESIDUAL CHECK (on the learner body after A)
CLEAN only if none of these match, case-insensitive, anywhere in the body: "founder", "github.com", "quintt-vault", "PR #", "delivery note", "[[", "CHANGELOG" (case-sensitive), "Earlier draft", "pre-approval", "approved and locked", "Draft for", "Status: Founder".
Store the result per row, with the matched line for any residual.

C. FIX MIGRATION 0019 COMMENT (no logic change)
Migration 0019's header comment says the residual check passed for the 116 rows. Correct it to describe the rules above and the residual pattern list. No behaviour change.

D. REPORT (required)
1. Commit hash, pushed branch.
2. Rule counts: rules 4, 5, 6 totals; how many learner bodies changed.
3. Residual count after re-run (expected 0). For any residual: row, line, matched pattern.
4. Per-class counts: rows with a github/quintt-vault link removed; rows with a Founder sentence removed; rows with a lead-in removed.
5. The mixed-paragraph list: for each paragraph where sentences were kept after a lead-in, give the file name and the removed lead-in text (first 80 characters). Arena 1 uses this to check learner text.
6. Drive IDs: give the Drive file IDs and checksums from content-seed/drive-index.tsv (IDs and checksums only, no lesson text) so Arena 1 can run a live Drive check. Repo commit of drive-index.tsv is already approved.
7. Tests: add a test for each new rule (github link removal; Founder sentence removal; lead-in with learner sentence kept). Root suite and typecheck. Report the existing toolchain.test.ts failure separately.
8. Deviations, stated plainly.

Do not publish any row. Do not change review_flags. Do not reset or drop any database object.
```

## 5. Change record

| Revision | Change |
|---|---|
| v0.4 (2026-12-04) | Sandbox clearance applied (Arena 2). Loader flag recompute would restore flags: durable fix ordered (flags from learner body). Owner identity for publish flagged as an open decision. |
| v0.3 (2026-12-04) | Closing verification: writable suite accepted; live Drive 117 of 117; 24 flags cleared in the sandbox. Publish not authorised. |
| v0.2 (2026-12-04) | Arena 1 verification of T13b-r1 (`e7a5463`): rule counts reproduced on the mirror; residual 0; flags held until a writable root suite and live Drive check. |
| v0.1 (2026-12-04) | Founder decision recorded: strip for all 117; clear the 24 flags only after T13b-r1 verified. Arena 1 verification of T13b (`cb89613`): mirror checksums verified; "116 CLEAN" rejected; residual pattern widened; T13b-r1 relay issued; migration 0002 defect logged; flag clearance pending Founder decision. |

## 6. T13b-r1 verification (Arena 1, 2026-12-04, after `e7a5463`)

Arena 2 reports: 97 bodies changed; rule 4 lead-ins 106; rule 5 sentences 86 (45 with "Founder"); rule 6 links 7; residuals 0; 117 CLEAN; flags unchanged. Mixed paragraphs listed in `content-seed/extraction-review.json`; IDs and checksums in `content-seed/drive-ids-checksums.tsv`. Read-only root suite: 83 passed, 105 failed, 5 skipped. Extraction 12/12; selection 27/27; typecheck passed.

Arena 1 checks (vault mirror, independent approximation of the same rules):

| Measure | Arena 2 | Arena 1 approximation |
|---|---|---|
| Rule 4 lead-ins | 106 | 100 |
| Rule 5 sentences | 86 | 86 |
| Rule 5 sentences with "Founder" | 45 | 45 |
| Rule 6 links | 7 | 7 |
| Residual rows after rules | 0 | 0 |

Differences in rule 4 are expected from paragraph splitting. Rules 5 and 6 agree exactly.

Sentence review of the 45 "Founder" sentences: all are internal authorship, approval, or governance statements, with two exceptions. (a) `ag-fqp-m04-l02`: "Before a real demonstration, Quintuple must define and approve a narrowly scoped candidate-involvement mechanism…" is a teaching sentence removed because it carries a Founder reference later on. Accepted; the Founder may reinstate it. (b) `fde-fqp-m03-l01`: "The Founder selected a reviewable record…" is removed; the following sentences still teach what a useful record contains. Accepted.

Not yet verified (flags stay blocked until both are done):

1. **Writable root suite.** The read-only run cannot be accepted. Decision: Arena 2 runs the writable suite on `academy_test`, as T04 requires. Because the suite may truncate the seeded rows, Arena 2 then reloads the 117 files unpublished with the loader and reports 117 of 117 verified, both before and after the run. Failures under the read-only run are reported individually, with cause. No database is dropped.
2. **Live Drive check.** Arena 1 checks the 117 IDs and MD5 values against live Drive metadata. The list is in `content-seed/drive-ids-checksums.tsv`, which the Founder relays.

Once both are complete and reported, Arena 1 clears the 24 flags and records the result as a new plan row. Publishing remains a separate owner decision.

Sentence-level note for the Founder: the rule 5 sentence removal is blunt, and it removes some teaching sentences as well as internal references (two cases above). The Founder may reinstate specific sentences, from the list in `extraction-review.json`, if a removed sentence is needed for the lesson.

## 7. Closing verification and flag clearance (Arena 1, 2026-12-04)

Conditions set in section 6 for clearing the 24 flags, and their status:

| Condition | Result |
|---|---|
| Writable root suite on `academy_test` (Arena 2 report, HEAD `e7a5463`) | 192 passed, 1 failed. The one failure is the existing Node-26 check (sandbox Node v22.22.3). Accepted. |
| Seed state before and after the suite | 117 rows before and after; 0 published; 24 flagged; extraction clean 117 of 117; body hashes and flags matched; no reload needed. Accepted. |
| Post-suite verification to mirror | 117 of 117 rows matched to the mirror; flags and extraction matched. Accepted. |
| Live Drive check, 117 files (Arena 1, `search_files` by name, `md5Checksum`) | 117 of 117 found once each; MD5 matches manifest v0.2 for all 117; none missing; none extra. Accepted. |
| Rule counts reproduced on the mirror (Arena 1 approximation) | Rule 5: 86 sentences, 45 with "Founder", 44 rows (match). Rule 6: 7 links (match). Rule 4: 100 vs 106 (paragraph-split tolerance). Residual 0 on the approximation. Accepted. |
| Sentence review of the 45 "Founder" sentences | Internal authorship and governance statements. Two teaching-relevant cases accepted (section 6). Accepted. |

Decision: the 24 flagged rows (AG 16, FDE FQP 8) have `review_flags` cleared to 0 in the local sandbox. Clearance is a data change in the sandbox only; it is recorded here and in plan row 1.58. The manifest v0.2 `review_flags` column still shows the pre-clearance state; this section is the record of clearance. Publishing is not authorised by this decision. Owner publish remains a separate decision, and no row is published by this work.

Residual items (not blocking clearance):

- The sentence-level removal of rule 5 is blunt. The Founder may reinstate specific sentences from the removed-sentence list if a removed sentence is needed for the lesson.
- Verification of the extracted learner text is by count and by reading the removed-sentence list, not by reading each learner body in full. Full learner-text review is part of the owner publish decision.
- The migration `0002` replay defect is logged for Mac consolidation (clean reset path only).

## 8. Sandbox clearance applied; durable fix required (Arena 1, 2026-12-04)

Arena 2 reports the 24-row clearance applied in `academy_test` by one scoped statement (`UPDATE content_lesson_version SET review_flags = 0 WHERE lesson_version_id = ANY(...) AND review_flags > 0 AND published = false`). Before: 117 rows, 0 published, 24 flagged, 117 extraction-clean. After: 117 rows, 0 published, 0 flagged, 117 extraction-clean. All 117 body hashes match the e7a5463-era baseline before and after. Publish was not run. Refusal of residual and not-run fixtures was confirmed, and the fixture transactions were rolled back. HEAD remains `e7a5463`.

Two findings:

1. **The clearance is not durable.** The loader recomputes `review_flags` from the raw mirror. The raw mirror still contains the internal blockquotes, so a reload would restore 24 flags. Some tests also expect 24 flagged rows. Decision: `review_flags` is computed from the extracted learner body, not from the raw mirror. The learner body is what a learner can see, so a flag belongs there. Flags then follow the same residual pattern list as extraction (T13b-r1 section B). The extraction-status gate and the review-flags gate both stay in force.
2. **Owner identity is not authenticated.** `ACADEMY_CONTENT_PUBLISH_OWNER` is an environment value, and the CLI accepts any non-empty string. This is not an identity check. It must be fixed before any publish is authorised. It does not affect this step because nothing is published. Owner identity for publishing needs a separate Founder decision (recorded as an open item).

Also noted: the Platform sandbox database must not be rebuilt by replaying migration `0002` on an evolved database. Clean reset path only, at Mac consolidation.

Open items after this section:

- Durable flag computation in the loader, with tests (relayed to Arena 2).
- Owner identity for publish: Founder decision, before any publish.
- Full learner-text review of the 117 bodies: part of the owner publish decision.
- Publish remains unauthorised.
