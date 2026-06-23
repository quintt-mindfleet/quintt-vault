---
title: "Session Recap — S-07 — Phase-0: T-0.6 step 1 (audit-write seam + grants) + step 2a (orchestrator/CI gate)"
type: session-recap
session_id: S-07
status: locked
version: v1.0
last_updated: 2026-06-24
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: none
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"   # R33 — the plan (untouched this window)
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"          # R36 — provenance (promotes at the Phase-0 gate)
  - "[[Edu-OS-Audit-Observability-and-Risk-Governance-v0.1]]"  # R27 — canonical audit ledger
  - "[[Session-Recap-S-06]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-S-07.md
tags: [session-recap, edu-os, stage-3, phase-0, t-0.6, audit-seam, security-definer, ci-orchestrator, grants, false-green]
heads: { platform: 98d0884, api: 89d6d49, tutor: 9844c21, infra: ac8cb04, vault: a79794a, frontend: 6ca2048 }
---

# S-07 — Phase-0 / T-0.6 step 1 + step 2a

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only). R36 owns
> build-provenance (promotes at the gate). This recap owns the live ledger + root-causes +
> decisions + resume pointer for THIS window only.

## 1. RESUME-HERE
- **State:** Phase-0 / T-0.6 ~40% (step 1 done, step 2a done). Plan mode. Clean close at the
  orchestrator-foundation seam — chosen to bank root-causes before greenfield deploy work (2b).
- **HEADs:** platform `98d0884` (eaac9b5 step1 -> 98d0884 typecheck fix) · api `89d6d49` (untouched) ·
  tutor `9844c21` (untouched) · infra `ac8cb04` (orchestrator foundation) · vault `a79794a`
  (pre-this-recap-push) · frontend `6ca2048` (genesis). Code repos LOCAL only, no remotes.
- **NEXT (T-0.6 close, ordered):**
  - **2b** — deploy/health/rollback scaffolds in `edu-os-infra/orch/`. Phase-0-scoped to local/dry-run
    (build+tag, per-service health probe, rollback proven both directions) behind a `--live` flag
    that step 5 flips. Resolve the health-path question here (3 surfaces; see §4).
  - **3 (HEAVIEST)** — RLS-causal isolation rebuild (positive/negative pair: A-client reads its chunk
    -> exactly 1 row; B-client -> exactly 0 rows + error null) + the authenticated/anon read-grant
    model across governed tables + the 3 armed-pending compliance assertions (consent-gates,
    no-behavioural-inference, aggregate-only). CARRIES the api force-rebuild-schema/rebuild-schema
    dev-script-not-in-deploy-path check.
  - **4** — tutor RAGAS gate authored harness-wired + ARMED-PENDING (NOT a live >=0.90 against mock
    retrieval; real retrieval is T-2.7).
  - **5 (GATE-CLOSER)** — hosted ap-south-1 run; RLS + integration MUST pass (Option-A close).
- **Phase-0 gate:** NOT closed. Closes when full orchestrator green + hosted pass. At that gate, ONE
  VAULT packet flips all Phase-0 rows (T-0.0..T-0.6) to done and promotes the R36 Phase-0 segment.

## 2. Completed-action ledger (R33 rows flip at the gate, not here)
| Task/step | Done | Commit |
|---|---|---|
| T-0.6 step1 — audit-write seam | `append_audit_log()` SECURITY DEFINER (0013) -> single controlled chokepoint into C4 ledger; function EXECUTE -> service_role only (NOT a table grant); search_path pinned | platform `eaac9b5` |
| T-0.6 step1 — provisioning grants | 0014: narrow service_role SELECT/INSERT/UPDATE (no DELETE) on tenants+users; corrects 0012's false "Supabase defaults cover these" claim | platform `eaac9b5` |
| T-0.6 step1 — test re-found | immutability subtest GREEN (write via rpc; raw UPDATE/DELETE rejected by grant-layer + 0005 trigger); tenants/users setup-asserts; teardown best-effort; isolation subtest quarantined armed-pending -> step3 | platform `eaac9b5` |
| T-0.6 step1 — typecheck fix | `subT.skip(name,fn)` -> `subT.test(name,{skip:reason},fn)` (node:test skip() takes 0 args; TS2554); `npm run ci` restored EXIT 0 | platform `98d0884` |
| T-0.6 step2a — orchestrator + CI gate | `edu-os-infra/orch/` (lib.sh/ci.sh/state.phase-0.json/README) + minimal infra package.json; manifest-driven gate; self-run proven (platform all-PASS, api/tutor test-armed-pending, zero regression); .DS_Store sweep + gitignore | infra `ac8cb04` |

## 3. Bugs/defects cleared — root-cause (promote to R36 Tier-1 at gate)
1. **Self-caused false-green (the session's central lesson).** `eaac9b5` gated on `npm test` (tsx loose
   transpile, ran fine) instead of `npm run ci` (strict tsc). One defective gate produced TWO escaped
   defects: a TS2554 typecheck error (the `subT.skip` 2-arg form) AND the false-green itself. Root:
   subset-gate. FIX + STANDING RULE: every test-touching commit gates on the repo's own composite `ci`
   script, never on `npm test` in isolation. (98d0884.)
2. **"Zero data-table grants" is incoherent.** RLS *filters*, it never *grants*; service_role bypasses
   RLS but still needs table GRANTs on CUSTOM tables. 0012's comment ("Supabase defaults cover
   tenants/users") was false — they 42501 on a from-zero reset. Surfaced only because the new
   setup-assert stopped swallowing the error. CORRECT POSTURE: minimal documented per-table service_role
   grants for the real write footprint + SECURITY DEFINER chokepoints where ledger integrity needs
   single-point writes. No broad/wildcard/standing-DELETE grants.
3. **False-green class (general, routed to step 3).** Under minimal grants, "permission denied" (missing
   grant) and "RLS/trigger enforced" produce the SAME observable: the operation fails. So any
   "operation fails" assertion can pass for the WRONG reason. The chunks tenant-isolation subtest very
   likely passes via a missing authenticated grant, not via RLS. Step 3 replaces it with an RLS-CAUSAL
   positive/negative pair.
4. **lib.sh `earlypass()` bash syntax (missing space before `{`).** Caught by the self-run gate BEFORE
   commit — the gate working on its own code. No residue; never reached `ac8cb04`.

## 4. Anomalies & drifts surfaced (-> disposition-reconciliation at the Phase-0 gate)
- **api audit schema-fork.** Rogue `audit_logs` (plural) created only by api dev-scripts (schema.sql,
  rebuild-schema.ts, force-rebuild-schema.ts; ungoverned; in NO migration) vs governed `audit_log`
  (singular, 0005, RLS+trigger, R27 canonical-pending). api `AuditRepository.ts` INSERTs into the rogue
  plural table -> the relay's audit trail is NOT landing in the governed C4 ledger today. This is the
  known pre-M6 as-built state; **M6/T-2.5 WIRE already owns the fix** (point api audit-write at
  append_audit_log/governed table; retire the rogue table + the 3 dev-scripts + the committed
  `.js`/`.d.ts`/`.js.map` build artifacts in api/scripts/). No vault amendment — R27 is complete.
- **api test red = T-0.1 drift residue**, NOT the jwt item S-06 predicted. `integration.test.ts:66`
  teardown references `student_profile` (orphan table removed at T-0.1) -> api integration suite not
  reconciled to the post-drift schema. Manifest tags it armed-pending(T-0.1).
- **tutor test red = T-1.4 jwt x4 + T-2.7 grounding x2** (confirmed-known; e.g. expired-token expects
  401 got 403). Manifest tags it armed-pending(T-1.4+T-2.7).
- **api 40-eslint/T-5.1 likely STALE.** Actual `lint EXIT 0` this window. Reconcile the count at the
  gate; do NOT carry an api-lint armed-pending.
- **Health-path: 3 distinct surfaces.** proxy `/health/liveliness` (compose, correct), tutor app
  `/v1/health` (tutor.controller.ts:34), api app `/health` (app.ts:54). tutor's INTERNAL
  `litellm.provider.healthCheck()` hits proxy `/health` not `/liveliness` — a SEMANTIC LiteLLM choice
  (`/health` checks all models; `/liveliness` is a liveness ping), not an assumed bug. Resolve per-service
  in 2b before health.sh is authored.
- **tutor `M academy-tutor-postman-collection.json`** persistent tracked-dirty + academy-naming residue
  -> tutor lane (matters: orchestrator clean-tree pre-flight needs a clean baseline).
- **.DS_Store in infra `.git/objects`** (committed git internals) — gitignore added + stray sweep OUTSIDE
  .git; the in-.git copies are a separate cleanup (cannot casually rm from .git internals).
- **platform `npm ci` ERESOLVE** peer-dep conflict -> T-5.x dep-hygiene. Orchestrator default skips
  install; `--install` uses `npm install`. Lockfile-commit policy (and infra's current
  package-lock.json gitignore, harmless for a no-deps repo) decided then, per-repo.

## 5. Decisions & ratifications (this window)
- **Audit-write seam = `append_audit_log()` SECURITY DEFINER (0013).** Single controlled chokepoint into
  the C4 immutable ledger. Function EXECUTE -> service_role only (a FUNCTION grant, categorically
  distinct from a data-table grant; chunks/0012 remains the lone TABLE-grant write-exception).
  search_path pinned (SECURITY DEFINER hardening). It is the **M6-EXTEND target**: at T-2.5 this exact
  function body gains the R27 hash-chain (seq_id/hash_prev/hash_self/anchor_ref), caller-compatible,
  no rebuild; api AuditRepository WIREs here.
- **Access-model correction (DURABLE — memory-promotion candidate).** The DB posture is *minimal
  documented per-table service_role grants + SECURITY DEFINER chokepoints*, NOT "zero data-table
  grants." Overturns a stated architectural belief; corrects the 0012 comment via 0014. Load-bearing
  B2G/DPDP DD evidence (a cleaner, more defensible story than "zero grants").
- **Gate-on-`ci`-not-`test` (STANDING RULE / lessons-register).** Every test-touching commit gates on the
  repo's composite `ci` script; a subset-gate manufactures false-green.
- **CI = local runner (RATIFIED).** Makefile/ci.sh running the real build->test-gate->deploy->health->
  rollback sequence; hosted-CI-wrappable later (same scripts, config switch, no rewrite).
- **Orchestrator topology = single parametrized runner in infra** dispatching to each repo's own `ci`
  script (extend the W1 scaffold, don't normalize). Step-2 split: 2a foundation+gate (done), 2b
  deploy/health/rollback (next).
- **Step-2 scoping = apparatus + local/dry-run now; live hosted deploy deferred to step 5** (the
  gate-closer). deploy/health/rollback Phase-0-scoped behind a `--live` flag.
- **Expected-state manifest is the gate's conscience.** Every cell traces to a captured exit code, not
  hand-assertion. green+fail=REGRESSION (gate fails); armed-pending+fail=expected; armed-pending+pass=
  stale-manifest warn.

## 6. Open threads (live, unresolved)
- Step-3 read-grant model: which governed tables get authenticated/anon SELECT, and the exact RLS-causal
  proof shape.
- The 3 armed-pending compliance assertions (consent-gates, no-behavioural-inference, aggregate-only) —
  surfaces partly land in later phases; authored armed-pending at step 3.
- RAGAS posture at step 4 = harness-wired + armed-pending (resolved-in-principle; execute at step 4).

## 7. R33
No row flips. T-0.6 already in-progress as of v1.6 (S-06). Phase-0 rows flip together at the gate
(full orchestrator green + hosted ap-south-1 pass), one VAULT packet alongside the R36 Phase-0 segment.
