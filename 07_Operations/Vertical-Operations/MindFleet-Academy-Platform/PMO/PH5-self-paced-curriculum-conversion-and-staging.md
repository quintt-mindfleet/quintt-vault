# PH5 — Self-Paced Curriculum Conversion and Staging Decision

**Status:** Staged; production deployment deferred  
**Decision date:** 2026-08-25  
**Owner:** Quintuple Technology / MindFleet Academy  
**Scope:** Academy platform, API contract compatibility, frontend lesson rendering, and curriculum seed migrations

## Decision

MindFleet Academy will deliver the AI Governance Programme as a self-paced learner experience rather than a direct classroom-transcript experience. The first two lessons remain freely accessible to authenticated users. Lesson 3 onward requires programme enrolment under the `module_access_policies` policy introduced in migration 0040.

All remaining classroom-based lessons in the current programme have now been converted into learner editions. Tier 1 Sessions 01–02 were already converted in migration 0041. The current staging change adds the remaining 23 lessons in migration 0042: Tier 1 Sessions 03–10 and Tier 2 Sessions 01–15. No production deployment is authorized while the Fly.io billing hold remains unresolved.

## Curriculum conversion scope

| Programme area | Lessons | Status |
|---|---:|---|
| Tier 1 Sessions 01–02 | 2 | Converted in migration 0041 |
| Tier 1 Sessions 03–10 | 8 | Converted in migration 0042 |
| Tier 2 Sessions 01–15 | 15 | Converted in migration 0042 |
| **Total programme** | **25** | **Self-paced conversion complete in staging** |

Each learner edition removes trainer/group/paper-based instructions and replaces them with individual, actionable guidance. Activities carry structured metadata including activity type, learner guidance, completion rule, and explicit field definitions. The approved `Self-paced practice` fallback is retained only where the source lesson lacks a canonical activity title; it is not treated as a segment mapping.

## Rendering contract

The frontend lesson renderer is expected to preserve the lesson’s authored sequence: hook, lesson-specific blocks and activities, and session close. It must not render the internal time plan as learner content. Markdown tables and other authored formatting must be rendered as themed UI elements rather than exposed as raw Markdown syntax. The frontend changes remain isolated to the existing `feat/free-preview-self-paced-sessions` branch in `academy-frontend-hardening`.

No API or tutor repository change is required for this curriculum content batch. The API branch is clean and remains aligned with the preview-policy implementation already staged.

## Validation evidence

The following gates passed on 2026-08-25:

1. `scripts/check_migration_0041.py` passed with balanced SQL statements.
2. `scripts/check_migration_0041_jsonb.py` passed with even JSONB key/value arguments.
3. `validate_remaining_editions.py` passed for all 23 learner editions and all activity title mappings.
4. Migration 0042 structural checks confirmed exactly 23 lesson updates and no overlap with Sessions 01–02.
5. Academy frontend `pnpm typecheck` passed.
6. Academy frontend `pnpm build` passed.

The generated authoring artifact is retained outside the repository at `/home/ubuntu/remaining_self_paced_editions.json` for staging audit purposes. The repository migration is `supabase/migrations/0042_self_paced_remaining_lessons.sql`.

## Release and rollback policy

Changes must be committed and pushed only to isolated feature branches. Do not merge to `main`, run `fly deploy`, or apply migration 0042 to the production database until the billing hold is cleared and the consolidated release candidate is approved. The release candidate must include the platform migration, frontend parser/renderer changes, and the already-approved preview policy. Rollback is by reverting the migration/application release as a coordinated unit; migration application status must be recorded before any production promotion.

## Open risks

The bulk authoring is structurally validated, but content QA is still required before commercial promotion. The highest-risk checks are semantic fidelity against the Vault source curriculum, activity prompt quality, and frontend rendering across all segment combinations. The fallback activity label should be reviewed by a curriculum owner before production if it appears in any learner-facing lesson.

## Related records

- `03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Lesson-Module-Architecture-v1.0.md`
- `03_Verticals/03_MindFleet-Academy-Platform/02_Specs/Academy-Platform-Frontend-Spec-v1.0.md`
- `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/PH5-admin-analytics-batch-progress-discovery.md`
- `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/Production-Release-and-Observability-Baseline-v1.0.md`
