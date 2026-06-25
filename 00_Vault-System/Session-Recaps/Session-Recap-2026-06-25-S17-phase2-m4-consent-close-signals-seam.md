---
title: "Session Recap — S-17 — Phase-2: M4 consent ledger closed (T-2.1), signals consent-scope seam (T-2.2 Half-A), four academy-residue surfaces flagged"
type: session-recap
session_id: S-17
status: locked
version: v1.0
last_updated: 2026-06-25
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: none
heads: { platform: f3a7b00, api: c3c665c, tutor: a55f44a, infra: 615766a, vault: <fill-after-push>, frontend: 6ca2048 }
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0-1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0-1]]"
  - "[[Edu-OS-Consent-and-Guardian-Authorization-v0-1]]"
  - "[[Session-Recap-2026-06-25-S16-phase2-embedding-retrieval-audit-guard]]"
tags: [session-recap, edu-os, stage-3, phase-2, t-2.1, t-2.2, m4, consent-ledger, provision-signal, definer-seam, false-green, academy-residue, gap-23, gap-25, gap-26]
---

# S-17 — Phase-2: M4 consent ledger closed (T-2.1), signals consent-scope seam (T-2.2 Half-A), four academy-residue surfaces flagged

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only). R36 owns build-provenance (consolidates at the gate). This recap owns the live ledger + root-causes + decisions + resume pointer for THIS window only.

## 1. RESUME-HERE

- **State:** Phase-2 mid-build, clean close. T-2.1 (M4 consent ledger) fully closed + proven. T-2.2 Half-A (signals consent-scope, DB-enforced) closed + proven. T-2.2 Half-B (behavioural-exclusion) blocked on a founder vocabulary ruling → vault amendment. Four academy-residue surfaces surfaced by matcher-tightening, honestly flagged as skips+gaps (not regressions — never-worked routes the loose suite was hiding).
- **HEADs at close:**
  - platform `f3a7b00` (0037 provision_signal seam; built on `3a26fda` 0036→0031-0036 consent spine, on S-16 `c33870d`)
  - api `c3c665c` (signals→seam; built on `48359e7` skips, `4b9cb95` consent rewire, `1f65e75` audit_ref, on S-16 `ee5f710`)
  - tutor `a55f44a` · infra `615766a` · frontend `6ca2048` (all unchanged from S-16)
  - vault: S-16 `294a237` HEAD; this window's VAULT packet (S-17 recap) pushes on top. No R33/R36 content writes this window (phase-gate cadence; gate not reached).
  - Code repos LOCAL only.
- **NEXT (Phase-2, ordered)** — three founder decisions parked, then build:
  1. Founder rules on Half-B signal vocabulary (the two questions in §4) → Brain drafts the permitted-comprehension-signal catalogue vault amendment (R-numbered) → founder ratifies → Half B = one guard inside `provision_signal` (0037 reserves the spot). Closes T-2.2.
  2. Founder rules on GAP-25 (escalation/G3) priority — demo-load-bearing but unbuilt; pull into Phase-2 as a row or leave gapped until natural slot.
  3. Founder rules on GAP-26 (matcher-audit) sequencing — front-load the api-suite integrity sweep, or amortize per-surface.
  4. Then the platform-governance bulk continues: T-2.3 (M7 child-data), T-2.4 (M5 regrain — also clears the assessment skip), T-2.5 (M6 hash-chain — `consent_events` hash columns already shipped nullable, forward-ready), T-2.8 (M8 govt-aggregator), T-2.9 (compliance tables).
- **Phase-2 gate:** NOT closed. ~35-40% by row count (T-2.10, T-2.7, T-2.6, T-2.1 substantially done; T-2.2 half-done; ~6 not started). Rows flip together at the gate, one VAULT packet, per-row DOD-reconcile.

## 2. Completed-action ledger (this window)

| Item | Done | Commit |
|---|---|---|
| `audit_ref` surfacing (relay returns governed UUID, retire vestigial `turn_id`) | suite 40/40 | api `1f65e75` |
| M4 platform spine: `consent_purposes` catalogue | proven (RLS+grant; tenant-agnostic cross-join; GAP-17/18 caught) | platform `78a61f6`-era |
| M4: `consent_events` ledger + immutability + `current_consent_state` view | proven (view cross-tenant leak caught → `security_invoker`, GAP-20) | platform `229911d` |
| M4: backfill guard (fail-closed; dpdpa structurally empty) | proven non-vacuous | platform `c07cd12` |
| M4: rebind `signals.consent_id`→`consent_events`; DROP `dpdpa_consents` | FK enforces | platform `78a61f6` |
| M4: `provision_consent_event()` DEFINER chokepoint | forge-proof (principal/tenant/consent-gated guards) | platform `b099d16` |
| M4: `api_label` vocabulary-as-catalogue-data (Decision C) + seam refactor | both directions, no code map | platform `f430e6d` |
| M4: `current_consent_state` exposes `event_id` (FK consumer fix) | `id_matches=t`, `cross_state=0` | platform `3a26fda` |
| api consent rewire (route→DEFINER seam, view read, onboarding+shadow-tables deleted, openapi reconciled) | 11 files +89/−262 | api `4b9cb95` |
| api downstream reconcile (SignalRepository→ledger; enrollment Gate-2 deleted; contracts dead-code) | folded into above | api `4b9cb95` |
| api fix-forward: test catalogue seed + exact-status matchers + 4 honest skips | 35 pass / 4 skip, zero 500s in log | api `48359e7` |
| T-2.2 Half-A: `provision_signal()` DEFINER seam + append-only grant lockdown | 4 DB proofs (direct-INSERT refused, no-consent RAISE, withdrawn≠active, cross-principal refused) | platform `f3a7b00` |
| T-2.2 Half-A: api signals→seam (drop app-side resolve; map RAISE→409) | 409 via seam + 201 via seam, exact codes | api `c3c665c` |

## 3. Bugs/defects cleared (also R36 Tier-1)

1. **`audit_ref` discarded** — `AuditRepository` returned `Promise<void>`, threw away the governed UUID. → returns `Promise<string>` via `AS audit_ref`.
2. **Catalogue FK at migrate-time** — 0030 hardcoded demo-tenant FK failed (tenant table empty at migrate). → tenant-agnostic cross-join + seed.sql demo catalogue (GAP-17).
3. **RLS policy without grant is inert** (GAP-18) — added `GRANT SELECT TO authenticated`.
4. **View cross-tenant leak** (GAP-20) — PG views don't inherit base RLS → `WITH (security_invoker=true)`.
5. **`current_consent_state` omitted `event_id`** — view derived state but dropped the PK the FK consumer needs → 0036 `id AS event_id` (DROP+CREATE, PG forbids in-place col rename).
6. **THE FALSE-GREEN (headline):** `4b9cb95` committed a broken consent path on 39/39 green — `provision_consent_event: unknown consent_type personalization`, status 500, accepted by `expect([201,500])`. Root cause: test runs as TEST_TENANT (…0010), whose catalogue was never seeded; only demo `2222…` is. The DEFINER correctly refused; the fixture was broken. → seed TEST_TENANT catalogue + tighten matchers.
7. **Four never-worked academy-residue routes** surfaced by matcher tightening: enrollment POST/GET (student_id ≠ user_id, no program column), escalation (full model divergence: session_id/state/assigned_mentor vs governed user_id/status/reason), assessment (deliberate `NOT_IMPLEMENTED_M5` stub). All 500'd since day one, hidden by `[...,500]`. → `it.skip` with gap-IDs in test names.
8. **Signals consent app-enforced-only** (3 holes: app-side check, FK guarantees event-not-grant, no caller-binding) → `provision_signal` DEFINER seam closes all three at the DB.

## 4. Decisions & Ratifications (this window)

- **Decision C (consent vocabulary as catalogue data)** — founder-approved. The api↔purpose_key map lives as `consent_purposes.api_label` (data, one place, both directions), not a hardcoded CASE. Eliminated the dual-map drift surface.
- **Enrollment Gate-2 (governed_record consent) DELETED** — founder-ruled. Enrollment is `legal_contractual` basis (R26 §3), not consent-gated. Gating it on consent was a DPDP category error (B2C self-onboarding residue). Removing it = removing a misclassification, not weakening governance.
- **"The database makes it impossible" extended to consent + signals.** `provision_consent_event` (consent coherence) and `provision_signal` (consent-scope) both enforce at the DB, adversarially proven. The signals seam's withdraw→refuse is a clean minister-demo artifact.
- **`provision_signal` is the single chokepoint for BOTH halves of T-2.2.** Half-A (consent-scope) built; Half-B (behavioural-exclusion vocabulary guard) reserved inside the same function (0037 forward-note). Half B = one-function edit once the vocabulary is authored.
- **PARKED FOR FOUNDER (the resume pointer):**
  - **Half-B ruling #1** — permitted signal set: `closed-minimal` (concept_viewed/concept_mastered/module_completed/assessment_submitted/assessment_outcome/lesson_progressed, derived from R11/R13 SPECs; everything else incl. time_on_task rejected by absence) vs broader. Brain lean: closed-minimal (under-inclusive is safe + caught in test; over-inclusive is a moat breach; short complete list = stronger DD).
  - **Half-B ruling #2** — catalogue scope: comprehension-only vs include operational. Brain lean: comprehension-only (operational/compliance have their own surfaces; keeps signals comprehension-pure).
  - **GAP-25 escalation/G3 priority:** the abstention→human-review governance path is broken-dormant; demo-load-bearing ("when the AI doesn't know, a human is notified"). Pull into Phase-2 as a row, or leave gapped? Brain lean: founder's call — it's a demo-priority/vision question, not a sequencing-by-dependency one.
  - **GAP-26 matcher-audit sequencing:** front-load the full api-suite `[...,500]` audit, or amortize per-surface. Brain lean: amortize + record the standing rule, unless founder wants a clean DD-confidence sweep first.

## 5. Patterns & Operating Lessons (also R36 Tier-2)

1. **Read the LOG, not the summary line.** "39/39 passed" was true while the log showed `status: 500 + unknown consent_type`. The summary lies when matchers accept the error status. Every green close this window was gated on a `grep 'status: 500|does not exist|permission denied'` returning clean — that grep, not the vitest summary, is the evidence.
2. **A matcher that accepts the error status it's meant to prevent is itself a defect.** `expect([201,500])` tests nothing. Tightening to `toBe(201)` is non-negotiable on any governed path. Tightening revealed four never-worked routes — the tightening didn't break them, it stopped hiding them.
3. **The honest-skip vs false-green distinction.** `it.skip('… [SKIP: GAP-NN reason]')` declares an unbuilt surface truthfully and self-documents what unblocks it; `expect([…,500])` hides a break. Never loosen a matcher back to green — skip-with-reason or fix.
4. **Scope discipline under a ballooning packet.** T-2.1's api rewire grew 7→11→16 files as each consent-state consumer surfaced. The repeated lesson: "rewire X" means "everything that reads X's state." But the fix for academy-residue adjacent surfaces (enrollment/escalation) is skip+gap, NOT fold-into-the-current-packet — that's how you keep one atomic change atomic.
5. **A DEFINER granted to authenticated re-imposes its predicate internally or it's a backdoor** (the 0025 lesson, reconfirmed twice: provision_consent_event, provision_signal). Prove it adversarially — the happy-path test is not enough; a deliberate cross-principal/forge call MUST be refused.
6. **Brain self-reversal (recorded):** I called escalation "a one-word state→status fix"; the full repo read showed the entire escalation model diverges (session/mentor-pipeline vs user/status/reason). Reversed to skip+gap. The partial read (one query) generalized wrong; the full-repo read corrected it. Discovery-before-author, applied to my own hypothesis.
7. **The seam is the factoring win.** Building `provision_signal` for Half-A consent-scope also builds the chokepoint Half-B's vocabulary guard drops into. One seam, both governance properties. Reserve the spot in the first build.

## 6. Anomalies & Drifts Surfaced (register gaps — homed, for the Phase-2 gate VAULT packet)

- **GAP-17** — migrations must not FK-depend on `seed.sql` entities; per-tenant catalogue data uses cross-join over tenants, demo rows in `seed.sql`, real rows from provisioning. Bit twice (consent route + test fixture). Test fixtures must provision a tenant the way real provisioning does.
- **GAP-18** — every `authenticated`-readable table needs BOTH an RLS policy AND a `GRANT SELECT`; proof must distinguish permission-denied from RLS-filtered.
- **GAP-20** — PG views don't inherit base RLS; need `WITH (security_invoker=true)`; proof must read the VIEW cross-tenant.
- **GAP-22 (escalated)** — read the log not the summary; matcher accepting the error status = defect; `REDIS_URL= npm run test` clean-in-log before any commit on a tested path. Three commits this window touched consent before a clean green.
- **GAP-23** — api `EnrollmentRepository` queries a non-existent schema (academy `user_id`/`program`/`pending_payment` vs governed `student_id`/`status='enrolled'`). Never worked. Reconciliation entangled with S-10 (is `program` in the institutional model?). No R33 row yet — may fold into T-2.3/T-2.4 or need its own.
- **GAP-25** — api escalation model diverges from governed `escalation_queue`. G3 abstention→human-review (relay `appendEscalation`) is dormant-broken. Which model is correct = vault/SPEC disposition. No R33 row yet. Demo-load-bearing.
- **GAP-26 (headline)** — the api test suite structurally masked api↔platform integration failures via `[...,500]` matchers; ≥4 never-worked routes hidden. Standing rule: no matcher accepts the error status it's meant to catch; audit existing ones. The single most important DD finding of the window — the evidence apparatus itself was lying about integration. (Subsumes GAP-22's mechanism.)
- **Carried from S-16:** GAP-10 (G1 key-distribution unbuilt), GAP-13 (void `/v1/tutor/audit` in T-2.6 row text). GAP-11 (full-stack governed turn tenant+user seed) — closed this window (seed.sql demo chain a37d10c).
- **DOD-reconcile note (T-2.2):** R33 tags T-2.2 WIRE; reality is WIRE+EXTEND (signals needs a `signal_type` column for Half-B — net-new schema, doesn't exist yet). Gate-honesty note, not a blocker.
