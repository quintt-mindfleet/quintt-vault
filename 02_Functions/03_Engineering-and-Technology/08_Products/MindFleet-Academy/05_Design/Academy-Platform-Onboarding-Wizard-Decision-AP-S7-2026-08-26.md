---
title: "Academy Platform — First-Run Role-Based Onboarding Wizard Decision (AP-S7)"
status: "approved / implementation in progress"
date: 2026-08-26
owner: "Quintuple Technology / MindFleet Academy"
tags: [academy-platform, onboarding, frontend, profile, authentication, role-based, railway, production-hardening]
persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform — First-Run Role-Based Onboarding Wizard Decision

## 1. Decision summary

MindFleet Academy will treat onboarding as a **first-run identity and learning-context wizard**, not as an account-registration form. Any authenticated user without a persisted profile must be routed to `/onboarding` before entering Dashboard or another protected application surface.

The experience is approved as a two-stage model:

1. **Minimum activation:** primary persona, role context, and learning intent.
2. **Role enrichment:** institution/company context, industry or management context, and optional LinkedIn profile.

The first release remains consent-gated for the governed learning record. Existing authentication, consent, enrollment, and profile API semantics are preserved except for additive role-specific profile fields.

## 2. Production issue addressed

The previous authentication flow routed password sign-ins and OAuth callbacks directly to Dashboard. This allowed an authenticated user with no `profiles` row to enter the application. Dashboard then requested `GET /v1/profile`, received `404 Profile not found`, and displayed a profile failure state.

The approved remediation is:

| Condition | Required behavior |
|---|---|
| Profile exists | Route to Dashboard or the requested protected destination |
| Profile endpoint returns 404 | Route to `/onboarding` |
| Session is invalid | Route to `/auth` |
| Network or 5xx failure | Show retryable verification error; do not misclassify as onboarding |

The guard must apply consistently to password sign-in, OAuth callback return, and an already-authenticated visit to `/auth`.

## 3. Approved persona taxonomy

The primary persona is a current operating context and can be changed later from Profile/Preferences. It is not intended to be a permanent identity label.

| Persona | Role-specific capture |
|---|---|
| Student or learner | Institution type, institution, course/programme, current year |
| Working professional | Company, current role, industry, management level, optional LinkedIn |
| Job-seeker or career switcher | Target role/field, target industry, experience band, optional LinkedIn |
| Educator or organisational lead | Organisation type, organisation name, role, learner/team scope |
| Investor or ecosystem partner | Firm/organisation, role, primary interest, optional LinkedIn |

The wizard minimizes free typing. Controlled selections are preferred for industries, role families, management level, experience band, institution type, organisation type, year, team scope, and interest area. Organisation and institution names remain text fields because no reliable bounded taxonomy exists for them.

## 4. Additive profile contract

The profile record stores onboarding context in the existing JSONB `onboarding_data` structure. The following fields were added additively to the API schema and whitelist; no database migration is required for the JSONB storage model:

`institution_type`, `company`, `management_level`, `experience_band`, and `linkedin_url`.

`linkedin_url` is optional and validated as a URL when supplied. It must not be mandatory because forcing external-profile disclosure can reduce completion and create unnecessary privacy friction.

Existing fields retained and reused include `institution`, `stream`, `degree`, `year`, `role`, `role_type`, `industry`, `target_role`, `timeline`, `team_size`, `draw`, `primary_goal`, and `domains`.

## 5. Experience and design rules

The wizard extends the Academy’s approved institutional design language: IBM Plex or the approved institutional type family, graphite/ink foundation, warm yellow accent, restrained governance green, tutor violet, low-contrast Möbius-inspired orbital forms, and controlled glow effects.

The interaction model is one decision per screen, with visible `Step X of Y`, a persistent progress rail on desktop, a compact progress header on mobile, large keyboard-reachable option cards, explicit focus states, reduced-motion support, and no reliance on color alone. The visual motif must remain subordinate to text legibility and contrast.

The completion screen must show a reviewable profile summary and explain that the information is used to personalize learning context. Users must be told that role enrichment can be updated later.

## 6. Repository changes approved

### academy-frontend

- Route authenticated users with a missing profile to `/onboarding` from password sign-in, OAuth return, and existing authenticated `/auth` visits.
- Extend the existing wizard persona configuration to support the approved persona taxonomy.
- Add selection-first role-specific fields and optional LinkedIn capture.
- Add persona descriptions to the accessible option rows.
- Mirror the additive profile request fields in the typed API client.

### academy-api

- Extend the strict profile schema with the additive role-specific fields.
- Extend the profile onboarding-data whitelist so those fields persist through `PUT /v1/profile`.
- No unrelated endpoint, authentication, payment, curriculum, or lesson logic is changed.

## 7. Deployment boundary

These changes are implementation work only until validation is complete. They must not be deployed to the Fly.io production route while billing remediation remains unresolved. The approved temporary deployment target is the existing Railway continuity environment after API and frontend validation passes.

The release sequence is:

1. Typecheck and build `academy-api` and `academy-frontend`.
2. Run accessibility and responsive checks for the wizard.
3. Validate missing-profile routing and successful `PUT /v1/profile` persistence with a controlled test account.
4. Commit the API and frontend changes on isolated feature branches.
5. Push branches to GitHub.
6. Provide the Railway deployment handoff for OpenCode execution.
7. Run post-deployment smoke tests before any custom-domain switch.

## 8. Open risks

The API’s profile completeness check currently treats any non-empty `onboarding_data` object as complete. If partial-save or resumable onboarding is introduced later, completeness should become an explicit versioned field rather than inferred from object cardinality.

The current onboarding consent flow remains a separate product constraint. The governed-record consent is required before completion. This is retained for the present release and should not be silently weakened while optimizing conversion.

Commercial qualification of investors, institutional buyers, or partners should not be mixed into learner onboarding. Such fields require a separately labelled, optional stakeholder-intelligence flow with explicit consent.

## 9. Acceptance criteria

The implementation is accepted only when a new authenticated user cannot reach Dashboard without either completing onboarding or receiving a clear, retryable platform error. A completed wizard must persist all submitted role-specific fields through `PUT /v1/profile`, persist consent through the existing consent endpoint, and return the user to Dashboard. Existing completed users must continue to reach Dashboard without seeing onboarding.


## 10. Post-smoke-test UX correction — final action visibility

A smoke test confirmed that onboarding submission worked functionally, but the final action was not discoverable in the viewport. The consent toggles were rendered inside the wizard card while the primary `Complete setup` action was rendered in a normal-flow footer below the card. On common viewport heights, the footer fell below the fold and appeared absent.

The frontend correction keeps the action in a **sticky, high-contrast footer** at the bottom of the viewport. On mobile, the footer stacks the controls and makes the primary action full width. The action has a minimum touch target height, visible keyboard focus, and contextual disabled text: `Enable learning record to continue` until the required governed-record consent is granted. After consent is enabled, it becomes `Complete setup`.

This preserves the existing consent gate and does not change the API or consent semantics. Validation completed with frontend TypeScript compilation, production build, and whitespace checks passing.

## 11. Release status after correction

The correction is committed on the existing isolated frontend branch and must be deployed to Railway before repeating the onboarding smoke test. Fly.io production and the custom domain remain unchanged.


## 12. Post-deployment correction — consent toggle contrast

A visual smoke test identified a separate issue from final-action visibility: all three consent switches were technically present, but their off-state track (`bg-surface-2`) and thumb (`bg-paper`) were too close to the pale page and card surfaces. This reduced discoverability and created an accessibility failure in practical use.

The shared `ToggleRow` component was corrected rather than patching onboarding-only markup. Off-state switches now use a visibly bounded medium-contrast track and border. On-state switches use the Academy accent with a restrained focus glow. The thumb remains visually distinct in both states. All switches now expose an explicit accessible label and have a visible keyboard focus ring with offset.

The change applies consistently to onboarding and any other product surface using `ToggleRow`. Consent behavior, state handling, and the governed-record requirement are unchanged.

Validation completed with frontend TypeScript compilation, production build, and whitespace checks passing.


## 13. Release-line policy — main is the Fly-ready production line

The Academy repositories now use `main` as the authoritative, latest validated release line for future Fly.io deployment. Railway continuity branches remain available as deployment history and rollback references, but new production-ready changes must be merged into `main` after validation.

The following validated branches were merged into and pushed to their respective `main` branches:

| Repository | Main release SHA |
|---|---|
| `academy-api` | `a82cd2b99d3b841cb9a36d189aa6bfca872dbd8f` |
| `academy-frontend` | `6c726329309131673bf426b172a51782a5b60f75` |
| `academy-platform` | `7dd2d13e51fe19119510b284e5aeb332148b2bd3` |
| `academy-infra` | `f4830136ab1513a8861531db5d9681133a1cb794` |

Before merging, rollback tags were created using the `backup/pre-onboarding-main-*` naming convention. The frontend main worktree had a generated route-tree watcher conflict; the watcher was stopped, the generated artifact was preserved, and the merged main branch passed typecheck and production build after installing the already-declared lockfile dependency.

This policy does not imply automatic deployment from `main`. Fly deployment remains an explicit release operation after billing, environment, migration, health, and smoke-test gates pass. Railway may continue serving the interim production path until Fly is cleared for cutover.


## 14. Admin Students `(unknown)` email incident

The admin role was confirmed intact in production. The affected account remained `admin` in `public.users`, and the correct Supabase project and tenant were verified. The `(unknown)` values in Admin Students were caused by the API email-enrichment implementation, not by RLS denying the administrator.

The previous implementation called `/auth/v1/admin/users` with PostgREST-style `id.eq.*` query parameters. The Supabase auth-admin list endpoint is paginated and returns a user collection; the malformed filter produced an empty email map, after which the response intentionally fell back to `(unknown)`.

The API was corrected to fetch paginated auth-admin users with the service-role key, retain only the tenant-scoped IDs already selected by the database query, and emit a structured warning when requested emails remain unresolved. Authorization semantics and RLS policy were not changed.

The fix was committed and pushed:

| Item | Value |
|---|---|
| Fix branch | `fix/admin-students-email-resolution` |
| Fix commit | `b450f0a389c8156d81f38c62452767cbbffa1e2a` |
| API main commit | `e086686ab5ae331da87ffa3d2561699696552c9f` |
| Rollback tag | `backup/pre-admin-students-email-fix-main` |

The Railway API service must have `SUPABASE_SERVICE_ROLE_KEY` configured at service/environment scope. Its value must never be printed or committed. The deployment verification must include an authenticated Admin Students request and confirm the response contains real emails rather than `(unknown)`.

## 15. Enterprise operating-surface discussion backlog

The Academy is now moving from a learner-facing product with admin utilities toward a governed operating surface. The next product discussion should separate three layers:

1. **Operational control:** student provisioning, enrollment changes, cohort/batch management, access grants, audit logs, support triage, and escalation ownership.
2. **Decision intelligence:** learner funnel, completion, engagement, conversion, revenue, capacity, incident, and programme-quality reporting.
3. **Stakeholder narrative:** investor and institutional reports generated from governed metrics, with explicit period, source, and confidence metadata.

The AI Tutor is not yet an experience that should be marketed as active until its runtime dependency, authorization boundary, corpus grounding, cost controls, and failure state are verified in production. A disabled or placeholder Tutor entry should be honest and visually distinct from an available capability.

Profile should become the canonical identity surface for the user’s role context, institution/company context, learning intent, consent, and visibility controls. The current hardcoded `student · governed learner` label should be replaced with the authoritative application role or a neutral fallback.


## 16. Production enhancement programme — Lesson Start Briefing

The first approved enhancement is a metadata-driven Lesson Start Briefing shown before every lesson begins. It addresses learner feedback that users did not know what to read, where to respond, how timed learning works, or what marks completion.

The briefing uses the lesson payload and parsed learner-facing segment configuration. It presents the actual lesson title, estimated duration, activity count, sequential segment names, learner actions, timed-learning rule, early-exit behavior, and a support route expectation. The primary acknowledgement is intentionally explicit: `I understand — start lesson`.

The briefing is responsive, keyboard-focusable, dismissible with Escape or an explicit Not now action, uses high-contrast controls, and does not expose internal authoring metadata such as trainer notes or lesson time plans. Progress is marked `in_progress` only after the learner acknowledges the briefing; loading a lesson no longer silently starts the learning session.

Implementation:

| Item | Value |
|---|---|
| Repository | `quintt-mindfleet/academy-frontend` |
| Branch | `feat/lesson-start-briefing` |
| Commit | `009c562304c5e9915e46310c2a6a2a2b10d4bf6a` |
| Validation | TypeScript and production build passed |
| Production deployment | Not performed in this change |

## 17. Entitlement census gate

Before revoking legacy complimentary access, a read-only census must classify current MindFleet Academy learners into Razorpay paid, manual payment requiring verification, legacy complimentary, preview-only/registered, and unknown requiring founder review. The sandbox cannot access Railway’s CLI credentials, so the production census remains pending execution from the operator’s authenticated OpenCode/Railway environment.

No enrollment, payment, entitlement, or access record has been changed. The universal two-lesson preview policy remains separate from any full-programme complimentary grant and must be preserved during future revocation operations.


## 18. Entitlement ledger and Admin Students classification console

The approved entitlement operations work was implemented as an additive release. No existing enrollment, payment, preview, or access row was changed.

Migration `0043_entitlement_ledger.sql` creates `public.entitlements` with tenant/user scope, programme/module/lesson scope, explicit source (`preview`, `razorpay`, `manual_paid`, `complimentary`, `admin_override`), lifecycle status, reason/evidence, payment linkage, non-sensitive transaction reference, verification actor/timestamp, grant actor/timestamp, revocation actor/timestamp/reason, effective window, and audit-compatible timestamps.

RLS is enabled. Entitlement reads, inserts, and updates are admin-only and tenant-scoped. Deletes are denied. The migration does not backfill or infer historical entitlements. Existing preview policy remains in `module_access_policies` and is not represented as an automatic grant.

The API now returns the latest entitlement classification in `GET /v1/admin/students` and adds `POST /v1/admin/students/:studentId/entitlement`. This endpoint appends a classification record and immutable audit event; it explicitly returns `access_changed: false` and does not activate, revoke, suspend, or alter enrollment access.

The Admin Students frontend is now an Entitlement Operations Console with aggregate counters, access-source filters, learner search, enrollment status, latest classification source, evidence reason, and a responsive classification drawer. The UI makes the non-mutating boundary explicit and captures only non-sensitive transaction references.

Release branches:

| Repository | Branch | Commit |
|---|---|---|
| `academy-platform` | `feat/entitlement-ledger` | `de6fcbde3de88f0e1c325a2b40b3d493485f1478` |
| `academy-api` | `feat/entitlement-classification-api` | `dec164247b25c0a0dba07605be78028282e6ec87` |
| `academy-frontend` | `feat/entitlement-operations-console` | `aab4f45614827ecc5f5ef1e648224768d910e90a` |

The API and frontend type checks pass. The frontend production build passes. The API package-level typecheck command is blocked only by the sandbox pnpm ignored-build-script policy; direct `node_modules/.bin/tsc --noEmit` passes. Production migration application and authenticated endpoint smoke tests remain deployment gates.


## 19. Admin Students operating boundary

The Admin Students console preserves two separate operations. `Record classification` appends an entitlement ledger record and audit event but returns `access_changed: false`; it does not change current access. `Grant full access` remains a separate explicit action for preview-only learners and continues to use the existing audited enrollment activation path. This separation prevents classification work from accidentally granting or revoking access.

The console now exposes aggregate learner counts, source filters, search, current enrollment state, latest entitlement evidence, and a responsive admin drawer. Revocation controls are intentionally not introduced in this release; they require the entitlement ledger and explicit founder-operated confirmation in a subsequent release.

Final frontend branch commit after preserving grant access:

| Repository | Branch | Commit |
|---|---|---|
| `academy-frontend` | `feat/entitlement-operations-console` | `3414cf0a583da1262ff6b603ef374e6dbce7e0db` |


## 20. Learner support and escalation workflow

The learner support release adds a structured, tenant-scoped workflow. Migration `0044_learner_support_escalation.sql` extends `escalation_queue` with requester ownership, category, subject, description, priority, non-sensitive operational context, SLA due time, and last-response metadata. Existing Tutor-created escalation records remain valid.

Learners can submit cases through `POST /v1/escalations/support` and view their own history through `GET /v1/escalations/mine`. Categories are content clarity, technical issue, access/payment, assessment, and other. The default response target is 24 hours. The admin/faculty queue can claim and resolve cases through the existing state machine, now available to admins as well as trainers.

The frontend adds a learner Support route with selection-first category capture, priority, subject, description, response-target guidance, sensitive-data warning, and visible case history. The application shell links Support for learners and the real escalation queue for administrators. The previously static faculty queue is now API-backed.

The API also adds an append-only neutralization endpoint for synthetic or invalid entitlement classifications. It retains the original ledger evidence and appends a revoked corrective record with an audit event; it does not change enrolment access.

Release branches:

| Repository | Branch | Commit |
|---|---|---|
| `academy-platform` | `feat/learner-support` | `f928d3fe55388b17951373943e05e52b7952cebd` |
| `academy-api` | `feat/learner-support-api` | `401db7fc24351be92316904899b04ddee74d760b` |
| `academy-frontend` | `feat/learner-support` | `f46922fe5694f5e8728937586030cff08d605a3b` |

Validation passed for API direct TypeScript compilation, frontend TypeScript compilation, frontend production build, and migration/diff checks. Production migration application, deployment, authenticated learner submission, admin queue, and synthetic-record neutralization remain deployment gates.


## 17. Integrated learner support, SLA analytics, and timed-learning acknowledgement — 2026-08-26

The learner support release now propagates lesson context into support requests. The context includes course, module, lesson, current segment index, and a client-generated learning-attempt correlation identifier. The support page makes the attached context visible before submission. The identifier is operational correlation only, not an authoritative server session.

Admin Analytics now exposes tenant-scoped support operations metrics: open cases, overdue cases, resolved cases, average resolution hours, median resolution hours, and SLA attainment. The response target is 24 hours and the resolution clock is defined as `created_at` to `resolved_at`.

The pre-lesson briefing now requires an explicit timed-learning acknowledgement before the lesson player records `in_progress`. Learners must confirm that they understand the sequence, required responses, and configured timing. The primary action remains disabled until acknowledgement and then reads `I understand — start lesson`.

Release references:
- API branch `feat/learner-support-api`, commit `43f541b80f2c8a57ce7ff25abada3ece15512ce1`.
- Frontend branch `feat/learner-support`, commit `f062cdf7858d8fad699934aa3c8ccd20a6c60265`.
- API and frontend typechecks passed; frontend production build passed.
- Production deployment requires migration/release sequencing and authenticated smoke tests.
- Existing access, payment, role, and curriculum records are unchanged.


## 18. Support Queue v2 — governed operational console

Support Queue v2 replaces the basic open-case list with a governed operational console. The queue supports state, priority, and SLA filters; overdue and approaching-SLA ordering; explicit exclusion of synthetic/test cases by default; and a case detail view with learner-safe context, lesson metadata, support history, and response actions.

The additive platform migration `0045_support_queue_v2.sql` adds `first_response_at`, `reopened_at`, and `is_test_case` to `escalation_queue`, plus the append-only `escalation_messages` table. Message visibility is either `learner` or `internal`; internal notes are not learner-visible. The migration preserves existing cases and denies message deletion.

API capabilities include filtered queue listing, case message history, staff learner-visible responses, internal notes, and an admin/trainer reopen action requiring a reason. Learner access, payments, roles, and existing support history are unchanged.

Release references:
- Platform branch `feat/learner-support`, commit `e967d1136a924dd4fb9a9262900b6817ddec1612`.
- API branch `feat/learner-support-api`, commit `bf27fb84e98aa955c54c185059a743e898397e8c`.
- Frontend branch `feat/learner-support`, commit `4565407e4561705e13abbfc9326821feb299d6fa`.
- API TypeScript compilation passed.
- Frontend TypeScript compilation and production build passed.
- Production deployment requires migration 0045, API, then frontend in that order.

Operational policy: Support Queue metrics exclude `is_test_case = true` by default. Synthetic records are never inferred automatically. Reopen actions append an internal audit message and do not alter learner entitlement or programme access.


## 19. Admin learner detail drawer

The Admin Students console now includes a read-only learner detail drawer combining the canonical learner profile, auth email, role, enrollment state, programme, entitlement history, lesson progress, and support history. The drawer is tenant-scoped and uses a new `GET /v1/admin/students/:studentId/detail` endpoint. It does not change learner access, entitlements, payments, progress, roles, or support records.

The API aggregates existing records from `users`, `profiles`, `enrollments`, `entitlements`, `progress`, and `escalation_queue`; auth email is resolved server-side through the configured Supabase Auth Admin key and never exposed as a service credential. The frontend provides keyboard-accessible responsive presentation with explicit read-only labeling.

Release references:
- API branch `feat/learner-support-api`, commit `e4642afde2d9caeae67e287e28fb1c24b140beda`.
- Frontend branch `feat/learner-support`, commit `fd99c47784e37fde2fa60407508d58cbaa9a5e77`.
- API TypeScript compilation passed.
- Frontend TypeScript compilation and production build passed.
- Deployment requires the API before the frontend; no database migration is required for this read-only endpoint.


## 20. Support Queue integration in learner detail

Migration `0046_learner_detail_support_index.sql` adds a tenant/requester/update index for the read-only Admin learner detail support-history query. The migration does not alter access, support state, messages, entitlements, or payments.

The learner detail drawer now surfaces Support Queue v2 state for each learner case, including category, priority, state, SLA status, and a direct link to the governed Support Queue. The drawer remains explicitly read-only; queue actions continue to be performed through the existing Support Queue workflow.

Release references:
- Platform branch `feat/learner-support`, commit `2039cfec3a8cb41cc7bd074823fbc8f79cd2e27d`.
- API remains at `e4642afde2d9caeae67e287e28fb1c24b140beda` because the learner detail endpoint was already present and no API code change was required for this integration.
- Frontend branch `feat/learner-support`, commit `2946c032200d4052d1ca84578698811671e1f0c4`.
- API TypeScript compilation passed; frontend TypeScript compilation and production build passed.
- Deployment order is migration 0046, then API verification, then frontend deployment.
