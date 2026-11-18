---
title: "Academy Platform Hotfix — Source Release Validation"
type: platform-release-validation
status: source-merged-operations-gate-blocked
validation_date: 2026-11-13
merged_pull_request: 30
merge_commit: 10ab396d8e4dd2aee33e94a4acd657e1c3d63b87
main_sha_after_merge: 10ab396d8e4dd2aee33e94a4acd657e1c3d63b87
repository: academy-platform
main_sha: d59ba9019a1a30fa6467e2390f3dc7b3493db9d7
candidate_sha: 51115f8a6bdd8b0e99bcdf2e2e670843d0c42211
candidate_branch: origin/arena/337fbe28-academy-platform
merge_base_sha: d59ba9019a1a30fa6467e2390f3dc7b3493db9d7
migration: 20261118170637_admin_entitlements_read_columns
migration_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Hotfix-Release-Delegated-Authority-2026-11-13]]"
  - "[[Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Source-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Implementation-Authority-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, hotfix, release-validation, entitlements]
---

# Academy Platform Hotfix — Source Release Validation

## Validated source boundary

Platform Lane completed `PLATFORM-HOTFIX-RELEASE-VALIDATION-01` without contacting production or
modifying source. Current `origin/main` and the candidate merge base are both
`d59ba9019a1a30fa6467e2390f3dc7b3493db9d7`. Candidate
`51115f8a6bdd8b0e99bcdf2e2e670843d0c42211` is one commit ahead, zero behind, and can fast-forward
cleanly. No PR existed at validation time.

The exact candidate delta is one added file only:
`supabase/migrations/20261118170637_admin_entitlements_read_columns.sql` (17 additions, no deletions).
Its SHA-256 is recorded in this document front matter. It grants `authenticated` column-scoped `SELECT`
on exactly the locked 15 `public.entitlements` fields and nothing else.

Static checks passed: Git diff whitespace validation, isolated Python validation and the tracked
`contracts/check-conformance.sh` conformance check. The source inspection found no table-wide SELECT,
`id` or other unlisted-column access, writes, `COPY`, role change, grant option, RLS/policy/helper/API
change, membership or bypass-RLS change. Prohibited experimental versions
`20261118000001` through `20261118000005` are absent and the candidate has no dependency on them.

## Source merge result

The source gate passed and Platform Lane merged PR #30. Merge commit and resulting `origin/main` are
both `10ab396d8e4dd2aee33e94a4acd657e1c3d63b87`. GitHub CI and Git diff whitespace checks passed, and
the merged diff remained the exact approved one-file candidate. This source-control result did not apply
a migration or access production.

## Operations gate: bounded implementation required

The **production operations gate remains blocked** because the tracked Platform source does not establish
a safe Aurora migration path or a tracked rollback procedure for this hotfix. Its Supabase workflow
documents `supabase db push` but does not establish an Aurora route, while the separate
`npm run db:migrate` path rebuilds `public` and is explicitly not a hotfix release command. The completed
Infra audit confirms no alternative repository-owned Aurora mechanism exists.

No Local Mac deployment command may be improvised. Under delegated delivery authority,
`[[Academy-Infra-Aurora-Single-Migration-Release-Implementation-Authority-2026-11-13]]` authorises the
minimum bounded, source-only `academy-infra` implementation. A Platform companion revocation artifact is
also required. Neither may access production or secrets. Vault will review both source results before a
Local Mac release packet is issued.

**PLATFORM SOURCE MERGED; PRODUCTION OPERATIONS GATE BLOCKED ONLY UNTIL THE REPOSITORY-OWNED AURORA
SINGLE-MIGRATION RELEASE/ROLLBACK MECHANISM AND PINNED PLATFORM REVOCATION ARTIFACT ARE ACCEPTED.**
