# PH5 Production State Audit — 2026-08-25

**Source:** OpenCode deployment transcript supplied by AG.  
**Assessment status:** Database migration applied; application release blocked.

## Actual state

The deployment transcript establishes that migration `0042_self_paced_remaining_lessons` was applied to the linked production Supabase project and subsequently appeared in `supabase_migrations.schema_migrations`. The production query also returned all 25 programme lessons with `learner_content` populated, including Sessions 01–15 for Tier 2 and Sessions 01–10 for Tier 1.

This is a **partial production change**, not a complete production release. The API deployment failed with Fly.io HTTP 403 because the account still has overdue invoices. The frontend deployment was not attempted after the API build failure and should be treated as not deployed. Authenticated S01–S03 smoke tests were not executed, and no deployment report should be marked accepted.

| Item | Evidence | Actual status |
|---|---|---|
| Migration 0042 | `supabase db push --yes`; migration listed remotely as `0042` | Applied to production |
| Learner content | Production query returned all 25 lesson titles with populated `learner_content` | Verified populated |
| API tests | `49/49` passed in the OpenCode environment | Test gate passed; not a deployment confirmation |
| Frontend build | Build completed successfully | Build gate passed; not a deployment confirmation |
| Fly.io billing | `fly status` succeeded, but remote build returned HTTP 403 overdue invoices | Still blocking mutations/builds |
| API deployment | `fly deploy` failed during remote build | Not deployed |
| Frontend deployment | Not reached after API failure | Not deployed / unverified |
| Authenticated smoke tests | No evidence of execution | Not run |
| Release acceptance | No complete evidence chain | Not accepted |

## Risk assessment

The primary release risk is **version skew**: production database content now includes migration 0042 while the live application may still be running the prior API/frontend versions. Because the frontend lesson renderer and API behavior must be compatible with the new learner content, learner-facing lesson behavior must be considered unverified until the application release is deployed and smoke-tested.

The transcript also contains several invalid verification queries that reference nonexistent `courses` and `modules.track` fields or treat the text column `learner_content` as JSONB. Those failures do not invalidate the successful migration evidence, because the later schema inspection and title/length query correctly verified the populated text column. They do mean the verification procedure should be corrected before the next release.

## Required next action

Do not claim the release is complete. First clear and verify the Fly.io billing hold using a mutation-capable operation, then deploy the already-approved API and frontend exact SHAs. After deployment, execute authenticated smoke tests for Sessions 01–03, including the free-preview boundary and the lesson-specific segment sequence. Only then mark the release accepted and append the deployment report.

The production database migration is now an irreversible operational fact for rollback planning. If application deployment remains delayed, monitor learner access and be prepared to coordinate an application rollback or compatibility patch rather than applying additional schema changes speculatively.

**Author:** Manus AI
