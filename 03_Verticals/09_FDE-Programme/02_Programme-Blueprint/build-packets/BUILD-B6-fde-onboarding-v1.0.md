---
name: BUILD-B6 — FDE Onboarding (post-gate persistence)
type: build-packet
status: closed-verified
version: v1.3
created: 2026-11-13
owner: masterpod
target_row: N-598
---

# BUILD-B6 — FDE onboarding: data, profiles, tenant metadata

**Acceptance (plan row N-598):** an FDE learner's onboarding persists; direct FDE entry refused.
**Already shipped inside B5 (13-Nov):** direct entry refusal (409 `STAGE1_REQUIRED`), AG-completion gate (flip FDE enrolled→active on AG certificate), catalogue posture. What remains is **capture + persistence** for learners who become FDE-eligible.

## §1 Recon questions (resolved by P0, below — discovery-first, zero assumed names)

1. What does AG onboarding persist today and into which table(s)? (AG onboarding is live; measure its shape rather than assume.)
2. Is there a profiles table with a programme/extension slot, or is onboarding one fixed row per user?
3. Where does tenant metadata live (`tenant_id` on every table measured in B5 — single-tenant today; confirm the tenant bootstrap path for an FDE entrant)?
4. What does the engine do at first login of an FDE-`active` learner — does any FDE-specific onboarding screen exist in the frontend?

### §1a P0 results (13-Nov, rc0) — design lands schema-free

| Q | Measured |
|---|---|
| AG onboarding persistence | `profiles.onboarding_data jsonb NOT NULL DEFAULT '{}'` + `onboarding_completed_at`, `onboarding_version int default 1`, `onboarding_requested_at/by`, **`onboarding_previous jsonb`** — a full re-request/versioning rig already exists (admin can request re-onboarding; prior data archived) |
| Profile/programme slot | jsonb bag → **FDE extension needs NO migration**; FDE block writes under a namespaced key (e.g. `onboarding_data.fde = {…}`), version bump per existing rig |
| Tenant metadata | `tenants` (3 rows); enrollments single-tenant `33333333-…` (17 rows) — FDE entrants join the SAME tenant; no tenant bootstrap needed |
| Frontend | `src/routes/onboarding/route.tsx` + `src/config/onboarding.ts` (fields config), profile/settings plumbing live |
| Census | users 45 / profiles 20 / tenants 3 |

## §2 Design intent (to be shaped by P0)

- FDE onboarding = an **extension capture** on top of the existing AG onboarding record (not a second onboarding): collected at first FDE entry (flip→active → first visit).
- Fields (draft, founder/blueprint confirm): intended deployment context (institution/org name), role, prior platform exposure, device/environment readiness — the blueprint's deployment-first posture (§: "institution that already has one") suggests capturing the target institution context early.
- Persistence: `profiles.onboarding_data.fde` (jsonb namespace) + `onboarding_version` bump via the existing re-request rig. **Zero DDL.** No rewrite of the AG flow (G2 stands).

### §2a Field spec + rulings (13-Nov, spec-author; founder veto anytime — copy-level)

AG shape measured by engine: `FIELD_CONFIG` flat `{key,label,type,options,required}`; POST/PUT `/v1/profile/onboarding` filtered through API-side `ONBOARDING_DATA_FIELDS` (21 keys — silently drops unknown keys); `completeOnboarding` merges jsonb (`||`), archives `onboarding_previous`, stamps global completed_at/version. **FDE block (namespaced `onboarding_data.fde`):**

| key | label | type | options |
|---|---|---|---|
| `institution` | Target institution / employer | text | — (INDEPENDENT of AG `company`: deployment target ≠ employer — ruled) |
| `role` | Your role there | select | Engineering · Data/AI · Platform/DevOps · Product · Consulting · Other |
| `prior_exposure` | Prior AI deployment exposure | select | None · Coursework only · Prototype · Production |
| `environment` | Build environment | select | Own laptop · Cloud sandbox · Employer-managed device · Not sure yet |

plus namespaced `version` + `completed_at` inside the block.

**RULINGS:** (1) **namespaced `fde.version=1`** — a global `CURRENT_ONBOARDING_VERSION` bump to 3 would re-trigger onboarding on all 20 existing profiles (G2 violation; engine's trap analysis adopted). Namespaced version bumps re-trigger ONLY FDE-eligible profiles missing `fde.completed_at` at the required version. (2) **Entry = resumable dashboard card + dedicated `/onboarding/fde` route** (G4 skippable-but-resumable); no auto-redirect walls. (3) API: add `fde` to `ONBOARDING_DATA_FIELDS` with nested zod contract (unknown-nested-keys strict-reject, not silent-drop — silent drops are the bug class that just cost us a probe round); eligibility check server-side: only fde-enrollment (any status incl. enrolled) profiles may write `fde`. Engine call sites: routes/profile + profile service merge path.

## §3 Gates
G1 FDE onboarding submission persists and reads back after logout/login · G2 AG onboarding flow unchanged (regression: one AG signup walkthrough) · G3 direct-FDE-entry refusal still 409 · G4 onboarding skippable-but-resumable (no hard wall that strands a paying bundle learner) ⟦founder ruling if contested⟧.

## §4 Sequence
1. **P0 probe** (ships with this packet) + frontend-route read. 2. Design fixed from evidence. 3. Migration + API/frontend change. 4. Evidence → N-598 CLOSED. (Runs in parallel with B5's formal closure — test order + G6 — which is one founder action away.)

## CHANGELOG
| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-14 | CLOSED-VERIFIED: G1–G4 pass (engine b6-20261114). Findings: grant-codification → N-626; signup-provisioning gap → N-625. |
| v1.2 | 2026-11-13 | Field spec ruled (4 fields; institution ≠ company); namespaced fde.version (global bump = G2 violation, trap avoided); dashboard-card + /onboarding/fde entry (G4); API allowlist+nested-zod strict-reject + server-side fde-eligibility. Engine-ready. |
| v1.1 | 2026-11-13 | P0 absorbed: profiles carries onboarding jsonb + versioning rig → FDE extension is schema-free (`onboarding_data.fde`); single-tenant confirmed; frontend surfaces named. Next: read onboarding.ts for AG field shape, then fix FDE field set with founder. |
| v1.0 | 2026-11-13 | Authored: B6 scope halved by B5 (gating shipped); remaining = capture+persistence; discovery-first P0. |
