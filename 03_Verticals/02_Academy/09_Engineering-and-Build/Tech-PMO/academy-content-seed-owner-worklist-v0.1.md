---
title: "Academy Phase 1 content seed: owner work list for held rows"
type: worklist
status: draft
version: v0.1
date: 2026-12-03
owner: Arena 1 (CTO); content owner to be named by the Founder
---

# Academy Phase 1 content seed: owner work list for held rows

## 1. Purpose

Phase 1 loads learner content into a disposable database. The loader classifies each body as clean or held.

- **Clean (77 rows):** the extraction passes, the body has no residual internal text, and the source has no internal blockquote note. Clean rows still need a content sign-off before any publish (section 4).
- **Held (40 rows):** each row has one or more of the problems below. Nothing from this list is published or loaded as clean until its source is fixed and re-checked.

No body text is recorded in this note. Basenames only.

## 2. Hold reasons

| Reason | Count | Meaning | What the owner must decide or do |
|---|---:|---|---|
| link-only | 12 | Contains internal `[[...]]` wiki-link markup. Learners would see the raw markup. | Replace each link with plain text, or remove it, in the vault source. Do not leave `[[` in learner text. |
| review-text-only | 5 | Contains internal review wording in the body, such as "Founder review", "Draft for Founder review", "Founder-approved" or "**Status:**". | Remove the review wording from the vault source, or move it to a note that is not part of the learner body. |
| link-and-review-text | 8 | Both of the above. All 8 are FDE faculty-qualification lessons (`fde-fqp-*`). | Fix both problems in the vault source. |
| blockquote-only | 15 | The source has an internal blockquote note. The extractor already removes these notes from the body, but the source still counts as flagged, so the row is held. | Confirm the note is internal and not learner content. If the owner confirms, either clear the blockquote in the source or record the confirmation in the manifest review label. Only then can the row be re-classified. |

## 3. Work list (40 rows)

### 3.1 link-only (12)

| Basename | [[ count |
|---|---:|
| ag-integrated-application-activity-v1.0.md | 1 |
| ag-m01-lesson-practice-activities-v1.0.md | 3 |
| ag-m02-lesson-practice-activities-v1.0.md | 3 |
| ag-m03-lesson-practice-activities-v1.0.md | 3 |
| ag-m04-lesson-practice-activities-v1.0.md | 3 |
| ag-m05-lesson-practice-activities-v1.0.md | 4 |
| ag-m06-lesson-practice-activities-v1.0.md | 3 |
| ag-m07-lesson-practice-activities-v1.0.md | 3 |
| ag-m08-lesson-practice-activities-v1.0.md | 3 |
| fde-f1-u01-l01-python-record-validation-practice-v0.1.md | 1 |
| fde-f3-u01-l01-integration-patterns-practice-v0.1.md | 1 |
| fde-f4-u01-l01-intended-use-evaluation-practice-v0.1.md | 1 |

### 3.2 review-text-only (5)

| Basename | Review-text hits |
|---|---:|
| ag-m03-l02-identifying-and-prioritising-ai-risks-v1.0.md | 1 |
| ag-case-01-community-service-requests-v1.0.md | 2 |
| ag-case-02-college-support-review-v1.0.md | 2 |
| ag-case-03-retail-delivery-routing-v1.0.md | 2 |
| ag-fqp-m04-l02-v0.1.md | 1 |

### 3.3 link-and-review-text (8)

| Basename | [[ count | Review-text hits |
|---|---:|---:|
| fde-fqp-m01-l01-v0.1.md | 3 | 5 |
| fde-fqp-m01-l02-v0.1.md | 2 | 3 |
| fde-fqp-m02-l01-v0.1.md | 2 | 3 |
| fde-fqp-m02-l02-v0.1.md | 2 | 3 |
| fde-fqp-m03-l01-v0.1.md | 2 | 3 |
| fde-fqp-m03-l02-v0.1.md | 2 | 3 |
| fde-fqp-m04-l01-v0.1.md | 2 | 3 |
| fde-fqp-m04-l02-v0.1.md | 2 | 3 |

### 3.4 blockquote-only (15)

| Basename |
|---|
| ag-m01-l01-beyond-the-model-v1.0.md |
| ag-m01-l02-ai-in-organisational-workflows-v1.0.md |
| ag-m02-l01-what-ai-governance-is-v1.0.md |
| ag-m02-l02-accountability-and-authority-v1.0.md |
| ag-m02-l03-governance-across-the-lifecycle-v1.0.md |
| ag-m03-l01-understanding-ai-risk-v1.0.md |
| ag-m03-l03-risk-treatment-and-residual-risk-v1.0.md |
| ag-m04-l01-data-foundations-v1.0.md |
| ag-m04-l03-privacy-and-data-responsibilities-v1.0.md |
| ag-m05-l03-evidence-assurance-and-change-v1.0.md |
| ag-m06-l02-indian-context-v1.0.md |
| ag-m06-l03-selected-global-frameworks-v1.0.md |
| ag-m07-l01-monitoring-controls-and-evidence-v1.0.md |
| ag-m07-l02-incidents-and-escalation-v1.0.md |
| ag-m07-l03-change-and-improvement-v1.0.md |

## 4. Sign-offs needed before any publish

These sign-offs are separate from the classification work. None of them is done yet.

1. **Eight-form status paragraph.** The extractor removes the first paragraph of 31 bodies when it contains only one of eight internal authoring sentences (for example "This is not learner-release approval"). The content owner must confirm those eight forms are internal and may be removed from learner bodies. The list is held by Arena 1 in the extractor and the Arena 3 session records.
2. **Clean rows.** The 77 clean rows pass pattern checks. A content owner must still read them before publish. Pattern checks are not a content review.
3. **Scope.** The 12 `seed-scenario` rows (FDE scenario packs) are now loaded in `academy_dev` (129 rows in total, 2026-12-10, founder go recorded as D-19). They are unpublished. Their sign-off is still needed before publish, as for other rows.

## 5. Process for fixes

1. The owner edits the **vault source** (the programme folders under `03_Verticals/02_Academy/12_Programmes/`), not the repo mirror.
2. The owner notifies Arena 1 with the list of basenames changed.
3. The mirror in the repo (`content-seed/from-drive/`) is regenerated from the vault. The manifest hashes are updated in the same change. Arena 1 reviews the hash change before the mirror is accepted.
4. The disposable load is repeated (rebuild, load, checks). Counts must match the expected totals.
5. Nothing is published until the Founder approves publishing.

## 6. Status

- Clean rows in the disposable database: 77 of 117.
- Held rows: 40, listed above. None is accepted.
- Published rows: 0.
- Phase 1 done-when (row count matches the manifest, extraction clean, nothing published) is **not yet met**.
