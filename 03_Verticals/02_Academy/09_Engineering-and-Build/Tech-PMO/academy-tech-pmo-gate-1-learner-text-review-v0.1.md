---
title: "Academy Gate 1 — Learner-Text Review of the 117 Seed Rows (source level)"
type: tech-pmo-review
status: draft
version: v0.1
last_updated: 2026-12-05
owner: Arena 1 (CTO)
classification: Internal — Tech PMO
agent_scope: internal-exclude
---

# Gate 1 — Learner-Text Review (source level), v0.1

## 1. Purpose and scope

Full review of the 117 learner rows loaded and published in the Gate 1 seed (manifest v0.2: `seed` 52, `seed-fqp-lesson` 16, `seed-practice` 49). The published learner text is produced by the Platform extraction from these source files. This review checks the source files for material that must not reach learners.

Status: **source-level review complete; publication-level verification pending** (Arena 2 read-only check on the published bodies, §5).

## 2. Method

1. Confirmed that all 117 source files match their manifest MD5 (117/117; source path `03_Verticals/02_Academy/12_Programmes/...`).
2. Read each file's learner body: front matter removed; blockquotes removed (internal review and delivery notes, which the extraction already removes under the `blockquote-internal-note` flag).
3. Counted high-precision markers in the remaining body lines and read samples of each.

Limit: this is a text-pattern review of source files. It does not prove what the extraction outputs. The published text is checked in §5.

## 3. Findings (non-blockquote body lines)

| # | Pattern in source | Count | Risk to learners | Decision |
|---|---|---|---|---|
| F1 | `## CHANGELOG` section, last section of the file | 117 files (117/117) | Internal version history with lines such as "Founder approved the written lesson; locked content pending separate delivery". Must not appear. | **Must be absent from learner text.** Verify (§5). |
| F2 | `## Source and release notes` section | 36 files | Contains a GitHub link to a private vault commit path. Must not appear. | **Must be absent.** Verify (§5). |
| F3 | Founder and status lines in body (outside CHANGELOG): "Founder-approved and locked document", "Status: Founder-approved", "Founder approved" | 116 lines in 102 files | Internal approval status; says the content does not authorise learner release. Must not appear. | **Must be absent.** Verify (§5). |
| F4 | Raw wiki-links `[[slug]]`, e.g. "Connect to: [[ag-m01-l01-beyond-the-model-v1.0]]" | 74 lines in 53 files | If present, learners see brackets and file slugs. | **Must be rendered as the target lesson title or removed.** Verify how the extraction treats them (§5). If raw, a content fix is needed (§6). |
| F5 | Repository path references (`quintt-mindfleet`) in body | 10 files | Internal repository path. | **Must be absent**, together with F2. Verify (§5). |
| F6 | External public links (government and standards sources), 12 lines in 8 files | 12 | Public sources, appropriate in a learner lesson. | **Accept**; links not yet checked for availability. |
| F7 | "Quintuple" in fictional-case disclaimers ("not a description of Quintuple's operations") | 46 lines | Company name in a disclaimer. Appropriate. | **Accept.** |
| F8 | Text-tutor wording: "if text-tutor support is available" | about 221 lines | Honest conditional. Tutor support is not yet live in the product. | **Accept** as conditional wording. Re-check when the tutor ships. |
| F9 | Fictional case names (for example Harbour Dairy), labelled fictional | many | Appropriate. | **Accept.** |

Notes on FQP lessons (16 `seed-fqp-lesson` rows): their headers carry "Founder-approved and locked written lesson" (F3). The lessons themselves are learner-facing by scope; only the status line is internal.

## 4. Summary

- The source files contain internal material in F1–F5 (most in every file). It is harmless only if the extraction removes it. The Platform extraction reports 0 residual flags and 117 clean rows, but that check is about flagged blockquotes and the T13b residual rule, not about the CHANGELOG, status lines, or wiki-links. **So the published text is not yet proven clean for F1–F5.**
- F4 is the most serious possibility: raw wiki-links would be visible to learners as brackets and file names.
- Content cleanliness items F6–F9 are accepted.

## 5. Verification required before this review can close (Arena 2, read-only)

Run on the sandbox database holding the same extraction (the sandbox has the same 117 bodies). Do not change any data or commit anything. Report **counts only**, plus at most two samples per pattern, each cut to 120 characters.

Patterns, matched against the learner-read body of each of the 117 published rows:
`^## CHANGELOG`, `^## Source and`, `Founder`, `locked`, `Status:`, `\[\[`, `quintt-mindfleet`, `github\.com/quintt`, `^\| v[0-9]`.

Also report: how the extraction handles `[[slug]]` (removed, rendered as title, or kept raw), with the rule and the count of affected rows.

## 6. Decisions and actions

- **D-1 (CTO):** the review is closed only when §5 confirms F1–F5 are absent from learner text. Until then, learner text is not accepted as clean for release.
- **D-2 (CTO):** if F4 is raw in published text, the fix is a deterministic rewrite: each `[[slug]]` becomes the target lesson's title from its front matter, or the sentence is removed where a title is not available. This needs a new extraction version, a re-seed of the affected rows, and a **new Founder publish approval** for those rows (publish is a Founder gate). Arena 2 implements; Arena 1 verifies.
- **D-3 (CTO):** if F1–F3 or F5 appear in learner text, the extraction must strip them under a test, then the affected rows are re-extracted and re-published under the same approval rule.
- **D-4 (CTO):** F6 link availability is checked by Arena 1 with the fetch tool, one spot check per source, before release.

Founder content decision: none required for this review. If a teaching sentence has to change to remove an internal reference (as in the earlier `ag-fqp-m04-l02` case), Arena 1 will bring it to the Founder as a content question with options.

## 7. Status

Source-level review: complete for all 117 rows. Publication-level verification (§5): **requested, not yet reported**. Gate 1 remains open.
