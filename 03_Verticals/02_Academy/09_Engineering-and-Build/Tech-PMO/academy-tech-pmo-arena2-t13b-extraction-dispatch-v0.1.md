---
title: "Academy Tech PMO — Arena 2 dispatch: T13b learner-text extraction and residual check (v0.1)"
type: vertical-kb
status: dispatched
version: v0.1
date: 2026-12-04
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, arena-2, t13b, extraction, publish-gate]
---

# Arena 2 dispatch: T13b learner-text extraction and residual check (v0.1)

Follows the phase 2 extension reported at `39f9bb7` (117 files loaded, unpublished). Rules come from `academy-tech-pmo-content-seed-review-v0.2.md`, section 5 (v0.3).

## 1. Why this task

The phase 2 gate checks blockquote notes only. Arena 1's check found three more internal layers in the loaded files: a CHANGELOG section with approval history (in every file), vault wiki links in learner bodies, and approval paragraphs outside blockquotes. No file can be published until the learner body is extracted and checked. Loading stays unpublished.

## 2. Relayable prompt (for Arena 2)

```
ROLE: Arena 2, Platform repository (quint-academy-platform). Implement, test and report. Do not deploy.

REPO AND BRANCH
- Work only on branch arena/4250bc0b-quint-academy-platform. Base on HEAD (expected 39f9bb7). Do not touch main.
- Keep apps/api/src/server.ts out of every commit. Keep google_drive/ staging untracked.
- No learner route, no publish of any row, no frontend, auth, infrastructure, AWS or deployment changes.

GOAL
For each of the 117 loaded rows, produce a learner body with internal text removed, and a residual check that says whether the result is clean. Publish stays refused for any row whose residual check is not clean.

PART A — EXTRACTION (apply to each of the 117 mirror files; the committed mirror stays unchanged)
Apply these rules in order to the file body, with frontmatter already removed:
1. Remove blockquote lines (starting with ">") that match this case-insensitive pattern: internal|authoring|not learner|founder-approved|PR #|delivery note|approval does not authorise.
2. Remove the section beginning with "## CHANGELOG" through the end of the file.
3. Replace wiki links: "[[target|label]]" becomes "label"; "[[target]]" becomes an empty string. Do not leave any "[[" or "]]".
4. Within the first five blocks (paragraphs, headings, lists), remove any block that matches the pattern in rule 1 and is an approval or release paragraph. Examples in the files: "**Founder-approved practice content.** Approval does not authorise learner release …" and "**Founder-approved and locked document.** …". Do not remove learner steps or instructions.
5. Collapse runs of three or more blank lines to two.

PART B — RESIDUAL CHECK (on the learner body from Part A)
A row is CLEAN only if none of these matches: "[[", "CHANGELOG" (case-sensitive), "PR #", "Founder-approved", "Founder has approved", "approval does not authorise", "not learner-facing", "internal authoring", "delivery note".
- Store the learner body, the list of rules applied with counts, and the residual status (CLEAN or the matching line numbers) per row.
- Do not hand-edit any file. Extraction is code only, so it is repeatable from the committed mirror.

PART C — STORAGE AND PUBLISH GATE
- Migration 0019, numbered after 0018. Adds learner_body (text, nullable), extraction_status (text: clean | residual | not-run), and extraction_rules (text). Additive and idempotent. Do not change migrations 0001–0018.
- Fill learner_body and extraction_status for all 117 rows.
- Publish command: refuse any version whose extraction_status is not clean (code and database). Keep the existing review_flags gate. Both must pass for a row to publish.
- Read service: returns learner_body (not the raw mirror file) for published rows only. Confirm that the raw file content is never returned.

PART D — ROOT CAUSE FOR LOST POLICIES (report, do not repeat the change)
In the phase 2 report, the sandbox database had lost two RLS policies from migration 0012 (identity_account_app and identity_session_app). Report:
- Which command, test, script or manual step removed them.
- Whether any test or script drops policies, and if so, make it restore them in a finally block, or report it if the fix is out of scope.
- Whether the same loss could happen on the Mac database during consolidation.
Do not restore or reset anything further without reporting the state first.

PART E — MACHINE VERIFY REPORT
- Generate content-seed/verify-report.tsv from the verification run itself: drive_file_id, basename, manifest_md5, drive_md5, result. No lesson text. Commit it. Arena 1 reads the machine output, not notes.

TESTS (Vitest)
- Extraction removes CHANGELOG, blockquote authoring lines, wiki links and approval blocks, and leaves learner steps intact (test on one AG file, one FDE file and one practice file, with expected snippets kept and removed).
- Residual check: CLEAN for a file with no internal text; residual for a file with a forced internal line.
- Publish gate: refuses a row with extraction_status = residual or review_flags > 0; accepts a clean, unflagged row in a rolled-back transaction.
- Read service returns learner_body for published rows only.
- Run the root suite and typecheck. Report the existing toolchain.test.ts Node-version failure separately; do not change it.

DATABASE
- Local sandbox only. No destructive reset. Never run docker compose down -v.

REPORT (required format)
1. Commit hash(es) and pushed branch.
2. Files changed (count and list).
3. Extraction counts: rows processed (expected 117); rows CLEAN; rows residual; rules-applied totals.
4. Residual list: row, line, matched pattern (for every residual row).
5. Migration number; publish gate test results.
6. Part D root-cause answer (what removed the policies; whether any test drops them; Mac risk).
7. Verify report: path and row count; results per decision.
8. Test counts per suite; typecheck; Node version.
9. Any deviation, stated plainly.
```

## 3. What Arena 1 checks on return

- Every residual is listed with its line, and Arena 1 decides each one.
- Spot-check: 10 extracted files read in full against the source to confirm no learner step was removed.
- Part D root cause is stated; no unexplained policy loss remains.
- Migration 0019 follows 0018 and is additive.
- Publish is refused until both gates pass.

## 4. Change record

| Revision | Change |
|---|---|
| v0.1 (2026-12-04) | T13b dispatch: extraction, residual check, gate, policy-loss root cause, machine verify report. |
