---
title: "Session Recap — S-10 — Phase-0 closeout open: T-0.5 contract-drift gate GREEN + schema↔code identity-model gap + MAP/B2C-Surface Excision reframe (founder-ratified)"
type: session-recap
session_id: S-10
status: locked
version: v1.0
last_updated: 2026-06-24
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: none
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"        # R33 — plan (NO flips this window; disposition deltas deferred to the re-ratification window)
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"               # R36 — provenance (Tier-1 entries below; promotes at the Phase-0 gate)
  - "[[Edu-OS-Refactor-Plan-v0.1]]"                          # R28 — disposition deltas land here in the re-ratification
  - "[[Edu-OS-Product-Definition-and-Vision-v0.1]]"          # subject-reframe target
  - "[[Edu-OS-Glossary-and-Canonical-Terminology-v0.1]]"     # canonical-term reframe target
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]" # data-fiduciary premise reframe target
  - "[[Session-Recap-S-09]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-S-10.md
tags: [session-recap, edu-os, stage-3, phase-0, t-0.5, contract-drift, schema-code-gap, b2c-excision, institutional-subject, re-ratification, capstone-regrain]
heads: { platform: 801110b, api: d3e39c7, tutor: efcda76, infra: bae6b85, frontend: 6ca2048, vault: 0111dc8 }
---

# S-10 — Phase-0 closeout OPEN · T-0.5 gate green · schema↔code gap · B2C-excision reframe (ratified)

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only). R36 owns
> build-provenance (promotes at the gate). This recap owns the live ledger + root-causes + the
> ratified reframe + the resume pointer for THIS window only. Recap overrides memory on volatile state.

## 1. RESUME-HERE
- **State:** Phase-0 closeout OPEN. T-0.5's gate artifact is BUILT+committed+green; the api `npm run ci`
  it must sit green INSIDE is RED, for a reason that is now subsumed by the **B2C-excision reframe**
  (founder-ratified this window). Gate flip NOT done and is now sequenced BEHIND the reframe.
- **HEADs:** api `d3e39c7` (T-0.5 gate + stale-spec removal — advanced this window) · platform `801110b`
  (UNCHANGED; local DB migrated 14/14 = runtime state, not a commit) · tutor `efcda76` · infra `bae6b85` ·
  frontend `6ca2048` · vault `0111dc8` (pre-this-recap; this recap pushes next). Code repos LOCAL only.
- **Live state at close:** local Supabase `:54322` UP + MIGRATED (22 tables, confirmed via pg). litellm
  `:4000` / tutor `:3001` = carry from S-09, NOT re-verified this window (no service work done).
- **NEXT WINDOW — the VAULT RE-RATIFICATION (vault-first, deliberate):** read the ~6 definitional
  load-bearing files VERBATIM (Vision, Glossary, ADR-P001, ADR-P002, Scope-Map, System-Arch), THEN
  propose the re-ratification structure (likely a coordinated definitional-layer revision, NOT a single
  R37). Only AFTER the reframe lands does code/schema/contract excision become mechanical conformance,
  and only then can the Phase-0 four-item closeout resume (its api-ci-green dependency runs through the
  reframe). The four closeout items are RULED (see §3) — builds/descopes execute post-reframe.

## 2. DONE / committed this window
- **T-0.5 — contract-drift gate (FRESH) | edu-os-api `d3e39c7`.** Route-coverage symmetric set-difference
  gate: live Hono route table (`app.routes`) ≡ frozen `openapi.yaml` path keys, normalized
  (`:param`→`{param}`, trailing-slash, `ALL`/wildcard middleware filtered). Path-level (method/body drift
  = documented harden-phase tightening; zod already types bodies in-process). Dependency-free (no
  openapi-typescript present — the contract source is zod). Wired into the existing `npm run ci`
  (`typecheck && lint && test && build`); assert-gated (3/3 green BEFORE any tree mutation). Same commit
  removed the stale academy `docs/openapi.yaml` (3.0.3, 7 paths) → singular SSoT at root `./openapi.yaml`
  (3.1.0, 30 routes), zero references confirmed pre-removal. Gate verified green standalone AND inside
  `npm run ci` (the ci chain reached `test`, proving typecheck+lint passed on the new file).
- **Local Supabase migrated** (platform `npm run db:migrate` → migrate.ts, 14/14 clean) — a RUN, not a
  commit. The local instance had no schema applied; now 22 tables present.

## 3. THE REFRAME (founder-ratified vision decision — the headline) + the four closeout rulings

### MAP/B2C-Surface Excision & Institutional-Subject Reframe (RATIFIED)
Edu-OS is **B2G-primary + B2B** (schools now, colleges later); the **institution is the primary subject
and the tenant — not the student**. Full disposition (every previously-pending item now resolved):

| Concept | Ruling | Notes |
|---|---|---|
| Student SELF-onboarding | **VOID** | Student self-assessment = the forbidden profiling surface under the data-fiduciary posture. Onboarding applies only to institutions; "institution onboarding" itself is TOO-EARLY/deferred (no flow built). |
| Student-as-provisioned-user | **STAYS** | Institution-ROSTERED via 0014/0016 (provisioning ≠ onboarding). The void is self-onboarding ONLY — students still exist + use the tutor. |
| Student-completion certificate (B2C) | **VOID** | — |
| Governance/institutional certification (go-live gate) | **STAYS** | DISTINCT concept from student-cert; must not be swept up. |
| Enrollment + payment (B2C/Razorpay) | **VOID** technically now | HOW institutions procure = Stage-4 commercial question. Delete the B2C surface; do NOT invent institutional commerce in code. |
| Capstone | **STAYS, RE-GRAINED** (founder-specified) | → student-WORK-submission lane (project/assignment/homework/workshop/any artifact) + teacher verify/validate. `ai_use_disclosure` RETAINED as an academic-integrity governance artifact. |
| Persona model | **CORRECTED** | Persona-1 = institution-rostered student (NOT self-onboarding learner). MindFleet Academy = the B2C substrate the code came from. |

**Magnitude finding (why this is not an amendment):** the void concepts span **~27 vault definitional
files** (Vision, Glossary, all 9 SPECs, both ADRs incl. ADR-P001's data-fiduciary premise, all 4
Architecture, Data-Model, Contracts, Governance, all Build-Guides); persona model defined in 21 files.
This is a **partial RE-RATIFICATION of the product subject**, not an R34/R35-class amendment — it
rewrites the definitional layer (Vision, Glossary's canonical terms, ADR-P001's premise), which is
founder-authority and must be authored deliberately. **R37 was deliberately NOT authored this window**
(magnitude + founder-authority on vision-layer docs + the "under-baked design must not lock into the
SSoT" rule). Next window = the vault-first re-ratification pass.

**Net assessment:** the reframe is RISK-REDUCING, not just tidying — it removes the Razorpay/payment-PII
surface and the student-self-assessment surface (both DPDP liabilities), resolves 3+ pending dispositions
at once (commerce routes, onboarding-data home, the profiles gap), and is far cheaper now than after
Phase-1/2 build on the B2C surface. Caught at the cheapest possible moment.

### Phase-0 closeout — the four items (founder-ruled via "proceed", execute POST-reframe)
- **T-0.2 — DESCOPE.** Defer staging instantiation; parity proven (22/2/44 local↔hosted) + Branching-2.0
  runbook = the rescoped DOD. (Brain self-revised from build-now: a standing staging branch on the paid
  Pro project would need migration-maintenance through Phases 1–4 with nothing to promote.)
- **T-0.3 — DESCOPE factory + BUILD swap-test.** The LiteLLM seam + invariant #15 already IS the
  multi-provider factory; the swap-test is the real evidence artifact. *Swap-test pending.*
- **T-0.4 — DESCOPE secrets-manager → T-5.1 + BUILD config-assertion.** Render env-vars = the
  synthetic-demo secrets surface; manager seam documented (config swap, not rebuild). The static
  no-`user_metadata`-fallback-in-config-resolution assertion is the Phase-0 remainder. *Assertion
  pending.* (The api `rls.ts` fallback CODE removal stays T-1.4/M3 — confirmed still live.)
- **T-0.5 — gate BUILT + committed (`d3e39c7`)**, but CLOSEOUT-reconciliation pending api-ci-green
  (blocked behind the reframe). The frozen `openapi.yaml` will be RE-FROZEN leaner post-excision; the
  drift-gate then enforces excision honesty (routes/spec can't diverge during the cut).

## 4. Findings & root-cause chain (R36 Tier-1 candidates)
- **api full-ci is RED — schema↔code identity-model gap.** `integration.test.ts` throws in
  `beforeAll`/`afterAll` on `relation "student_profile" does not exist`. NOT a name typo (consistent
  across ProfileRepository ×7, EnrollmentRepository ×5, enrollments.ts ×1, integration.test.ts ×3 = 16
  refs) and NOT migration-absence (migrating 14/14 did not fix it). Truth: the certified schema has NO
  `student_profile`/`student_profiles`; the canonical table is `public.profiles` (0009) with a
  **stronger identity model** — `id uuid PK REFERENCES users(id)` (one-profile-per-user structural),
  RLS `id = current_user_id()`, thin 5-col (id, tenant_id, first_name, last_name, updated_at). The
  absorbed academy code assumes a looser `user_id` + `(tenant_id, user_id)` model and writes 4 columns
  the table lacks (user_id, email, onboarding_completed, onboarding_data). **This gap IS the B2C/B2G
  fault line** → resolved BY the reframe (the onboarding-data-home question is moot: onboarding-data is
  void; the thin schema was right). A bare rename would have traded the crash for a runtime
  `column "user_id" does not exist` — the column-level check stopped that.
- **dotenv "vestauth / auth for agents" tip = BENIGN.** Investigated as a potential supply-chain
  credential-path shim. Verified genuine motdotla/dotenv 17.4.2, real npm registry tarball, funding
  `dotenvx.com`; the vestauth string is dotenv's rotating promo-tip banner (CHANGELOG/main.js only, not
  our code). No `.env.local`, both repos' `.env` → identical `127.0.0.1:54322`. Cleared, no action.
- **`devops/contract-tests/` stubs quarantined.** Two pre-existing `.spec.ts` stubs are INERT (wrong dir
  `devops/`, wrong ext `.spec.ts`, named in no config → excluded from the `tests/**/*.test.ts` vitest
  glob). The `tenant-isolation.spec.ts` stub encodes a WRONG model (`quintuple_command_ro` "bypasses RLS"
  for cross-tenant views via a "Hypothetical" route) that CONTRADICTS ADR-P001 (aggregate-only,
  base-table-denied) → dispositioned for rebuild-to-vault or removal in the T-0.6 assertion lane. The
  `apparatus-leakage.spec.ts` intent (correct_option/canonical_answer must never serialize) is sound,
  preserved. No false-green in the current ci (they don't run).
- **local Supabase was unmigrated;** migrate.ts confirmed DROP-and-rebuild (`DROP SCHEMA public CASCADE`),
  `DATABASE_URL`-targeted, local-SSL-correct, S-08-hardened grant posture (minimal schema grants; table
  grants migration-defined). Destructive-to-LOCAL-only by design — iron rule: never against hosted.

## 5. CARRY / open threads
- **Reframe → vault re-ratification (next window, vault-first).** R33/R28 disposition deltas land THERE.
- **NEW dependency priced:** the Phase-0 GATE FLIP now depends on the reframe's api-affecting
  reconciliation — api `npm run ci` cannot go green until code/schema/contract agree post-excision.
- **Four closeout items** ruled (§3) — swap-test (T-0.3), config-assertion (T-0.4) still to BUILD;
  descopes (T-0.2, T-0.3-factory, T-0.4-secrets-manager) to RECORD at the gate; T-0.5 re-freeze post-cut.
- **ECC/HS256 auth divergence → T-1.4** (carry from S-09, reaffirmed). `integration.test` mints HS256
  with `SUPABASE_JWT_SECRET` = the same legacy-verifier caveat as the hosted 5a result.
- **`import app` side-effects → T-1.4 input:** importing the api app eager-connects ioredis (Redis-down
  noise) and rotates an ephemeral JWT key at module load — exactly the fallback the T-1.4 removal targets.
- dotenv tip-banner = cosmetic CI-log noise; pin `DOTENV_CONFIG_QUIET` later (hygiene, not security).
- S-09 carries still open: dead `MOCK_RETRIEVAL` switch; api-as-postgres-owner (RLS-bypass-by-ownership →
  least-privilege app role, T-1.4); health.sh pending-vs-broken classification; academy naming residue
  (the `student_profile` naming is itself academy residue — partly subsumed by the reframe).

## 6. Patterns & operating lessons (R36 Tier-2 candidates)
- **Green-inside-the-pipeline ≠ green-standalone.** The gate passed alone; the full `npm run ci` I
  insisted on is what surfaced the api RED. Reconcile a "done" against the full pipeline, not the artifact.
- **Check schema COLUMNS, not just the table-name string.** A bare `student_profile`→`profiles` rename
  would have compiled then failed at runtime on a missing column. The column read was load-bearing.
- **Introspect the live migrated schema for ground truth** (`to_regclass`, `information_schema`) — don't
  conclude "schema defect" vs "code defect" off a two-file grep.
- **psql absent → query via the repo's own `pg` driver.** Don't assume a CLI tool is installed.
- **Decompose a "void X" instruction.** Self-onboarding (void) vs student-as-user (stays); student-cert
  (void) vs governance-cert (stays); B2C-enrollment (void) vs institutional-procurement (Stage-4); capstone
  (re-grain, not void). Bald "void" sweeps up load-bearing concepts.
- **Read the index/refs BEFORE authoring a supersedes-graph.** The blast-radius read revealed R37 was a
  27-file re-ratification, not an amendment — preventing a self-contradicting SSoT.
- **Don't author a vision-layer re-ratification at session-tail.** Magnitude + founder-authority + the
  "under-baked design must not lock into the SSoT" rule = its own deliberate window.

## 7. R33 / R36 / next-window plan
- **R33:** NO row flips (cadence held — Phase-0 rows flip together at the gate). NO S-10 changelog append
  this window: the reframe rewrites R33/R28's disposition picture, so a partial S-10 note would be
  immediately superseded — the disposition deltas + changelog land together in the re-ratification window
  (register honesty beats tidiness).
- **R36:** Tier-1 entries captured in THIS recap (§4); NO vault write this window (gate-driven). Promotes
  with the Phase-0 segment at the gate.
- **Memory:** promoted #22 — the MAP/B2C-excision reframe (supersedes #1's Persona-1-substrate framing).
- **Next window:** the vault re-ratification pass (vault-first). Read the ~6 definitional files verbatim →
  propose structure → founder reads the subject-level rewrites → Brain executes the cascade. THEN the
  Phase-0 closeout resumes (excision conformance + the two pending builds + the descope records + gate flip).
