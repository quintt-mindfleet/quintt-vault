---
title: "Academy Tech PMO — Content seed review record (v0.2, Arena 1)"
type: vertical-kb
status: decided-by-arena-1
version: v0.2
date: 2026-12-04
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, content, seed, review, publish-gate]
---

# Content seed review record (v0.2)

Arena 1 reviewed the held files in the seed manifest. This record supersedes the decisions in `academy-content-seed-manifest-v0.1.tsv` where they differ. The v0.2 manifest is uploaded to the Drive content root as `academy-content-seed-manifest-v0.2.tsv`.

Founder direction (2026-12-04): all AG, FDE and FQP lessons and activities are seeded from Drive. Assessment content stays with the Founder decision under T27. Arena 1 took the review decisions below. Each is reversible by a manifest edit.

## 1. Review outcomes

| Group | Files | Decision | Reason |
|---|---|---|---|
| Learner practice activities (AG lesson-practice, module applications, integrated activity; FDE F1–F5 lesson practice) | 49 | `seed-practice` (load) | Written for learners. Marked Founder-approved and formative. No internal notes. No tutor sections. |
| Teaching cases (AG cases 01–03, learner texts) | included in the 49 above | `seed-practice` (load) | Learner case texts. The internal tutor guidance files stay held. |
| FDE M1 U2 L3 and FDE M2 U3 L1 lessons | 2 | `seed` (load) | Held only because the file names contain "internals" and "quality". Learner lessons with no internal notes. |
| FDE F1–F5 project activities (pilot, F2, F3, F4, F5) | 5 | `hold-embedded-internal` | Learner text plus an "Internal tutor response patterns" section inside the same file. Needs separating before publish. |
| AG lessons with internal delivery notes | 9 | `hold-lesson-internal-note` | Learner lessons, but each opens with an internal authoring note. Needs separating before publish. |
| Tutor and internal guidance (AG and FDE) | 43 (faculty-internal) | unchanged, held | Marked "not learner-facing". |
| Module overviews, programme definitions, capability maps, indexes, registers, blueprints, quality checks, proposals | 57 | unchanged, held | Internal authoring and governance documents. Founder decision at programme-home design. |
| Assessment and professional review (AG applied project, AG professional review, FDE applied project submission, FDE professional review briefs, FDE certificate proposal) | 13 | unchanged, held | T27 Founder decision. Not part of this seed. |

## 2. Publish gate (new rule, Arena 1 decision)

24 of the 66 lessons already loaded contain an internal authoring note (for example "Review and delivery note … not learner-facing content", or "Founder-approved FDE FQP authoring content (PR #412)"). These are unpublished, so no learner sees them. Before any lesson is published:

1. The loader records each flagged blockquote line in a review flag (`review_flags`).
2. Publish refuses any row with an open review flag.
3. Clearing a flag requires a recorded Arena 1 decision and a learner-text extraction (T13b). This is not built yet.

Practice files carry no internal notes, so they are not gated by this rule, but they inherit the rule above if flagged later.

## 3. Load set after this review

| Decision | Count |
|---|---|
| `seed` (AG 16 + FDE 36) | 52 |
| `seed-fqp-lesson` | 16 |
| `seed-practice` | 49 |
| **Total to load** | **117** |

Held after this review: `hold-lesson-internal-note` 9; `hold-embedded-internal` 5; `faculty-internal-hold` 43; `fqp-hold` 33; `hold-non-lesson-review` 57; `review-needed` 13; `hold-draft` 19; `seed-metadata-review` 77 (metadata only); `excluded-protected` 5; `excluded-archive` 2; `reference-only` 31; `design-reference` 105.

## 4. Risks and notes

- The 49 practice files are the largest addition. T16 depends on them. Their content is marked formative and is not a formal assessment.
- Several practice files use the phrase "approved" in their own text. That is the authoring approval, not learner release. Learner release is a separate decision.
- The FDE FQP lesson notes cite PR #412. That is internal and must not reach a learner.
- The AG FQP lessons carry no internal note in the file. Arena 1 scanned all of them; none is flagged.

## 5. Correction (v0.3, 2026-12-04): the gate covers all 117 files

The review flag in section 2 counted only blockquote notes. Arena 1's check of the loaded files found three more learner-visible hazards that the flag does not see:

- A `## CHANGELOG` section (internal version history, including approval rows) in 117 of 117 files.
- Vault wiki links (`[[…]]`) in the learner body of 105 files (52 seed, 8 FQP, 45 practice).
- Approval paragraphs outside blockquotes, for example "**Founder-approved practice content.**" in practice files.

Consequence: no file is publishable yet, not only the 24 flagged. Publish stays refused until T13b produces a learner body for each row and a residual check passes. The seed load itself is unaffected, because loading is unpublished.

T13b extraction rules (Arena 2 implements; Arena 1 checks residuals and spot-checks):

1. Remove frontmatter (already done).
2. Remove blockquote lines matching the authoring pattern.
3. Remove the `## CHANGELOG` section and everything after it.
4. Replace wiki links `[[target|label]]` with the label; replace `[[target]]` with nothing.
5. Remove leading paragraphs that match the authoring pattern (approval and release wording), within the first five blocks only.
6. Residual check on the result: no `[[`, no `CHANGELOG`, and no authoring pattern. A file with a residual is not publishable; it is reported with the matching line.

Rules 2–5 remove only authoring and internal text. Arena 1 reviews every residual and any learner text removed beyond the authoring lines.

## 6. Change record

| Revision | Change |
|---|---|
| v0.3 (2026-12-04) | Correction: publish gate covers all 117 files. CHANGELOG, wiki links and approval paragraphs found. T13b extraction rules added. |
| v0.2 (2026-12-04) | Review of held files. 49 practice files and 2 lessons added to the load. 14 files moved to publish-gated holds. Publish gate defined. Load set 117. |
