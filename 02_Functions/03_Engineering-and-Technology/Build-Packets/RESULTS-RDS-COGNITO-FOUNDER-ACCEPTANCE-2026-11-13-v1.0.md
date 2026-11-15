---
title: "RDS + Cognito Founder Acceptance Results — controlled API canary"
type: cutover-results
status: living
version: v1.1
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[Academy-Auth-Migration-Plan-Cognito-v1.0]]"
  - "[[AUDIT-RDS-002-post-cutover-verification-v1.0]]"
  - "[[BUILD-RDS-APPLY-Results-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/RESULTS-RDS-COGNITO-FOUNDER-ACCEPTANCE-2026-11-13-v1.0.md"
tags: [results, cutover, aurora, rds, cognito, founder-canary, strict-tls]
---

# RDS + Cognito Founder Acceptance Results

> **Controlled scope:** API-only production canary. The production frontend was not changed.
> This record closes the founder's Cognito-to-API continuity acceptance and records the one
> narrowly authorized B2B continuity repair. It is not authorization for learner messaging,
> frontend rollout, Supabase retirement, or a broad identity migration.

## Verdict

**FOUNDER_COGNITO_API_ACCEPTANCE_PASS** — established by the composite read-only acceptance
record below after the final RDS progress probe clarified that the user-facing `8/25` completion
measure is **eight completed lessons**, rather than a raw count of all stored progress rows.

The API now accepts the founder's real Cognito access token through the canonical
`public.identity_links` record while using Aurora PostgreSQL with certificate and hostname
validation. The canonical founder UUID, administrator role, tenant, profile endpoint, progress
endpoint, organisation endpoint, and B2B admin endpoint all passed their controlled checks.

## Deployment and rollback posture

| Item | Recorded value | Result |
|---|---|---|
| Immutable API source | `6c84d44` — `feat(auth): stage Cognito dual issuer and strict RDS TLS` | deployed API artifact |
| Active image | `local/academy-api:cognito-6c84d44-arm64` | healthy |
| API health | `/health` reports SHA `6c84d44` | PASS |
| Canonical RDS writer | `academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com:5432` | PASS |
| Database posture | `academy_production` / `academy_admin` / TLS active | PASS |
| Official CA artifact | `certs/aws-rds-ap-south-1-bundle.pem` | raw SHA-256 `ca4a9dc14e06c3f84274eff3ffed0e5d4d3463141593e1159eb4a0904df6cd74` |
| RDS recovery anchor | `academy-prod-pre-cutover-20261115-140652` | manual, encrypted, available |
| API rollback image | `local/academy-api:d2d9-20261115-arm64` | retained |
| API environment rollback file | `/opt/academy/env/api.env.pre-cognito-20261115T211532Z` | retained |
| Frontend | unchanged | Supabase-era production frontend remains active |

## Runtime authentication posture

The deployed container read-back matched the intended runtime contract exactly:

```text
AUTH_ACCEPTED_ISSUERS=supabase,cognito
COGNITO_ISSUER=https://cognito-idp.ap-south-1.amazonaws.com/ap-south-1_EnA8V10rK
COGNITO_JWKS_URL=https://cognito-idp.ap-south-1.amazonaws.com/ap-south-1_EnA8V10rK/.well-known/jwks.json
COGNITO_APP_CLIENT_ID=2ij10slqa3pmmbuaqds375ste6
COGNITO_REQUIRE_IDENTITY_LINK=true
LAZY_PROFILE_PROVISIONING=false
```

`mismatched_flags` was empty and the runtime evidence marker was
`API_DUAL_ISSUER_RUNTIME_FLAGS_PASS`.

Supabase acceptance remains enabled only as staged rollback protection. No process in this
canary enabled lazy profile creation.

## Founder identity and API acceptance

| Contract | Evidence | Result |
|---|---|---|
| Cognito principal | founder password reset completed through the branded SES/Cognito path; a real Cognito access token was issued | PASS |
| Canonical identity | Cognito `sub` resolved through `public.identity_links` to `34e2a14a-b31e-4871-8b60-d985c08bba3e` | PASS |
| Principal access | canonical `public.users.role = admin`; canonical tenant is `33333333-3333-4333-8333-333333333333` | PASS |
| API token acceptance | authenticated `GET /v1/profile`, `GET /v1/progress`, `GET /v1/orgs/me`, and `GET /v1/admin/orgs` each returned `200` | PASS |
| B2B API acceptance | `/v1/orgs/me` response body contained a claimed `org_admin` membership for the founder | PASS |
| Strict RDS during acceptance | in-container direct RDS acceptance probes reported TLS active | PASS |

## B2B continuity repair

### Finding

The first founder acceptance probe found no organisation-membership row for the canonical
founder. The only existing claimed B2B membership belonged to a different Cognito-linked user
with `student` membership role. It was not the historical duplicate user and therefore could
not be reassigned without displacing an active learner.

### Authorized correction

A single strict-TLS, `SERIALIZABLE` transaction inserted one **additive** founder
`public.org_members` row into the same active organisation. Its transaction preconditions
required all of the following:

- exactly one existing organisation membership, owned by a Cognito-linked claimed student;
- no founder organisation membership and no organisation/email collision;
- canonical founder link cardinality one, role `admin`, and expected tenant;
- active target organisation with a free seat.

The inserted row is `claimed`, `org_admin`, targets the canonical founder UUID, and retains
`is_learner = true`. The transaction locks the relevant rows, rolls back on any mismatch, and
performs post-insert invariants before commit.

### Post-commit evidence

```text
mutation=inserted_one_additive_founder_org_member
founder_membership_role=org_admin
founder_membership_status=claimed
founder_membership_targets_canonical_uuid=true
original_student_membership_preserved=true
organisation_member_rows_after=2
verdict=FOUNDER_B2B_ADDITIVE_MEMBERSHIP_REPAIR_COMMITTED
```

No existing student membership, progress record, identity link, FDE record, or learner
credential was modified.

## Founder progress continuity

The direct strict-TLS RDS diagnostic for the canonical founder found:

| Stored state | Count |
|---|---:|
| all progress rows | 12 |
| distinct lesson rows | 12 |
| `completed` rows | 8 |
| `in_progress` rows | 4 |

The prior dashboard acceptance value `8/25` is therefore preserved as eight completed lessons;
the four additional rows are active learning progress, not a migration duplicate or loss.

## Messaging and preservation controls

- The branded sender remains exactly `Quintuple Academy <noreply@quintt.co.in>`.
- The founder-only reset path was used to establish the founder credential.
- **No learner reset, invitation, or bulk Cognito message was sent.**
- The sealed FDE preservation contract remains unchanged: 63 rows, two rubrics, SHA-256
  `63da0303ed485a76ba33d82be679cd1603e9c9b6a4114cff51014a511ee5a0fc`.
- The seven deliberately isolated public-user artifacts remain outside Cognito and
  `identity_links` migration scope.

## Still gated

1. **Analytics availability and verification:** the formerly hosted Metabase endpoint
   `https://academy-metabase.fly.dev/` has been decommissioned. A controlled public
   reachability probe returned `http=000`, `tls_verify=1`, and a connection-reset failure, so
   no datasource or dashboard verification is possible. Historical `metabase_ro` evidence must
   not be treated as a current analytics pass. Re-establishing an analytics host or formally
   retiring/replacing the Metabase surface is a separate Founder decision and deployment scope.
2. **Frontend Cognito canary:** production frontend remains unchanged. A founder browser login
   through a Cognito-capable frontend build is a separate, controlled deployment gate.
3. **Learner rollout:** no learner reset is authorized until analytics verification and founder
   browser acceptance pass.
4. **Supabase retirement:** do not disable Supabase issuer acceptance, remove rollback assets,
   or decommission Supabase Auth during this stage.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-13 | Recorded the post-cutover analytics finding: the historical Fly.io Metabase host is decommissioned (`http=000`, connection reset), so analytics is unavailable and cannot be marked verified. | Arena controlled cutover session |
| v1.0 | 2026-11-13 | Initial controlled API-canary evidence record: strict-TLS RDS API deployment, runtime dual-issuer flags, founder Cognito/API acceptance, additive B2B repair, and progress-continuity interpretation. | Arena controlled cutover session |
