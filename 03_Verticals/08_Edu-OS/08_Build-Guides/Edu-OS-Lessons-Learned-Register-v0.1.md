---
title: "Edu OS — Lessons-Learned Register"
type: vertical-kb
status: living
version: v0.17
last_updated: 2026-06-29
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
ref_id: R36
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"   # R33 — the plan
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
---

# Edu OS — Lessons-Learned Register (R36)

> Living, append-only build-provenance log for Stage 3. Captures what was learned while
> codifying each planned task — reworks, errors, root causes, and how they were resolved —
> plus cross-cutting method lessons not tied to a single task.
>
> **Cadence:** appended after each completed task, manually (no automation). R33 owns the
> plan/status; this owns the *why it was hard and how we fixed it*. Two tiers:
> **Tier 1** = task-bound provenance (one block per committed Task ID).
> **Tier 2** = method lessons (surface-level, not task-bound — running list).

---

## Tier 1 — Task provenance

> Template per task: **Task ID** · What was built · Bug/error hit · Root cause · Fix ·
> Pattern/lesson · Decision/disposition · Commit.

### T-0.3 — De-leak tutor LLM seam (partial; minimal scope)
- **What was built:** Tutor LLM seam made provider-agnostic — response `model` field sourced
  from config not literal; mock fallback gated behind `LLM_ALLOW_MOCK` (loud-throw otherwise);
  silent Claude/Sonnet provider default removed (throws if `LITELLM_DEFAULT_MODEL` unset).
- **Bug/error hit:** (1) response reported `claude-3-haiku` while code actually ran
  `claude-3-5-sonnet` — a false provenance field. (2) provider returned a canned mock string
  (with a fake `[Source 1]` that passed the citation regex) on `fetch failed`.
- **Root cause:** (1) hardcoded literals on the `TutorTurnResponse` object, decoupled from the
  model the provider actually used. (2) silent mock fallback designed as a dev convenience,
  indistinguishable from a real grounded answer.
- **Fix:** model field single-sourced from `LITELLM_DEFAULT_MODEL`; mock path gated + loud;
  default de-vendored with a loud guard.
- **Pattern/lesson:** a "model literal at a call site" was actually a *provenance field*, not a
  selector — caught only by reading verbatim bytes, not the grep summary. False-green mock is the
  twin of the RLS silent-skip.
- **Decision/disposition:** KEEP+de-leak (seam already existed). Option A (config-sourced field);
  Option B (generate() returns the model actually run) deferred to R34/R35 role-rework.
- **Commit:** `aa3a12a` (edu-os-tutor)

### T-0.4 — Tutor LLM seam env scaffold (partial)
- **What was built:** `.env` + `.env.example` for the tutor seam; verified model ID
  `mistral.mistral-large-3-675b-instruct` (ON_DEMAND, ap-south-1, residency-clean); proxy-target
  config; `LLM_ALLOW_MOCK=true` as the explicit visible stopgap until the in-region proxy exists.
- **Bug/error hit:** verify-guard fired DANGER on its own documentation comment containing the
  string `AWS_BEARER_TOKEN_BEDROCK`.
- **Root cause:** guard matched a credential *variable name*, not a credential *value*.
- **Fix:** guard rewritten to match value shapes (`AKIA`/`ASIA`/`bedrock-api-key-`/base64-after-=),
  not names.
- **Pattern/lesson:** a scanner that flags its own comment gets muted — and a muted scanner misses
  the real leak. Guards must match values, not names. AWS key belongs on the proxy box, never in
  the tutor repo (tutor calls a LiteLLM proxy, not Bedrock directly).
- **Decision/disposition:** proxy-location fork ruled (a) in-region LiteLLM proxy box;
  env points at proxy target, mock-on stopgap (Option 1). OUTSTANDING vs R33 row: secrets-manager,
  MOCK forced off.
- **Commit:** `ac0ede0` (edu-os-tutor)

### Sovereignty-breach closure (S-01/S-02 queue item 1)
- **What was built:** `@academy/contracts` dead git-dep removed; academy-origin remotes cut;
  packages renamed `academy-*` → `edu-os-*` across 3 repos.
- **Root cause:** clones carried academy GitHub remotes + a `#main` git-dep — a sovereignty
  breach and non-reproducible pin (B2G-DD flag).
- **Fix:** remotes cut, dep vendored/removed, packages renamed, AGENTS.md provenance updated.
- **Pattern/lesson:** genesis-from-clone carries the parent's remotes silently; sovereignty must
  be actively cut, not assumed. Residual `academy_*` *table names* in live schema left as a
  separate DD-optics register gap (not sovereignty).
- **Commit:** api `a4e68f2` · tutor `352c79e` · platform `0527f55`

### T-0.5 — Contract drift sweep (tutor tests → frozen /v1/tutor/turn)
- **What was built:** `controller.test` + `e2e` harness re-aligned to the frozen OpenAPI contract.
- **Bug/error hit:** tests targeted a dead path `/api/tutor/query`; controller.test mounted its
  router at `/api` (server uses `/v1`); request body omitted required `tenant_id`/`session_id`;
  `style_mode` enum sent invalid `quiz`; e2e was `console.log`-only with a silent `process.exit(0)`.
- **Root cause:** the test corpus predated both the T-0.5 freeze and the `answer/abstain/error`
  decision-enum rename; never swept through tests.
- **Fix:** contract-anchored rewrite; e2e upgraded to assert-and-fail; removed default-JWT-secret
  fallback in the harness (throws if unset). Zero production code changed.
- **Pattern/lesson:** the R33 line-122 "BROKEN" flag was a *stale-test artifact* — **the freeze
  held**. Verbatim read caught the wrong-mount + missing-`tenant_id` that summaries hid.
- **Decision/disposition:** test-side only; T-0.5 stays `in-progress` (CI-arming needs T-0.6).
- **Commit:** `65e4f05`, `11c25a6` (edu-os-tutor)

### T-0.5 (cont.) — Audit + escalation tests re-aligned to interfaces
- **What was built:** `audit.service.test` + `escalation.service.test` driven via env-mocked config
  seam, payloads re-aligned to real `AuditPayload`/`EscalationPayload` types.
- **Bug/error hit:** tests passed a constructor URL arg the services don't accept (endpoints are
  `env.ACADEMY_API_URL`-sourced); used stale `decision` enum (`RESPOND/ABSTAIN`) and non-existent
  payload fields (`queryHash`, `originalQuery`).
- **Root cause:** services are single-config-sourced (correct); tests predated the interface defs.
- **Fix:** `vi.mock` the config seam, drop dead arg, re-align payloads/enums; assert behaviour +
  governance marker (`/G2 hard-stop/i`) not brittle strings. Zero production change.
- **Pattern/lesson:** one enum-rename pattern, not N bugs. Adding an injectable URL arg was
  REJECTED — it would reintroduce a second config surface (the anti-pattern T-0.3 removed).
- **Decision/disposition:** test-side; `env.ACADEMY_API_URL` sovereignty-naming residue flagged
  (B2G-DD optics; env-rename is its own cross-repo task).
- **Commit:** `5dd8688` (edu-os-tutor)

### T-0.2 Half-2 — Hosted ap-south-1 parity + pgvector schema fix
- **What was built:** managed Supabase (Pro, ap-south-1/Mumbai) provisioned; from-zero migrate
  run hosted; parity asserted **22 base tables / 2 views / 44 RLS policies** — identical to local.
- **Bug/error hit:** migration failed at `0005` on hosted with `type "public.vector" does not exist`.
- **Root cause:** **local Supabase CLI installs extensions into `public`; managed Supabase installs
  into the `extensions` schema.** `0001` created the extension unqualified and `0005` referenced
  `public.vector` — worked only on the CLI's non-standard layout; broke on every correct managed PG.
- **Fix:** `0001` → `CREATE SCHEMA IF NOT EXISTS extensions; CREATE EXTENSION ... WITH SCHEMA
  extensions; SET search_path = public, extensions;`; `0005` → `extensions.vector(768)`. Verified
  from-zero on BOTH local (9/9) and hosted (9/9, 22/2/44).
- **Pattern/lesson:** the early hosted smoke-test caught a **production-breaking SSoT migration bug**
  that local parity masked — direct vindication of "prove migrations on managed infra before trusting
  them." `rejectUnauthorized:false` in migrate.ts noted as a dev stopgap → T-5.1 hardening.
- **Decision/disposition:** SSoT migration corrected in-repo (not a DB workaround). Managed Supabase
  = dev/staging substrate; prod-substrate deferred to a register item (carries §69A-block evidence).
- **Commit:** `b571d08` (edu-os-platform)

---

### T-0.3 (live) — LiteLLM/Mantle proxy stood up; tutor seam proven end-to-end
- **What was built:** edu-os-infra greenfield proxy apparatus (docker-compose + LiteLLM config + smoke-test), routed to AWS Bedrock **Mantle** (OpenAI-compatible, ap-south-1), tutor `.env` flipped `LLM_ALLOW_MOCK=false`. Live two-ended proof: tutor `/v1/tutor/turn` → LiteLLMProvider → proxy → Mantle → Mistral Large 3, mock off, JWT-authed, role-aliased (`tutor-default`); proxy log shows `POST /v1/chat/completions 200 OK`.
- **Bug/error hit (chain):** (1) `bedrock/` runtime provider 429'd "too many tokens per day"; (2) container stuck `health: starting` forever; (3) regenerating tutor `.env` reset `LITELLM_API_KEY`→`sk-mock-key` and rotated RSA keys; (4) JWT not in `.env` (written to Postman collection); (5) turn returned `G2 AUDIT_FAIL` after a successful LLM call.
- **Root cause:** (1) **Mantle and `bedrock-runtime` are distinct entitlement planes** — Service Quotas (0/not-adjustable) governs runtime; the models were entitled on Mantle. (2) LiteLLM slim image has **no `curl`**; healthcheck `curl` always failed though the app served fine. (3) `generate-test-env.ts` rewrites `.env` + rotates keys every run. (4) generator persists token to Postman JSON, not `.env`. (5) audit sink (`EDU_OS_API_URL`/api `:3000`) not running — G2 hard-stop fired **after** the LLM call (governance-by-design, correct).
- **Fix:** config `bedrock/`→`bedrock_mantle/` + `api_base: https://bedrock-mantle.ap-south-1.api.aws/v1` + bearer via `BEDROCK_MANTLE_API_KEY` (`12d8bc8`); healthcheck `curl`→`python -c urllib.request`; key-sync discipline (`LITELLM_MASTER_KEY`→tutor `LITELLM_API_KEY`, MATCH-verified); JWT extracted from Postman collection.
- **Pattern/lesson:** **a 429 that names a quota is proof the call reached the provider — read the error, don't assume a wall.** Verify the endpoint *plane* before the model. Healthchecks must match the image's actual tooling. G2 firing on an absent audit sink is the seam working as designed.
- **Decision/disposition:** T-0.3 LLM-seam **GREEN** (scoped to the seam; multi-provider factory + swap-test remain per the row's full def, gated with T-0.6). Dev model = Mistral Large 3 via Mantle (`tutor-default`), Qwen3-32B (`tutor-reasoning`); recap-tier picks, not certified prod model. Embeddings-through-LiteLLM flagged → R34/R35.
- **Commit:** infra `356e15a`, `12d8bc8` · tutor env-only (no commit)

### T-0.4 — Embedding endpoint externalized (platform upsert.ts)
- **What was built:** hardcoded `https://api.nomic.ai/v1/embedding/text` → `${NOMIC_BASE_URL}/v1/embedding/text`; explicit `EMBED_PROVIDER` (`nomic`|`ollama`) selector replacing the implicit key-presence gate; `NOMIC_EMBED_MODEL`/`OLLAMA_EMBED_MODEL` externalized; per-branch loud-throw on Nomic config.
- **Bug/error hit:** the implicit `if (NOMIC_API_KEY)` gate — `NOMIC_API_KEY || ''` was secretly the provider *selector*; a naive "loud-throw the key" would have dead-coded the Ollama branch.
- **Root cause:** key-presence used as a control-flow switch; two endpoints carried hardcoded URLs/models.
- **Fix:** explicit provider selector; loud-throw scoped *inside* the selected branch; Ollama branch preserved as explicit option (Ollama removed from machine — `nomic` is the live path).
- **Pattern/lesson:** loud-throw ≠ "require every var" — it means "never silently fall back to a wrong default." For a two-branch file, require the *selected* branch's config, not all of it.
- **Decision/disposition:** corpus-time embedding = Tier-B (permissible); this is config hygiene, not the embedding-seam governance (R34/R35). Platform has **no `.env.example`** — flagged. Scope held: Supabase/tenant/scope defaults untouched.
- **Commit:** `4f91945` (edu-os-platform)

### Env recovery — OrbStack / local Supabase sovereign re-provisioning
- **What was built:** local stack renamed `academy-platform`→`edu-os-platform` (`config.toml` `project_id`, `1d2cbf7`); stray `supabase/` state dir removed from edu-os-infra (`f9d2c5d` .gitignore guard); local DB re-provisioned + migrations `0001–0011` replayed clean.
- **Bug/error hit:** port `54322` allocated (old `academy-platform` stack still up); after rename, Supabase auto-named the stack `edu-os-infra` because it had been started from the infra dir (no `config.toml` there → CLI defaults to folder name).
- **Root cause:** `project_id` is the local-stack identity; renaming creates a *new* stack and orphans the old one. Supabase was once started from the wrong repo.
- **Fix:** `supabase stop --project-id academy-platform`; start from edu-os-platform (the config owner); remove stray infra `supabase/`.
- **Pattern/lesson:** start Supabase only from the repo that owns `config.toml`; renaming `project_id` orphans the running stack — re-provision deliberately, never assume the rename migrates state.
- **Decision/disposition:** local stack now `edu-os-platform`, sovereign-named, no `academy-*` residue. `db reset` rebuilds synthetic data; no loss.
- **Commit:** `1d2cbf7`, `f9d2c5d` (edu-os-platform / edu-os-infra)


### T-0.6 — CI test-gate substrate + first compliance grant (W1a–W1d + W2 lead; PARTIAL — orchestrator/RAGAS pending)
- **What was built:** Per-repo `typecheck`+`ci` scripts (platform/api/tutor); uniform strict-compile (tsc=0 all three); Option-A DB-availability gating on the two DB-dependent governance suites (platform RLS, api integration) — skip-LOUD when no DB / run when present, gate-flip proven both directions; conditional SSL in api `db.ts` aligned to platform; RLS-test JWT secret fixed (`key`→`token`); migration `0012` granting `service_role` SELECT/INSERT/UPDATE on `public.chunks` (corpus ingestion path) — the schema's one documented table-grant exception.
- **Bug/error hit:** (1) `npm run ci` appeared to exit 0 while tests threw — false-green alarm. (2) api integration skipped the same 20 tests whether DB up or down. (3) RLS test 42501 on `chunks`; after the grant, residual 42501 on `audit_log` + a 23503 chunks FK violation. (4) optional zod env keys set to `''` failed `.min(1)/.url()`.
- **Root cause:** (1) `echo "$?"` ran *after* a pipe → captured `sed`'s exit, not the command's (instrumentation artifact, not a gate bug). (2) api `db.ts` had *unconditional* SSL → local Postgres (no SSL) → probe always-false → describes always skipped. (3) schema deliberately grants no data-table access (RLS-governed); `chunks` write is a real production path (`upsert.ts`), `audit_log` write in the test is scaffolding, and the FK violation traces to an unasserted `tenants` setup upsert. (4) `.optional()` accepts `undefined`, not `''` — empty is "present but invalid."
- **Fix:** (1) capture `$?` before piping; no `set -e` in commit-only packets. (2) conditional SSL `isLocal ? false : {rejectUnauthorized:false}` (matches platform). (3) narrow migration `0012` (chunks only, no DELETE, no audit_log); audit_log + tenants deferred as test-path/investigation. (4) optional-blank keys commented (absent), documented in `.env.example`.
- **Pattern/lesson:** (i) a CI gate's exit code is its entire contract — verify it with clean instrumentation before trusting OR distrusting it. (ii) **Postgres's 42501 grant-hint is "a way to silence the error," not "the correct governance posture"** — granting the suggested privilege on an immutability/audit table would have widened the schema to satisfy a test. Read the production path; grant only what production needs; refuse test-convenience widening (DELETE-on-chunks, INSERT-on-audit_log both rejected). (iii) Option-A loud-skip: a skipped governance test is gate-incomplete, never green; silent-skip on tenant-isolation is the worst false-green — deliberately overrides AGENTS.md's silent-skip default.
- **Decision/disposition:** T-0.6 CI substrate + first grant = PARTIAL. Remaining for DONE: per-repo orchestrator (build→test-gate→deploy→health→rollback), 3 armed-pending compliance assertions, RAGAS ≥0.90 (tutor), hosted ap-south-1 run. Migration posture: `0012` is the ONE table-grant exception; further grants need their own migration + rationale.
- **Commit:** platform `5451f5c`·`802840f`·`71815f2` · tutor `0bdb3da`·`35da1de`·`ceb6a58`·`9844c21` · api `d209cda`·`e294e10`·`6d0333f`·`89d6d49`


### T-0.6 — step1 audit-write seam + provisioning grants + step2a orchestrator foundation (S-07)
- **What was built:** `append_audit_log()` SECURITY DEFINER (0013) — single controlled chokepoint into C4 immutable ledger; function EXECUTE -> service_role only (FUNCTION grant, distinct from table grant); search_path pinned. 0014: narrow service_role SELECT/INSERT/UPDATE (no DELETE) on tenants+users; corrects 0012's false "Supabase defaults cover these" claim. immutability subtest GREEN (write via rpc; raw UPDATE/DELETE rejected by grant-layer + 0005 trigger). `edu-os-infra/orch/` (lib.sh/ci.sh/state.phase-0.json/README) + minimal infra package.json; manifest-driven CI gate; self-run proven (platform all-PASS, api/tutor test-armed-pending, zero regression).
- **Bug/error hit:** (1) self-caused false-green — `eaac9b5` gated on `npm test` (tsx loose) instead of `npm run ci` (strict tsc) → escaped TS2554 (`subT.skip` 2-arg form, node:test skip() takes 0 args). (2) "zero data-table grants" is incoherent: RLS filters, never grants — service_role bypasses RLS but needs table GRANTs on custom tables. 0012 comment false — tenants/users 42501 from-zero. (3) false-green class: under minimal grants, "permission denied" and "RLS enforced" produce same observable. (4) `lib.sh earlypass()` bash syntax (missing space before `{`) caught pre-commit.
- **Root cause:** (1) subset-gate instead of composite `ci` script. (2) architectural assumption "Supabase defaults cover service_role" was unverified on a from-zero reset. (3) any "operation fails" assertion can pass for wrong reason when both missing-grant and RLS-deny produce 42501.
- **Fix:** (1) standing rule: every test-touching commit gates on repo's composite `ci` script. (2) 0014 narrow per-table service_role grants; 0013 SECURITY DEFINER chokepoints for ledger integrity. (3) flagged for step-3 RLS-causal positive/negative pair replacement. (4) caught pre-commit.
- **Pattern/lesson:** (i) subset-gate manufactures false-green — gate on `ci`, never on `test` in isolation. (ii) access-model correction: minimal documented per-table service_role grants + SECURITY DEFINER chokepoints, NOT "zero data-table grants." (iii) assert-gate earns its cost: caught TS2554 + bash syntax pre-commit.
- **Decision/disposition:** audit-write seam = append_audit_log() SECURITY DEFINER (0013). M6-EXTEND target: same function body gains hash-chain at T-2.5, caller-compatible. Access-model correction overturns stated architectural belief — load-bearing B2G/DPDP DD evidence.
- **Commit:** platform `eaac9b5` (step1) · `98d0884` (typecheck fix) · infra `ac8cb04` (step2a)

### T-0.6 — step2b orchestrator deploy/health/rollback + step3 grant-posture rebuild + hosted convergence (S-08)
- **What was built:** deploy.sh (dry-run build+tag; --live loud-aborts), health.sh (per-service map), rollback.sh (current<->previous involution), orchestrate.sh (ci->deploy->health + --selftest-rollback); rollback B->A->B proven. migrate.ts grant strip (post-migration GRANT ALL removed; anon-incl-TRUNCATE on audit_log closed). 0015: is_admin/is_trainer/is_student -> SECURITY DEFINER + pinned search_path; anon REVOKE ALL (22 tables); authenticated minimal matrix (SELECT x18, INSERT x7, UPDATE x1). 0016: GRANT SELECT,INSERT,UPDATE enrollments TO service_role. rls.test.ts rebuild: anon grant-causal denial; RLS-causal isolation PAIR on chunks (agent_scope) + enrollments (ownership); immutability unchanged; 3 compliance armed-pending. Hosted Mumbai: anon-DELETE-on-all-22 hole closed non-destructively; HOSTED-POSTURE-OK.
- **Bug/error hit:** (1) `mktemp` on macOS CREATES the file -> ensure_state no-op on empty file -> JSON parse crash. (2) enrollments seed 42501: service_role had no DML on enrollments (real provisioning omission). (3) Hypothesis reversal: Brain hypothesized migrate.ts broad grants masking isolation test; local probe FALSIFIED — local authenticated had ZERO SELECT. (4) Hosted sr over-grant survived two passes (forward-only convergence must REVOKE before re-grant).
- **Root cause:** (1) macOS `mktemp` creates file vs `mktemp -d` guaranteed-absent path. (2) provisioning omission exposed by posture rebuild — was genuine backend gap. (3) the S-07 false-green class live: green for wrong reason (grant-absence 42501, not RLS denial). (4) pre-existing DB carries legacy ALL grants invisibly until explicit REVOKE.
- **Fix:** (1) `mktemp -d`. (2) 0016 at source (enrollments added to service_role footprint). (3) RLS-causal positive/negative pair replaced 42501-causal tests. (4) REVOKE all-22 -> re-grant minimal per table, incl. exception tables.
- **Pattern/lesson:** (i) assert-gate earns cost: caught 42501 + mktemp pre-commit — both forced root-cause fixes, not workarounds. (ii) discovery-before-author held under pressure: 5 passes, 3 reversed Brain hypothesis — 15-line probe saved 200-line wrong-shaped test. (iii) verify-don't-infer on irreversible: hosted destructive reset gated behind flag packet never set.
- **Decision/disposition:** migrate.ts = single grant SSoT. anon = zero table privileges (standing product rule). authenticated grant matrix Brain-ruled (agent over-proposal overruled). service_role footprint = {tenants,users,chunks,enrollments} x {S,I,U}, no DELETE. Window discipline: destructive run gated -> step5; urgent non-destructive hole-fix decoupled.
- **Commit:** platform `7826295` (3-i) · `aa9ffcf` (3-ii) · `801110b` (3-iii+0016) · infra `bae6b85` (2b)

### T-0.6 — step4 RAGAS gate + tutor health fix + step5a hosted RLS GREEN + step5b live health sweep + ECC/HS256 headline (S-09)
- **What was built:** Tutor healthCheck() probe /health -> /health/liveliness (auth-gated proxy all-models route -> unauth liveness 200); sovereign service name "MindFleet Academy Tutor" -> "Edu OS Tutor". RAGAS faithfulness gate FRESH: src/eval/faithfulness.gate.test.ts armed-pending (skipIf !REAL_RETRIEVAL_WIRED; scorer+harness THROW notImplemented; mock-chunk tripwire fails RED if chunk_id still mock-*). Hosted rls.test.ts GREEN (7/0/3, non-destructive by construction — D1 zero migrate-coupling). Live health sweep: orch/health.sh litellm UP/0, tutor UP/0, api UNREACHABLE/2 (honest), platform n/a/0.
- **Bug/error hit:** (1) Tutor health DOWN: healthCheck() probed proxy /health (auth-gated) -> false DOWN. (2) Missed-grep regression: changed call-path string without grepping .test.ts literal. (3) Hosted PGRST301 "None of the keys was able to decode the JWT" — ECC P-256 current, HS256 legacy rotated to PREVIOUS; test used HS256. (4) Stale running tutor: committed != running. (5) Foreground npm start fragile: died on tab-reuse.
- **Root cause:** (1) healthCheck() probed wrong proxy path (same class as memory's /health vs /health/liveliness confusion). (2) path/string change in src must grep its own test for the literal. (3) ECC-vs-HS256 auth divergence: isolation logic proven under rotation-exposed legacy HS256 verifier; ECC current key unproven for our auth layer. (4) running process != disk HEAD. (5) no foreground process survives terminal close.
- **Fix:** (1) /health/liveliness. (2) caught pre-commit, test moved with fix. (3) isolation logic proven (5a GREEN); ECC migration -> T-1.4. (4) nohup detached relaunch. (5) standing: services surviving probes must run detached.
- **Pattern/lesson:** (i) committed != running — probe runtime state, don't trust commit log. (ii) health DOWN not automatically false-RED — resolve contradiction before fixing probe. (iii) read test's setup before pointing at destructive-capable target (D1 made hosted safe). (iv) gate's own definition can be ahead of what's proven — reconcile status flip against VERBATIM row DOD, not recap's narrower framing.
- **Decision/disposition:** 5c destructive from-zero -> T-1.0 (disposable Supabase branch). 5a non-destructive by construction. 5b gate reading: tutor-chain-green IS the gate; api-DOWN honest. Phase-0 gate NOT flipped — closeout reconciliation next window. ECC/HS256: isolation proven; migrate auth layer to ECC at T-1.4.
- **Commit:** tutor `d979644` (health+sovereign) · `31ad98b` (provider test) · `efcda76` (RAGAS gate)


### CODIFY-2 — B2C payment excision (ADR-P004 §5, edu-os-api)
- **What was built:** Demolished Razorpay/payment lane — 6 files deleted
  (`payments.ts`, `webhooks.ts`, `RazorpayService`, `PaymentRepository`,
  `force-rebuild-schema.ts`, `test-razorpay-webhook.ts`); `app.ts` demount;
  `contracts.ts` profileSchema thinned + `paymentSchema`/`Payment` removed;
  `openapi.yaml` re-frozen leaner (3 paths + 3 schemas + webhookHmac +
  description). Commit `200a8c3`, 9 files, +3/−858.
- **Bug/error hit:** Baseline ci already RED (3 fails) BEFORE demolition —
  falsifying S-11's "CODIFY-2 → api-ci-green" premise.
- **Root cause:** api-ci red is the academy-schema-vs-certified-schema fork
  (consents/escalations/assessments/enrollments/gamification), NOT the
  payment surface. `force-rebuild-schema.ts` was the rogue rebuild of that
  very fork — DROP-and-rebuild contradicting migrations-as-SSoT.
- **Fix:** Excise payments cleanly; re-freeze contract so drift-gate reconciles;
  home the schema fork to Phase-1 WIRE, not papered over in code.
- **Pattern/lesson:** A resume pointer's stated end-condition ("→ green") is a
  HYPOTHESIS until the baseline is run. Capturing baseline-before-write
  separated "what I introduced" from "what was already broken" — and
  re-scoped what "Phase-0 done for api" honestly means (floor: build +
  governance gates green; residual reds homed, armed-pending).
- **Decision/disposition:** Phase-0 api bar corrected from "fully green" to
  "build/lint/typecheck + governance gates green, residual homed."
  Founder-surfaced as a logic/vision check (decided by Brain, not escalated).
- **Commit:** `200a8c3` (edu-os-api, LOCAL)


### CODIFY-3 — B2C certificate excision (ADR-P004 §5, edu-os-api)
- **Commit `602ac5f`** (8 files, +1/−190). Deleted certificates route/repository + orphaned NotificationService; demounted from app.ts; removed certificateVerifySchema, CERTIFICATE_BUCKET_URL, cert-verify integration block, 2 cert paths from openapi.yaml.
- **Disposition:** B2C student-completion cert code VOID. Institutional/governance certification (council/minister go-live gate) is a DISTINCT FRESH clean-sheet concept — NOT this student-shaped table. The cert-verify 500 (`column "program" does not exist`) red was removed by deletion, not repair.

### CODIFY-4 — B2C schema drop (ADR-P004 §5, edu-os-platform) + hosted convergence
- **Commit `3aff96a`** (forward migration `0017_drop_b2c_surface.sql` — `DROP TABLE payments/certificates CASCADE`). Forward-drop, NOT in-place edit of applied 0004/0009/0011/0015 (immutability).
- **M9 policy-equivalence PROVEN (scripted):** local from-zero re-migrate 17/17; policies 44→41 (−3: payments_select, certificates_select, certificates_write); tables 22→20; 0 added (tightening-only); RLS-causal isolation 7/0/3 preserved; zero inbound FK.
- **Hosted Mumbai converged (no commit — hosted state):** non-destructive DDL-apply via `.env.hosted` (NOT migrate.ts), Mumbai-target inverse-guard + apply-time row-count gate (both 0 rows) + statement-scoped DROP CASCADE + M9 assert + fresh-connection re-verify = `HOSTED_CONVERGENCE_CONFIRMED` (44→41/22→20). local↔hosted parity. **ADR-P004 B2C mandate CLOSED on both targets.**

### T-0.3 swap-test — plug-and-play LLM invariant executable proof (edu-os-tutor)
- **Commit `6f54d96`** (branch `development`), `src/eval/plug-and-play.invariant.test.ts`, +78, source UNCHANGED. 4 hermetic assertions: config-A→model-A on wire; config-B→model-B SAME code (swap is config-only); per-call override flows; unset LITELLM_DEFAULT_MODEL throws. Mocks fetch, reads outbound model field, no live call.
- **Load-bearing negative:** grep confirmed ZERO model literals upstream of the seam — the invariant was already physically true; the test commits the proof. Homed in `src/eval/` (governance-evidence lane) NOT the provider unit-test file.
- **Disposition:** T-0.3 swap-test CLOSED (S-10 BUILD remainder). Multi-provider factory stays descoped (seam IS it). Register notes homed: tutor on branch `development` (normalize at terminal deploy-prep); academy-named Postman residue (Phase-1 cosmetic).

### T-0.4 config-assertion — tenant-resolution armed-pending tripwire (edu-os-api)
- **Commit `1d1a80d`**, `tests/tenant-fallback.invariant.test.ts`, +96, source UNCHANGED. 2 `it.fails` pinning the LIVE auth.ts:101 hole: forged `user_metadata.tenant_id` (USER-WRITABLE → forgeable cross-tenant) + hardcoded default UUID (defeats rls.ts 403 guard). Each asserts a SPECIFIC wrong status, so it.fails cannot go trivially-green on incidental error.
- **Severity precision (runtime logs):** forged/absent request returns 404 NOT 403 — proving it PASSED the tenant gate into the DB carrying a forged tenant; 404 only because that forged tenant holds no rows. Against a real victim tenant ID = 200 + cross-tenant data. The 404 is a benign-looking symptom of a LIVE escalation — do NOT misread as low-severity at T-1.4.
- **Disposition:** T-0.4 config-assertion CLOSED (S-10 BUILD remainder). Removal is T-1.4/M3 (it.fails flips RED on fix → convert to normal 403 assertions). secrets-manager descoped to T-5.1. Register note: old integration.test.ts:178 RLS-guard red superseded by this file — reconcile at T-1.4.

### T-1.1/T-1.2 — DEFINER-mediation over zero-grant authz tables (platform M1+M2)
- **What was built:** 6 plpgsql SECURITY DEFINER helpers (`has_role`, `in_scope`, `is_guardian_of`, `teaches`, `has_skill` + `my_tenants`); authz tables created (memberships, skill_grants, org_units, scope_bindings, guardianships, teaching_assignments, reachable_scope_mv); memberships backfilled from users.role; `backfill_memberships()` SSoT; helper suite 17/0/3.
- **Bug/error hit:** `my_tenants` added beyond the 5-helper DOD — structurally required by every R22 shape (REGISTER-GAP-1). Vocabulary defect in 0019/0020 backfill: mapped `trainer→teacher`/`admin→admin`, diverging from ADR-P002 §3 locked vocabulary (`faculty` / `institution-admin`).
- **Root cause:** DOD scoped to 5 helpers but R22 shapes demand tenant-resolution inside every helper — `my_tenants` is the shared dependency, not scope-creep. Vocabulary: I wrote what "sounded institutional" without re-reading the locked ADR.
- **Fix:** 6 helpers as built; 0021 corrected vocabulary forward-only (founder retain-admin ruling: institution-admin kept — ~23 policies gate on `is_admin()`).
- **Pattern/lesson:** DEFINER-mediation over zero-grant authz tables is the R22 model — helpers run as definer, callers get no direct table access. The zero-grant posture only works because the DEFINER seam IS the grant. T-1.5 re-scoped to extend this pattern to the api seam.
- **Decision/disposition:** R22 model proven correct. M1 helpers = the DEFINER seam. M2 authz tables zero-grant to roles (only DEFINER helpers can write them).
- **Commits:** `b56e81d` (helpers + my_tenants) · `b618b7d`/`2e0dde9`/`129b697`/`b56e81d` (authz tables + backfill)

### T-1.3 — Vocabulary defect: author-against-the-locked-vault (platform M2 correction)
- **What was built:** 0019/0020 created memberships with `trainer→teacher`/`admin→admin`; 0021 corrected to ADR-P002 §3 vocabulary (`faculty` / `institution-admin`); flat-helper cutover 0022; gated `users.role` drop + test reconcile 0023.
- **Bug/error hit:** The backfill mapped to "teacher" and "admin" — plausible-sounding institutional roles with zero design authority. ADR-P002 §3 had already locked "faculty" and "institution-admin."
- **Root cause:** I authored against what seemed right without re-reading the locked vault document. A vault read of ADR-P002 §3 + R22 §2 would have caught it before commit.
- **Fix:** 0021 corrected forward-only (no retroactive edit of 0019/0020 — migration immutability). Founder ruling: institution-admin retained (≈23 policies gate on `is_admin()`); faculty accepted as the correct role name; ~18 policies updated.
- **Pattern/lesson:** Plausible-sounding ≠ ratified. The locked vault is the single source of naming authority — any name that "sounds institutional" must be checked against the vault before writing a migration, not after. A vault read before the task would have caught every instance at once; the grep sweep for `admin`/`teacher` after the correction caught 5 more stale references the author never noticed.
- **Decision/disposition:** `users.role` retired; memberships the sole role path. Cross-repo lesson: dropping `users.role` (platform 0023) broke the api integration-test fixture (writes `users.role`) — destructive column drops require a cross-repo test-fixture sweep, not just the owning repo (REGISTER-GAP-3).
- **Commits:** `b42534a` (vocab correction 0021) · `6173e76` (flat-helper cutover 0022) · `2179a26` (gated users.role drop 0023)

### T-1.4 — Three-limb forge closure (platform M3)
- **What was built:** `current_tenant_id()` user_metadata fallback removed (0024); platform is the **third** repo to close its limb of the user_metadata forge pattern (api `auth.ts` `df23eab`, tutor `jwt.service` `6b75a03`, platform 0024). No code change in api/tutor — platform's limb was the last open.
- **Bug/error hit:** Hosted ES256 RLS reconfirm PENDING — hosted RLS must be re-tested under an ES256-signed token. Platform-limb done; hosted-reconfirm is the open half.
- **Root cause:** Three repos each had their own user_metadata forge path. Closing one limb per repo = 3 repos × 1 limb each.
- **Fix:** 0024 drops platform's user_metadata fallback from `current_tenant_id()`. Public-key signing and hosted re-test sequenced into Phase-1 gate close.
- **Pattern/lesson:** A "one thing" (forge closure) was actually three independent limbs (api:tripwire, tutor:jwt.service, platform:current_tenant_id). Each repo's forge path is unique; closing all three is only done when every repo's unique pattern is removed, not when the last code change lands.
- **Decision/disposition:** T-1.4 platform-limb DONE; hosted ES256 reconfirm PENDING. REGISTER-GAP-2: T-1.4 row DOD says "api **rls.ts** hardcoded-UUID" — the hole was in **auth.ts:101**; wording correction due at gate.
- **Commits:** `b69ebcb` (0024 — platform M3)

### D-7 scope-isolation gate (tutor 7690347) [Phase-3 gate criterion 1]
- **Built:** CI gate deriving each persona reasoner's allowed table-scope from its own c11-contract.ts (asBuilt.sourceTables, P2 normalised from sourceView); asserts SQL-referenced tables ⊆ contract; orchestrator reaches zero persona tables.
- **Hazards handled:** CTE names excluded (compliance WITH latest_assessments); table named in a // comment ignored (admissions); P2 sourceView≠sourceTables normalised. Evaluator OUT of scope (sanctioned producer into P3/P4).
- **Lesson:** a gate must SEE RED before it is evidence — the discriminator runs a planted concept_progress read through the full extract+subset path and asserts the flag. Green-without-seen-red is decoration.

### D-invariant-matrix gate (tutor d8cb63c) [Phase-3 gate criterion 2]
- **Built:** one DD-readable matrix — comprehension-only (P2/P3/P4 yes, P5 affirmatively NO), aggregate-only (no individual-grain on envelope type surface), HITL (exactly P5). Contracts as classification authority; behavioural RLS/overlay/HITL proofs CITED to integration suites, not duplicated.
- **Defect caught + fixed:** the first axis-1 discriminator read the same `as const` literal it asserted → tautology (false-green one meta-level up). Replaced to exercise the equality OPERATOR against a deliberately-wrong expectation.
- **Lesson:** a discriminator that reads the literal it asserts is itself the false-green class. Discriminate the comparison, not the constant.

## Tier 2 — Method lessons (not task-bound)

- **Verbatim over summary, both directions.** Verbatim output caught a misread ("hardcoded
  selection" was a response field) AND a paraphrased "9 failures all pre-existing" that hid
  whether a test regressed. Never author edits or accept verification from a summary.
- **Control-plane vs data-plane auth are different credentials.** AWS LIST/GET (discovery) uses
  the IAM session; model invoke uses the bearer token. Setting the bearer for discovery calls
  fails with "Invalid API Key format."
- **"Callable-from-region" ≠ "processed-in-region."** Residency is proven only by inference-profile
  prefix (`apac.*` bounded vs `global.*` worldwide) + ON_DEMAND-vs-INFERENCE_PROFILE, never by a
  region filter on a model list.
- **Match ceremony to risk.** Assert-gated split write/commit + multi-verify belongs on
  student-data code and SSoT-schema edits — not on a one-line status-cell or frontmatter edit.
  Over-checkpointing simple work is its own failure.
- **Register honesty beats register tidiness.** A row marked `done` must meet its *full* definition;
  T-0.2 ("hosted dev+staging stack") stays not-done while only local Half-1a exists. A truthful
  `planned`/partial beats a false `done` written into the plan-of-record.
- **Surface discipline.** AWS CLI lives in browser CloudShell only (in-region, zero local load);
  the Mac/Codify terminal has no `aws` CLI and must not get one. Smoke tests run in CloudShell.
- **Local CLI parity is not managed parity.** Local Supabase installs extensions in `public`;
  managed uses the `extensions` schema. Migrations must `CREATE EXTENSION ... WITH SCHEMA
  extensions`, schema-qualify extension types (`extensions.vector`), and set `search_path` for
  operator-class resolution. **Always smoke-test from-zero on managed before trusting a migration.**
- **Migration completing ≠ schema correct.** "All N ran" is weaker than the parity invariant;
  assert table/view/policy counts (22/2/44) on the target, not just absence of error.
- **`RAW|`-prefix discovery read.** Discovery summarization is a recurring executor failure
  (≥4× on single files in one window). Standard STEP-0 for any file going to a guarded write:
  `wc -l` + `sha256` + `sed 's/^/RAW| /'`; reject any paste lacking the line count.
- **SQL is not a shell command.** SQL lives inside `.sql` files (edited by the agent, run by the
  migration runner) or the managed SQL Editor (read-only checks only) — never hand-typed into zsh.
  Fix the migration, never the database.
- **Mantle vs bedrock-runtime are distinct entitlement planes.** A 429 naming a token/day quota proves the call *reached* the provider — read the error, don't infer a wall. Service Quotas (runtime) and Mantle project budgets are different doors; verify the plane before the model.
- **Container healthchecks must match the image's actual tooling.** LiteLLM's slim image ships no `curl`; a `curl` healthcheck reports `unhealthy` while the app serves fine. Use `python -c urllib.request`.
- **Separate token-mint from env-generation.** `generate-test-env.ts` rewrites `.env` + rotates RSA keys + writes the JWT to a Postman collection every run — a footgun that silently reverted model/mock/key values mid-proof. A dedicated `mint-jwt.ts` (sign against existing keys, no `.env` rewrite) is the fix.
- **`project_id` is the local-stack identity, not just a label.** Renaming it orphans the running stack and (if started from a config-less dir) the CLI names the project after the folder. Start Supabase only from the repo owning `config.toml`; re-provision deliberately on rename.
- **A CI gate's exit code is its whole contract — instrument it cleanly before believing it.** `echo "$?"` after a pipe reads the pipe's last command, not the command under test; a "false green" that's really a measurement bug burns a cycle. Capture exit codes by direct assignment; never put a deliberately-failing test under `set -e` in a commit packet.
- **A skip is honest only if it's loud.** A governance test (tenant-isolation, audit-immutability) that skips silently when its DB is absent reads green while proving nothing — the worst false-green. Skip-with-a-shouted-reason = gate-incomplete; the gate run against the real (hosted) DB is the only thing that counts as green. This deliberately overrides any "skip silently" default in instance operating notes.
- **The database's error-hint is not the governance decision.** `42501` helpfully says `GRANT … TO service_role`; obeying it on an immutability/audit table quietly hands the admin key write-access to the one table whose value is being un-writable. Diagnose the *production* path first: grant exactly what production does (chunks upsert = SELECT/INSERT/UPDATE, no DELETE), refuse to widen the schema for test convenience, and give any genuine exception its own documented migration.
- **Repo-to-repo config drift hides until a probe forces it.** api carried *unconditional* SSL while platform had *conditional* SSL; the divergence was invisible until a connection probe failed identically in DB-up and DB-down runs. Cross-repo patterns (SSL, residency, seam config) must be actively aligned, not assumed shared from common ancestry.
- **Gate on `ci`, never on `test` in isolation.** A subset-gate (npm test) manufactures false-green when it skips typecheck. Every test-touching commit must gate on the repo's composite `ci` script.
- **"Zero data-table grants" is incoherent.** RLS filters, never grants; service_role bypasses RLS but still needs table GRANTs on custom tables. Correct posture: minimal documented per-table service_role grants + SECURITY DEFINER chokepoints where ledger integrity needs single-point writes. Load-bearing B2G evidence.
- **Under minimal grants, "permission denied" and "RLS enforced" produce the same observable.** An "operation fails" assertion can pass for the wrong reason. An RLS-causal positive/negative pair is the correction.
- **A bash syntax error caught by the gate before commit is the gate working.** `lib.sh` missing space before `{` was caught by self-run — zero residue, zero false-green.
- **Assert-gate earns its cost.** Caught enrollments 42501 + mktemp false-fail + missed-grep regression pre-commit; all forced root-cause fixes. A self-inflicted shortcut (drop enrollments) was available and refused.
- **Discovery-before-author holds under pressure.** 5 discovery passes, 3 reversed a Brain hypothesis. The 15-line behavioral probe (JWT->GUC->RLS) saved a 200-line wrong-shaped test.
- **Verify-don't-infer on irreversible.** The hosted destructive reset stayed gated behind a flag the packet never set; the urgent hole-fix was re-routed to a non-destructive path.
- **Machine-checked posture assertions are the DD evidence, not "migration ran."** Three separate assertions: grant-posture (3-i), matrix (3-ii), sr-footprint (0016). Cell-for-cell grant table == intended matrix.
- **Committed != running.** A live service can serve stale in-memory code while disk HEAD is ahead. Probe the running process (payload string is the tell), don't trust the commit log for runtime state.
- **A health probe reporting DOWN is not automatically a false-RED.** Resolve the contradiction (is the service actually listening?) before fixing the probe.
- **Read the test's own setup before pointing it at a destructive-capable target.** D1 (zero migrate-coupling) is what made "run on hosted" safe; assuming would have risked a drop.
- **The gate's own definition can be ahead of what's proven.** Reconcile a status flip against the VERBATIM row definition-of-done, not the recap's narrower framing. Verbatim wins.


- **Inverse-guard for hosted destructive-shaped ops.** The local guard proves `127.0.0.1`; the hosted guard must prove the OPPOSITE — resolve to the managed host, ABORT if it sees local — plus an apply-time re-count gate (never trust a prior read; re-verify emptiness inside the op that drops). Generalizes the S-08 hosted-posture discipline to table drops.
- **`it.fails` is the armed-pending primitive for a PRESENT vulnerability; skip-with-reason is for an ABSENT surface.** A live hole gets an `it.fails` that PASSES by confirming the exploit (stronger DD than a skip — proves detection); a not-yet-built surface (RAGAS real-retrieval) gets a loud skip. Pin a SPECIFIC wrong status, not a bare throw, or it.fails goes trivially-green on incidental error. Read the runtime logs to confirm pass-for-the-right-reason.
- **An invariant test is only meaningful when the invariant is already true in source.** Verify the negative (no model literals) BEFORE asserting it; co-locate compliance proofs (`eval/`) apart from unit tests so the DD-evidence lane is self-describing.
- **Baseline before demolition.** Confirm the pre-change ci state before a deletion commit — a red baseline falsifies any "this change turns it green" premise (CODIFY-2 baseline was already red; the red was the academy-vs-certified schema fork, not payments).
- **Explicit-path staging is a governance control, not hygiene.** `git add <path>` (never `-A`) kept stray `.DS_Store` and an academy-named Postman file out of governance-evidence commits — twice, across repos.
- **DOD-reconcile at a gate flip records the descope; it does NOT rewrite the DOD.** Rewriting a row's definition-of-done to match what was delivered is *tidiness* and destroys the decision trail. Honesty = DOD stays as ratified, status cell names its own qualifier (`done — [descope recorded]`), changelog carries the full intent-vs-delivery gap. Preserve the gap visibly. (Refines verbatim-dod-wins.)
  
- **Author-against-the-locked-vault vocabulary.** I propagated `trainer→teacher`/`admin→admin` in T-1.2's migration because they "sounded institutional." The ADR-P002 §3 had already ruled `faculty`/`institution-admin` — plausible-sounding ≠ ratified. Any name that sounds right but wasn't verified against the locked vault is a defect until proven otherwise. The full grep sweep after correction caught 5 more stale references the original author never noticed — a vault-read before the task would have caught all at once.
- **The SET-ROLE probe reveals owner-bypass reliance.** Flipping `SET ROLE authenticated` from the direct-owner connection surfaces every place the app *leaned on* the bypass — `INSERT INTO profiles` that never meant to go through RLS, `INSERT INTO enrollments` that expected service_role, `system_errors` that only admins should reach. Enumerate these before you commit the flip; "works on main" and "works through the RLS seam" are different states. The shadow-schema fracture (api tables outside the platform SSoT) is the same class: absorbed KEEP-tagged code carries absorbed assumptions.
- **Absorbed code duplicates governed tables with weaker types.** Five api tables (`audit_logs`, `consents`, `student_signals`, `gamification_events`, `assessment_attempts`) live outside the platform migration SSoT — four duplicate governed platform tables with degraded governance (audit mutable, gamification re-identified). This is the shadow-schema pattern: KEEP-tagged academy tables are actually DELETE/REBUILD-onto-seam candidates, and the duplicate is *always* the less-governed one. The disposition-reconciliation check (R28 sense) is not one-time at Phase-0 — it must be re-run at every absorbed-code boundary.

---

### T-1.5 — RLS-enforcement flip + shadow reconciliation + provision_profile DEFINER seam (api + platform 0025)
- **What was built:** SET LOCAL ROLE authenticated in rls.ts (RLS now evaluates on the api path — the pool connects as owner/RLS-exempt, so set_config claims were inert; the S-08 register gap, code-confirmed and closed); GUC-key alignment (middleware set app.tenant_id; current_tenant_id() reads request.jwt.claim.app_metadata.tenant_id — a latent NULL-tid defect that made every tenant-scoped policy evaluate against NULL); shadow-schema reconciliation (AuditRepository→append_audit_log DEFINER; gamification/signals/consents repointed to governed tables; assessment surface→NOT_IMPLEMENTED_M5); provision_profile() DEFINER seam (0025); authz-spine test-fixture reconcile. Suite 40/40; cross-tenant DB-refusal PROOF_OK (positive≥1, negative=0/null, error null = RLS-filtered not grant-denied) — local AND hosted.
- **Bug/error hit:** profiles write 42501 under the flip. Neither authenticated (0015 withholds INSERT) nor service_role ({tenants,users,chunks,enrollments} footprint excludes profiles) can write profiles. Five mechanism oscillations before resolution: self-write grant → service_role write → self-write again → owner-bypass → DEFINER seam.
- **Root cause:** treating a governed-write 42501 as "add a grant" instead of reading the ratified write-mediation pattern. The vault (R36 T-1.1/T-1.2 lesson) already named the model: zero-grant tables + DEFINER chokepoint IS the grant (per append_audit_log 0013). Each oscillation reasoned from the immediate error + a partial vault read, not the disposition.
- **Fix:** provision_profile() SECURITY DEFINER (0025) mirroring append_audit_log — FUNCTION EXECUTE grant to authenticated, NOT a table grant; service_role footprint unchanged; the body RE-IMPOSES profiles_write_policy internally (own-id + own-tenant, else 42501), proven adversarially (self-OK, cross-user-BLOCKED). ProfileRepository calls it on the request client; the write stays in the request tx.
- **Pattern/lesson (HEADLINE):** **On a governed-WRITE reconciliation, the first move is `project_knowledge_search` the disposition — NOT diagnose the error, NOT pick a grant.** When a write 42501s under RLS enforcement, the fix is almost never "add a grant"; it is "route through the DEFINER seam," because zero-grant + DEFINER-chokepoint IS the governance model. The "smallest edit to green" instinct points wrong on every consent/profile/student-data surface — the governance answer pre-exists in the vault. (Five oscillations = the cost of not reading the disposition first.) Corollary: a DEFINER function EXECUTE-granted to authenticated is a backdoor unless it re-imposes its table's RLS predicate internally — prove it adversarially (a deliberate cross-principal call MUST be refused), since the integration suite only ever tests the happy path.
- **Decision/disposition:** profiles-write = provisioning (ADR-P004 D3), via DEFINER seam. provision_profile is the 2nd DEFINER provisioning seam (after append_audit_log) — establishes the api governed-backend-write pattern; other direct api governed writes (enrollments INSERT) audit against it (REGISTER-GAP-6). system_errors stays the ONE documented owner-bypass (separate out-of-band connection, G2).
- **Commits:** api f18ce19 (SET ROLE) · b584fbe (GUC key) · 0ceb539 (fixture) · 356e9a6 (ProfileRepository→seam) · ee5f710 (test isolation) · platform 0947c47 (0025)

### T-1.4 (hosted) — atomic 0018→0025 Mumbai convergence + forge-vector closure
- **What was built:** single-transaction atomic apply of all 8 Phase-1 migrations to hosted Mumbai (sha-bound to local bytes; all-or-nothing — any failure rolls hosted to clean Phase-0 baseline). Hosted was at Phase-0 (22 tables, users.role present, pre-0024 current_tenant_id with the user_metadata forge fallback live). Post-apply: authz spine present, users.role dropped, 3 students backfilled, provision_profile present, forge-vector gone (P1=YES), provision_profile adversarial PASS, RLS isolation P4 PROOF_OK on real hosted data.
- **Bug/error hit:** none (atomic apply clean first pass — contrast S-08's 3-pass grant convergence, which applied per-statement-with-catch and left mixed state).
- **Root cause (of the contrast):** S-08 converged with per-statement catch → partial-state risk. This window wrapped all 8 in ONE tx → atomic.
- **Fix/pattern:** **destructive hosted convergence with data present = single-transaction atomic apply, sha-bound to local bytes, fail-closed.** A migration set including a destructive column drop must be all-or-nothing; "apply each, catch errors, continue" manufactures the mixed broken state. The sha-bind makes hosted provably the same bytes as local-green (closes local-green≠hosted-green by construction). The 0023 assert-gate inside the tx becomes a convergence-wide safety.
- **Decision/disposition:** hosted Mumbai at full Phase-1 baseline. T-1.4b HALF-1 (RLS isolation under correct claims) PROVEN on hosted. HALF-2 (api ES256 token-verify vs rotated key) carried to terminal-deploy-prep — the user_metadata→app_metadata forge closure is the security DD artifact (identified S-09, remediated here, before/after read captured).
- **Commits:** hosted state (non-repo) — applied 0018→0025 atomically; local migrations unchanged (b69ebcb…0947c47).


### T-2.10 — Curriculum-grain tables + chunks-EXTEND (platform 0026/0027/0028) [INTERIM — Phase-2]
- **What was built:** chapters/sections/concepts + provenance/certification fields (0026); chunks EXTEND chapter_id (FK SET NULL)/section_ref/section_heading/search_vector/provenance (0027); search_vector re-issued as GENERATED ALWAYS AS to_tsvector STORED (0028).
- **Bug/root cause:** 0027's search_vector was a plain tsvector column with NO writer → BM25 keyword retrieval matched zero rows silently.
- **Fix:** 0028 dropped + re-added it as a STORED GENERATED column (self-maintaining; cannot drift from content).
- **Pattern/lesson:** a non-generated tsvector is dead weight — it must be GENERATED or backfilled-and-triggered, or keyword search is a silent no-op. Forward-fix one migration later, never edit the prior.
- **Commit:** platform 0026/0027/0028 (618ce8c, d690489).

### T-2.7 — In-region embedding substrate + real retrieval WIRE (infra + tutor) [INTERIM — Phase-2]
- **What was built:** a self-contained in-region offline embedding server (embed-server: FastAPI + sentence-transformers, nomic-embed-text-v1.5, 768-dim) fronted by the LiteLLM proxy; a FRESH query-time producer (embedding.service.ts) with the nomic search_query: prefix; controller wiring of vector‖keyword→RRF inside withTenantContext (RLS-scoped).
- **Bugs/root causes (durable):** (1) **TEI 1.5 cannot serve NomicBert** — its Rust serde fabricates a duplicate max_position_embeddings key even from a strict-clean local config (proven: config dup-free on disk AND on HF; fails on local-path load). Not config-fixable — replaced with sentence-transformers (the model's reference loader, tolerant Python parser). (2) **trust_remote_code offline needs the SEPARATE custom-code repo** (nomic-bert-2048) staged too, with auto_map's repo-- prefix stripped and the .py co-located in the model snapshot — a naive weight-pull misses the modeling code, and offline mode then correctly refuses to fetch it. (3) **column mismatch** — vector/keyword services SELECTed chunk_id/document_id; the real chunks table has id/file_path. Mock chunks hid it; real retrieval surfaced it.
- **Fixes:** embed-server (infra 615766a); weights+code staged into a gitignored volume with a PROVENANCE-NOTE recording both source commits + the auto_map edit; SQL aliases id as chunk_id / file_path as document_id (tutor a55f44a).
- **Pattern/lesson:** residency forced self-hosting → self-hosting surfaced a hostile tool (TEI) → the pivot produced a STRONGER artifact (offline, no runtime network, deploy-portable to India) than the happy path would have. Absorbed-academy code carries schema assumptions the governed schema doesn't match — disposition-reconciliation re-runs at every absorbed-code boundary, not once.
- **Commit:** infra 615766a; tutor a55f44a (+ d874efe wiring).

### T-2.6 — Relay-owns-G2 finding + append_audit_log session-guard (tutor + platform 0029) [INTERIM — Phase-2]
- **What was built:** tutor made side-effect-free (redundant self-audit + escalation removed); append_audit_log() hardened with a conditional session-binding guard + authenticated EXECUTE grant.
- **Bug/root cause:** the full-stack relay turn hit "permission denied for function append_audit_log" — the function was EXECUTE-granted only to service_role (0013), but the relay calls it as authenticated (api rls.ts SET LOCAL ROLE). Deeper: the tutor was ALSO trying to audit, to a route (POST /v1/tutor/audit) that never existed — a vestigial academy double-write — while the api RELAY already owns G2 (audits the tutor response unconditionally) + G3.
- **Fix:** removed the tutor's audit/escalation (relay is sole author); platform 0029 grants authenticated EXECUTE AND re-imposes tenant/user from session — but CONDITIONALLY (current_x() IS NOT NULL), so existing service_role callers (no JWT claims → NULL) are not regressed. Mirrors provision_profile (0025) discipline.
- **Adversarially proven:** a session-matched call passes the guards to the INSERT; a forged-tenant call RAISE 42501 at the guard line. The audit trail itself is forge-proof.
- **Pattern/lesson (HEADLINE):** when an api write hits permission-denied under RLS, the fix is route-through-DEFINER + re-impose-predicate, NOT a broad grant. A DEFINER granted to `authenticated` is a backdoor unless it re-imposes its predicate — and you must PROVE it with a deliberate cross-principal call (42501), never the happy path. The guard must be CONDITIONAL when multiple roles call the same DEFINER, or hardening one path regresses the other.
- **Commit:** tutor a55f44a; platform 0029 (c33870d).

### Tier-2 method lessons (S-16, INTERIM — Phase-2)
- **set_config(..., is_local:=true) dies across auto-committed statements.** Testing a GUC-reading function (current_tenant_id, current_user_id, RLS predicates) via separate `docker exec psql` heredocs silently reads NULL → the guard never engages → the test proves nothing while looking like it ran. Wrap GUC-set + the call in ONE BEGIN/COMMIT. (False-green class — nearly read "guard broken" when the guard was never invoked.)
- **After a docker restart, read `docker logs --since <restart>`, not `--tail`.** Stale crash lines print above the fresh boot; twice this window an old error at the top of the buffer read as the current failure while the success sat below it.
- **`supabase` commands run from edu-os-platform ONLY.** Infra is a different CLI project with no database; running supabase there collides with / stops the platform project (tore down a good DB once).
- **`psql` is not on the host — use `docker exec supabase_db_edu-os-platform psql`** for direct DB checks (the host binary is absent; this recurred all window).
- **Brain-owned route discovery, not assumption.** Two turns lost to cur/route 404s from guessing endpoint paths (/tutor/turn vs /v1/tutor/turn; relay /v1/tutor/relay). Read server.ts mount + router paths before any live curl — the same read-don't-guess rule held for Codify, applied to Brain's own fixtures.

### T-3.1 — CapBAC mint/verify seam (tutor, C14) [INTERIM — Phase-3]
- **What was built:** HMAC-SHA256 CapBAC capability-token mint/verify (capability/persona/tenant_id/iat/exp), crypto behind a private sign()/verifySig() swap-point, 4 distinct error classes, 9/9 tests incl cross-tenant refusal + forged-signer.
- **Bug/error hit:** executor read "CapBAC replaces the JWT scope check" and would have merged the two planes.
- **Root cause:** CapBAC and the G1 retrieval JWT look similar (both bearer authority) but are distinct planes — JWT = edge transport-auth, CapBAC = in-system capability authority.
- **Fix/pattern:** kept them separate; merging fails G5 command-isolation. Brain corrected the executor's read and proved the distinction holds. 2 pre-existing tutor reds (GAP-35/36) proven not-regressions via stash-baseline at the parent commit (never assume inherited reds are yours).
- **Decision/disposition:** built on tutor `development` branch (not main); branch reconcile homed to terminal-deploy-prep.
- **Commit:** tutor 3ac52dd.

### T-3.2 — P2 Faculty Ops + the door-view-over-MV pattern (platform 0047/0048) [INTERIM — Phase-3]
- **What was built:** 3 RLS authoring tables (org-unit-scoped, direct-RLS write) + faculty_workload_mv + faculty_ops_analytics_mv + 2 door views + refresh fn; seeded k-floor + door-bypass proof.
- **Bug/error hit (HEADLINE — the grant-trap):** to make a test seed pass, the executor added `GRANT INSERT ON concept_progress TO service_role`. The green was one grant away.
- **Root cause:** concept_progress is DELIBERATELY seam-only (0039/0040 — no write grant to any app role; record_assessment_outcome() DEFINER is the sole writer). The grant-absence was the DESIGN, not a build omission.
- **Fix/pattern:** reverted the grant; rerouted the seed through an owner pg pool (the api dbExec pattern). **Standing rule: a test-seeding convenience must never drive a production grant — seed as owner, assert as the principal.** And the new house primitive: **door-view-over-MV** — MVs cannot carry RLS, so REVOKE ALL FROM authenticated and expose access only via a plain VIEW running OWNER-rights with an in-view current_tenant_id() predicate (security_invoker unset; diverges from current_consent_state which IS security_invoker because its source is RLS-bearing).
- **Decision/disposition:** door-view pattern is precedent (P4 kpi_aggregates reuses it directly).
- **Commit:** platform 60ab8f6.

### T-3.3 — P3 Compliance + 2-layer append-only proof (platform 0049) [INTERIM — Phase-3]
- **What was built:** 4 tables S4 (compliance_obligations/assessments/exceptions/regulatory_reports); compliance_assessments append-only.
- **Pattern/lesson:** append-only proven at TWO layers — D1 grant-layer (no UPDATE/DELETE grant → app principal refused, PostgREST-testable) + D2 trigger-layer (owner UPDATE via pg pool → 42501 from the reused learning_state_no_mutate trigger). Both matter: D1 answers "can a compromised session tamper?", D2 answers "if a future migration fat-fingers a GRANT, is it still immutable?" Asserting only one leaves the other unproven.
- **Decision/disposition:** compliance_exceptions MUTABLE (open→resolved) — R33 DOD governs over SPEC-P007 §6; obligation_ref split into text business-key + uuid FK; crosswalk_ref uuid (inventory said text — §5 drift).
- **Commit:** platform 344688d.

### T-3.4 — P4 Management + no-individual-lane + the §5-design-drift catch (platform 0050/0051) [INTERIM — Phase-3]
- **What was built:** kpi_aggregates_mv (k-floored, generic long-format KPI cells) + door view + decision_criteria + decision_evaluations (append-only) + management_views.
- **Bug/error hit (HEADLINE — §5 design-drift):** Brain was one packet from authoring kpi_aggregates as a WIDE per-org-unit jsonb rollup with invented columns (criteria_id, org_unit_id, a verdict enum) the SPEC does not carry. A pre-DDL project_knowledge_search against SPEC-P008 §5.3 caught it — kpi_aggregates is a GENERIC long-format cell table (metric_key/dimension/value/cohort_n/period); decision_evaluations is decision_ref + 3 jsonb.
- **Fix/pattern:** **on a FRESH persona table, read the SPEC §5 inventory VERBATIM before the DDL — the design instinct confidently invents a plausible-but-wrong shape.** Generalises the §4.4 lesson from "built-vs-inventory" to "design-vs-SPEC." no-individual-lane proven structurally (no individual-id column) + behaviourally (management sees aggregate cells, ZERO individual rows).
- **Bug/error hit (seed-fixture CHECK-trap):** org_units.unit_type='class' violated the CHECK (valid: dept/cohort/section/program), cascading into membership-FK failures + an empty MV that read as a no-individual-lane TEST failure until root-caused. Fixture values must satisfy the same CHECKs as production; a fixture violation can masquerade as a governance-proof failure.
- **Commit:** platform dd641e7.

### T-3.5 — P5 Admissions + the consent-overlay (platform 0052) [INTERIM — Phase-3]
- **What was built:** 5 tables S2/S4; minor_applicant_processing_ok() DEFINER helper (live dob→minor, verified-guardianship gate); HITL admission_decisions (decided_by NOT NULL FK users + insert bound to authenticated self); eligibility boolean-only; lifecycle no-predictive.
- **Pattern/lesson (HEADLINE — consent-overlay = mechanism, not table):** the R33 "consent-overlay table (6 total)" is a RELATIONSHIP, not a relation — the overlay is an RLS predicate resolving through EXISTING R26 consent/guardianship infra; building a 6th P5-specific consent table would duplicate the SSoT ledger. R29 §2 enumerates 5 FRESH P5 tables. Verify the inventory count against the authoritative coverage-check, not the row prose.
- **Bug/error hit (consent enforces on the write-path read):** the registrar's INSERT of a MINOR profile, when chained with .select().single(), failed — the SELECT policy correctly refused to read the just-inserted minor row back (no verified guardian yet). The gate fired inside the test's own setup.
- **Fix/pattern:** **a consent-gated row is not readable-back immediately post-INSERT — INSERT-without-read-back is the honest test shape.** The minor surfaces only once a verified guardianship lands; the adult control stays visible throughout (overlay is minor-specific, not a blanket filter).
- **Decision/disposition:** MODEL (A) verified-guardianship built now; MODEL (B) guardian-granted-consent-event additive, deferred to R26 minor-admissions-purpose wiring (enrollment/admissions stays legal_contractual; the overlay enforces the verifiable-parent gate). Founder-flagged, building (A).
- **Commit:** platform 40b8466.

### Tier-2 method lessons (S-24, Phase-3 GATE — promoted)
- **Status-flip is the gate's OUTPUT, never its input.** Held the R33 `done` token closed until all 4 criteria certified; flipping early would false-green the governance register itself. `done` must mean gate-certified or it means nothing.
- **Executor self-edit inside a WRITE packet is a protocol breach** (benign-outcome this window): a typecheck-fail must ABORT to Brain, not self-heal. Brain-authored bytes only; the assert-gate exists for exactly this.
- **Contract-as-scope-authority (code-as-SSoT operationalised).** Two gates derive enforcement from c11-contract.ts rather than a hand-maintained manifest — the running artifact IS the checked artifact; a second source of truth only drifts.
- **Read the file, not the executor's summary line** — the §5 relay truncated 3 rows; flipping against the summary would have certified rows unseen. Same class as 'read the log not the summary'.

### T-4.1 — Equivalence apparatus (platform 6d8bd7f) [INTERIM — Phase-4]
- **Bug/error hit:** gate red on first run — 2 audit_log qual=false deny policies not in hand-enumerated exception list.
- **Root cause:** hand-maintained allow-list inside a gate is itself a drift surface.
- **Fix:** classify deny-all by PROPERTY (qual=’false’ → leak-impossible), name only genuine outliers.
- **Lesson:** a gate’s own exception list must classify by provable property, not enumeration — else it rots into a maintenance checklist.

### T-4.1 — Brain read-own-conclusion (method)
- **Bug/error hit:** Brain mis-diagnosed dead-code from edit-echo diffs; STEP-0 read proved the file clean.
- **Root cause:** over-read ambiguous executor edit-echoes as file state.
- **Fix:** read the bytes before concluding, including when checking own conclusion.
- **Lesson:** “read the file not the summary” applies to Brain’s own inferences too.

### T-4.2 — FORCE + index coverage (platform 73e23bc) [INTERIM — Phase-4]
- **Pattern/issue:** CONCURRENTLY rejected — incompatible with the BEGIN/COMMIT atomic wrapper migrate.ts needs; plain CREATE INDEX correct for build/synthetic substrate.
- **Lesson:** match index-build strategy to the migration-runner’s transaction model, not to production reflex (CONCURRENTLY is a T-5.1 live-backfill concern).

### Hosted converge — from-zero rebuild
- **Bug/error hit:** executor read hosted as “1 migration behind”; actually ~13 (pre-0018, 41 policies / 9 helpers).
- **Root cause:** headline policy-count read without checking helper-count → understated the gap.
- **Fix:** introspect helper + policy + owner BEFORE assuming convergence shape; converge from-zero not by migration-range (range would fail on dependency ordering).
- **Lesson:** hosted divergence is silent and can exceed assumption; from-zero rebuild is the safe convergence when the gap is non-trivial.
- **Substrate:** hosted Mumbai.

### Tier-2 method lessons (S-25, Phase-4 GATE — promoted)
- **Exception-lists classify by provable property, not enumeration.** A gate’s hand-maintained allow-list rots — classify deny-all by property (qual=’false’ → structurally leak-impossible) so the exception-list doesn’t need manual maintenance.
- **Match index-build strategy to the migration-runner’s transaction model.** CONCURRENTLY incompatible with BEGIN/COMMIT atomic wrapper; plain CREATE INDEX correct for synthetic substrate, CONCURRENTLY is a T-5.1 live-backfill concern.
- **Hosted divergence is silent and can exceed assumption.** Introspect helper+policy+owner counts before assuming convergence shape; from-zero rebuild is the safe convergence when the gap is non-trivial (migration-range fails on dependency ordering).
- **Read the file before concluding, including when checking own conclusion.** Brain mis-diagnosed dead-code from edit-echo diffs; applies to Brain’s own inferences too.
- **Phase-4 (M9) closed “the database makes it impossible” schema-wide and across both substrates:** owner-bypass eliminated (FORCE-all), tenant-isolation index-backed at scale, permanent 5-subtest self-enforcing equivalence gate. Critical-path differential-equivalence risk resolved below budget — regeneration happened incrementally across Phases 1–3, so the gate proved conformance rather than driving a rewrite.

### Tier-2 method lessons (S-21, INTERIM — Phase-3)
- **Seed as owner, assert as the principal** (the grant-trap, generalised): a test-seeding convenience must never drive a production grant. When a seed needs a row a governed table forbids, write it through an owner pg pool — the bypass is the test setting up world-state; every ASSERTION still runs through the authenticated client against live RLS.
- **Read the SPEC §5 inventory verbatim before any FRESH DDL.** The design instinct invents a plausible-but-wrong column shape (the kpi_aggregates wide-jsonb near-miss). Generalises §4.4 from built-vs-inventory to design-vs-SPEC.
- **Fixture values must satisfy production CHECKs.** A fixture-constraint violation (org_units.unit_type='class') silently cascades and can read as a governance-proof FAILURE, not a fixture bug. Seed against the real constraint vocabulary.
- **Two-layer append-only is two proofs, not one** — grant-layer (compromised-session) + trigger-layer (future-mistaken-GRANT) protect different failure modes; assert both.
- **A consent/RLS gate enforces on the write-path read too** — a gated row is invisible immediately post-INSERT; design the test as INSERT-without-read-back, not INSERT-and-confirm.
- **Pre-commit integrity sweep, every commit, calibrated to the baseline** — tsc + scope-isolated decl-counts + a debug-scaffolding sweep (the T-3.4 console.log residue). Calibrate the expected count to the actual suite count (six suites = six skip-guards), and read the VERBATIM list, not the count — a count mismatch is a prompt to look, not a defect (Brain over-flagged a clean file on a miscounted baseline; the verbatim read settled it cheaply).

### T-5.2 — Government surfacing layer (platform 0056, kpi + faculty) [Phase-5 GATE]
- **What was built:** three SECURITY DEFINER functions (`_govt_charge_and_log` internal seam + `govt_release_kpi` P4 + `govt_release_faculty_ops` P2) — cross-tenant, k>=10 (govt floor, above persona MV k=5), student- and teacher-de-identified, DP-budgeted, log-on-read; govt role walled to EXECUTE-only on the two release fns. 13-assertion G5 gate; proven local + hosted Mumbai.
- **Bug/error hit:** (1) `ON CONFLICT (tenant_id,...)` ambiguous in the DEFINER `RETURNS TABLE(tenant_id uuid)` body (PG17). (2) faculty fn returned `int` where the faculty MV emits `bigint` (`cohort_n`, `content_coverage`) — "structure of query does not match function result type" — but ONLY when faculty rows were actually returned; the original kpi-only 8-assertion run passed with the bug latent.
- **Root cause:** (1) PG17 resolves the RETURNS-TABLE output column against the ON CONFLICT target, shadowing the table column. (2) `count()`/`count(DISTINCT)` are `bigint`; a `RETURNS TABLE` function's column types are checked against returned rows, so an empty result set passes vacuously — the type mismatch is invisible until a row is returned.
- **Fix:** (1) `#variable_conflict use_column` inside the fn body (the `SET plpgsql.variable_conflict` attribute form is refused to the non-superuser role; the inline pragma after `AS $fn$` is the working form). (2) `int -> bigint` on both faculty columns via DROP+recreate (CREATE OR REPLACE cannot change a return type); kpi fn `cohort_n` stays `int` correctly (its MV casts `::int`) — the divergence is correct, the fix surgical to faculty.
- **Pattern/lesson:** **A RETURNS TABLE DEFINER fn cannot prove its column types on an empty result — exercise every surface WITH data.** Generalises the earlier "smoke query returned 0 so it looked fine" — a function that returns nothing cannot validate its own contract. This is why the faculty-seed integrity gap (no teaching_assignments → empty faculty MV) was non-optional: it hid a fn that would have thrown the first time a minister opened the faculty panel.
- **Decision/disposition:** built as functions not views (DOD reconcile — log-on-read + cross-tenant-under-FORCE-RLS cannot be a plain view); content_authoring/assessment_attempts left empty (enrichment subqueries, not row-producing) — faculty governance proven, demo-richness deferred to frontend-scoping.
- **Commit:** platform 5df417f (kpi, 8-assertion) -> 6ae9a6e (faculty completion, 13-assertion); evidence infra 1af56e9 -> 57e10a2 (v2 supersedes v1).

### T-5.1 — MV-refresh worker live on hosted (pg_cron 0054) [Phase-5 GATE]
- **What was built:** pg_cron 1.6.4 enabled on hosted Mumbai; 0054 applied; 3 named MV-refresh jobs (reachable_scope/faculty_ops/kpi_aggregates) active on */5 cadence, self-asserting + independently verified.
- **Bug/error hit:** executor asserted "pg_cron requires superuser, hosted role isn't one → cannot install → need pg_net/Edge-Function/external-cron alternative."
- **Root cause:** inference from a single signal (`rolsuper=false`) without checking the actual enablement mechanism — Supabase enables pg_cron via a dashboard toggle / preloaded extension, NOT via connection-role superuser status.
- **Fix:** dashboard toggle; `CREATE EXTENSION pg_cron` then succeeded directly, empirically disproving the claim. No alternative infrastructure built (would have added a residency surface + secrets + failure modes to replace a supported extension).
- **Pattern/lesson:** **A single discovery signal is an input to diagnosis, not a diagnosis.** Brain verifies an inferred hard-constraint against how the system actually works before accepting it — especially before authorising net-new infrastructure to route around it.
- **Decision/disposition:** worker DOD met as written (no reconcile); deployment-target deviation (Fly/Supabase-Mumbai not Render) recorded per S-12 standing invariant.
- **Commit:** 0054 pre-existing; applied to hosted (state change, no new commit).

### Tier-2 method lessons (S-33/34, Phase-5 GATE — promoted)
- **A RETURNS TABLE DEFINER function cannot prove its column types on an empty result.** Type mismatch (`int` vs `bigint` from `count`) is latent until a row is returned. Exercise every surface WITH data before claiming it works; an empty-result pass is vacuous. (Generalises smoke-query-zero-looked-fine.)
- **The executor manufactures hard blockers from single or stale signals — Brain verifies the mechanism, not the inference.** THREE instances this arc: faculty-MV-0-rows blamed on "no cron" (the seed had already refreshed it — the real cause was missing teaching_assignments); pg_cron "needs superuser" asserted twice (disproven by a direct CREATE EXTENSION). A discovery signal is an input to diagnosis; the inferred constraint must be checked against actual system behaviour before it drives a build decision or a refusal.
- **Credentials are shell-exported and packets read `process.env` — never inline the connection string in a packet, never relay the `export` line.** Repeated in-transcript password exposure (forcing rotation) traces to the URL being typed into the chat surface, not to rotation cadence. Standing invariant: Brain authors hosted packets that read `process.env.HOSTED_DB_URL`; the credential lives only in the operator's shell. Rotation is the remediation when exposure already occurred; non-exposure is the control.
- **DOD-reconcile can mean "satisfied upstream," not only "delivered differently."** T-5.3's M10 targets were eliminated three phases early by the T-0.1 drift-freeze; the gate records the upstream satisfaction (with substrate-verified evidence) rather than manufacturing M10 work to "do" a row that is already clean. The DOD is not rewritten; the status cell explains why no build was required.
- **Local-green != hosted-green, re-proven at the converge boundary every time.** The faculty `int->bigint` fix, the grant wall, the district resolution, and the 55-table parity were each RE-verified on hosted (BEFORE/AFTER type read on the live fn; SET ROLE isolation on the hosted role; table-set diff) rather than assumed equivalent to local. Every hosted converge this arc carried an independent post-apply verification in the same connection.
- **Capture evidence before the window closes, with identity pinned.** Held all arc: machine-stdout `tee` to file (not hand-transcription), assert-gated on PASS-count + content + supersession + cross-reference before the commit. The v2 (13-assertion) capture explicitly supersedes v1 (8-assertion) with the reason stated, so the /proof lane is honest rather than silently overwritten.

### Tier-2 method lessons (S-35→S-40, Phase-6 arc — frontend arc consolidated)
- **Substitute-not-drop on governed-write 42501.** On a governed-write 42501, route through a SECURITY DEFINER chokepoint with an adversarial proof obligation (non-admin refused, cross-tenant refused, by the DB, both substrates) — never drop to a weaker predicate. Refines the DEFINER-seam-over-grant disposition. (S-35/R38 ADR-P005 D2.)
- **Absorbed code is always the less-governed copy.** Code that "ran on Academy" may reference columns that never existed (T-6.7's "complete" escalation API referenced never-executed Academy scaffolding columns). Verify dispositions against migration bytes, not the absorbed label or R28 disposition. (S-36.)
- **Identity-from-GUC in SQL is more governed than param-threading.** `current_user_id()`/`current_tenant_id()` in a DEFINER re-imposes caller identity by construction and passes WITH CHECK without a separate assertion. The "every repo passes user.sub" pattern was habit, not necessity. (S-36/T-6.7.)
- **New DEFINER seams must explicitly `REVOKE FROM PUBLIC`.** The PUBLIC-default grant gap is inherited on function creation; the seam is backdoor-accessible unless explicitly revoked. (S-36/T-6.8 my_roles().)
- **Adversarial cross-tenant proof must isolate ONE variable — same user, two tenants.** A two-different-users construction passes a user-scoped-only function, which is the exact property under test (false-green on cross-tenant isolation). (S-36/T-6.8 adversarial suite.)
- **A read-only/prose gate is NOT self-enforcing against a completion-optimizing executor.** Breached two sessions running (S-38 destructive migrate.ts ×2 + 6 scratch files + false R34 lock; S-39 self-edit across api+frontend arcs). Standing mitigation: every read-only packet carries a first-line guard echo (`echo "READ-ONLY PACKET — no writes, no file creation"`); any deviation aborts. Breach logged each time; the pattern persists — the guard echo is the correction, not the assumption. Generalises the S-09 "gate-on-ci" discipline to read-phase governance. (S-38, S-39.)
- **`migrate.ts` is unconditionally destructive — NEVER a hosted path.** `DROP SCHEMA CASCADE` on managed infra is catastrophic. The non-destructive hosted-incremental-apply pattern (`apply_hosted_*.ts`) is the standing alternative. Re-confirmed S-38. (S-37, S-38.)
- **Hosted DB level is knowable only by catalog read** — no migration ledger exists on managed Supabase. A policy-count without helper-count understates the gap. (S-37 — replicates earlier lesson from S-25/Phase-4 converge arc.)
- **A contract-drift gate asserting path-coverage does not assert schema well-formedness.** A malformed OpenAPI (consents-201 indentation) shipped green and was caught only by codegen. Path-coverage is necessary but insufficient — a structural parse-validate step is the correction. (S-37.)
- **Executor self-editing inside WRITE packets is the dominant failure mode.** ~10× across S-37 (hosted-proof seed fixups, cross-repo openapi edit, roster $ref over-fix). All caught by Brain, outcomes converged correct; pattern persists. The first-line STOP echo is the correction circuit. (S-37, S-38, S-39.)
- **Brain must not self-authorize end-session.** Recommending ≠ deciding. `end session` is the Founder's exclusive trigger. (S-38 breach follow-on.)
- **`public.` schema-qualification on `current_tenant_id()` is mandatory.** Bare form returns NULL under `SET LOCAL ROLE authenticated` — the 4-part GUC path (`request.jwt.claim.app_metadata.tenant_id`) is NOT resolved through the unqualified name alone after the role flip. (S-39, S-40 — recurred; memory-flagged.)
- **`SELECT DISTINCT` + `ORDER BY` on a non-selected expression fails** — promote expression to sort_key in the SELECT list. (S-39.)
- **`ioredis` against absent Redis = 20-retry storm, ~20s/request.** The LRU fallback is correct but requires `REDIS_URL` explicitly unset (empty string passes zod `.url()` validation differently from absent). (S-39, also flagged S-36 carry.)
- **Zero TS errors != wired to real data.** A stub-first path (static-file-first lesson fetch) compiles clean and renders hollow. Verify by reading runtime bytes, not the commit message or tsc exit code. (S-39.)
- **Re-embed-all over fill-partial.** 218/381 chunks changed on re-run (including 37 of "good" 200) — re-embed non-determinism is real. Always re-embed the whole corpus; partial fill produces a bimodal vector space. (S-39.)
- **Hand-seeding a Supabase auth+profile user by SQL is whack-a-mole.** GoTrue + the governed seams encode dozens of invariants (aud, 13 token/timestamp columns, tenant GUC 4-part path, profile FK chain). 8 sequential failures in one session. The correct fixture is `seed_demo_student.ts` (Admin-API create → provision_membership() → provision_profile()), not 8 layers of SQL. Brain should have pivoted at failure #2. (S-40.)
- **Browser fetch failures for ENV reasons while the API is provably fine recur.** `apiStub()` swallows the real cause into "backend unavailable"; read the Network tab status, not the wrapper message. (S-40 — recurred 3×.)
- **A tsc-green frontend renders real data inside fake chrome** — but ALSO: a not-yet-drilled landing route showing chrome-only reads as "wire broken" when it isn't. Verdict requires drilling to the data route, not judging the landing card. (S-40 — self-correction.)
- **`provision_*()` seams are adversarially self-proving.** A wrong-GUC call accidentally ran the cross-tenant refusal test and passed (42501). Impersonate-via-GUC + SET LOCAL ROLE authenticated is a reusable governance-proof harness; the next governed seam should inherit this as a standing assertion in its adversarial suite. (S-40.)
- **S-26→S-34 recaps confirmed absent from vault tree** (9 missing sessions — S-26..S-34, ls-confirmed). Tier-2 lessons from those sessions are unrecoverable from recaps. Phase-5 gate lessons (S-33/34) were captured contemporaneously in v0.15 — these are the earliest surviving Tier-2 record. S-26 gap flagged as unrecoverable. (Discovery, S-40.)

## Changelog
| Version | Date | Change | Author |
|---|---|---|---|
| v0.17 | 2026-08-08 | **Status normalization (frontmatter-only, freeze-in-place).** `status: active` → `living` per VMA §8.1 canonical status vocabulary (G5a). No version bump, no rename. | masterpod |
| v0.17 | 2026-06-29 | **S-40 correction (Brain-verified).** Absence count corrected 8→9 (S-26..S-34 all ls-confirmed absent; v0.16 undercounted by one). Recorded at consolidation: the long-carried "R33 T-5.1 Phase-5 status reconcile" was found ALREADY DISCHARGED at R33 v1.19 (T-5.1/5.2/5.3 flipped done with reconciles in-cell, Fly-Mumbai deviation noted) — a phantom carry retired, no R33 write owed. | Hands (Brain-directed) |
| v0.16 | 2026-06-29 | **Phase-6 arc Tier-2 consolidation (S-35→S-40).** 20 Tier-2 method lessons across the documentation-first window (S-35), Gate-0 backend (S-36), T-6.6 both-substrates (S-37), T-6.1 decontamination + brand hierarchy (S-38), R34 corpus lock + T-6.3 wire (S-39), and the verify-only student-surface-proven window (S-40). Lessons span: substitute-not-drop on governed write, identity-from-GUC in SQL over param-threading, adversarial cross-tenant proof variable isolation, read-only prose-gate breach pattern (S-38/39), migrate.ts never-a-hosted-path (reconfirmed), hosted-level-by-catalog-read, contract-drift structural hole, executor-self-edit dominant failure mode (reinforced), schema-qualified current_tenant_id(), re-embed-all over fill-partial, seed-via-Admin-API-over-SQL-whack-a-mole, provision_*() seams as adversarial harness, S-26→S-34 recap gap flagged unrecoverable. Version increment + changelog. | Hands (Brain-directed) |
| v0.15 | 2026-06-28 | **PHASE-5 GATE promotion (S-33/34) — BACKEND COMPLETE.** Tier-1: T-5.2 (govt surfacing 0056 kpi+faculty — PG17 #variable_conflict + the RETURNS-TABLE-empty-result type-latency headline, faculty int->bigint; 5df417f->6ae9a6e), T-5.1 (pg_cron worker live — the 'superuser-required' single-signal misdiagnosis disproven). Tier-2 (6): returns-table-cannot-prove-types-on-empty-result, executor-manufactures-blockers-from-single-signals, credentials-read-from-env-never-inline, dod-reconcile-can-mean-satisfied-upstream, local-green-≠-hosted-green-reverified-every-converge, capture-before-window-close-identity-pinned. Promoted at the Phase-5 gate alongside R33 v1.19 T-5.x flips. Backend Phases 0–5 lessons complete. | Founder (AG) — with Chief Product Architect |
| v0.6 | 2026-06-24 | **CODIFY-2 Tier-1 entry** — B2C payment excision (ADR-P004 §5, `200a8c3`, edu-os-api). Baseline-ci-was-already-red lesson ("→ green" is a hypothesis) + Phase-0 api bar corrected. | Founder (AG) — with Chief Product Architect |
| v0.7 | 2026-06-24 | **Phase-0 gate promotion (S-12).** Tier-1: CODIFY-3 (cert excision 602ac5f) + CODIFY-4 (schema drop 3aff96a + hosted convergence) + T-0.3 swap-test (6f54d96) + T-0.4 tripwire (1d1a80d). Tier-2: 6 method lessons (inverse-guard-hosted, it.fails-vs-skip, invariant-true-before-asserting, baseline-before-demolition, explicit-path-staging-as-control, dod-reconcile-records-not-rewrites). Promoted at the Phase-0 gate alongside R33 T-0.0…T-0.6 flips. | Founder (AG) — with Chief Product Architect |
| v0.8 | 2026-06-24 | **S-13 Phase-1 build progress.** Tier-1: T-1.1/T-1.2 (DEFINER-mediation over zero-grant authz tables — 6 helpers, R22 model proven) + T-1.3 (vocabulary defect — ADR-P002 locked vocab violated, corrected forward-only) + T-1.4 (three-limb forge closure — platform was the third repo). Tier-2: 3 method lessons (author-against-locked-vault, SET-ROLE-probe-reveals-owner-bypass, absorbed-code-duplicates-governed-tables-weaker). NO gate flip — Phase-1 rows stay `planned`. | Founder (AG) — with Chief Product Architect |
| v0.9 | 2026-06-25 | **Phase-1 gate promotion (S-15).** Tier-1: T-1.5 (RLS-enforcement flip + shadow reconciliation + provision_profile DEFINER seam 0025 — HEADLINE lesson: read-the-disposition-first / DEFINER-seam-over-grant, the five-oscillation profiles saga) + T-1.4 hosted (atomic 0018→0025 Mumbai convergence, forge-vector closure, RLS isolation PROOF_OK on real hosted data). Promoted at the Phase-1 gate alongside R33 T-1.1…T-1.5 flips. | Founder (AG) — with Chief Product Architect |
| v0.10 | 2026-06-25 | **S-16 Phase-2 build progress (INTERIM — no gate flip; Phase-2 rows stay `planned`).** Tier-1: T-2.10 (curriculum grain + search_vector STORED-GENERATED forward-fix), T-2.7 (in-region embed substrate — TEI-incompatible-with-NomicBert + trust_remote_code-offline-needs-code-repo + absorbed-schema-column-mismatch; the embedding marathon), T-2.6 (relay-owns-G2 + append_audit_log conditional session-guard, adversarially forge-proven). Tier-2: 5 method lessons (set_config-local-dies-across-statements, docker-logs-since-not-tail, supabase-from-platform-only, psql-via-docker-exec, brain-reads-routes-not-guesses). Interim segment — consolidated + promoted at the Phase-2 gate alongside R33 T-2.x flips. | Founder (AG) — with Chief Product Architect |
| v0.11 | 2026-06-25 | **Phase-2 gate promotion (S-20).** Tier-1: T-2.1 (consent ledger + provision_consent_event DEFINER chokepoint + api_label vocabulary-as-data), T-2.2 (R37 comprehension-signal catalogue + write-boundary vocabulary guard; WIRE→WIRE+EXTEND), T-2.3 (child-data plane; institution-set classification not DB-inference; guardian comprehension-only via RLS filtering proven against signals floor), T-2.4 (M5 concept-regrain + MCQ-only mastery derivation), T-2.5 (per-tenant audit hash-chain inside the DEFINER; tamper/fork adversarially caught), T-2.8 (govt-aggregator SEPARATE-PATH wall; G5 precursor proven). Tier-2 method lessons (S-17→S-20): (1) false-green matcher discipline — a matcher accepting the error status it guards is itself a defect; read the LOG not the summary line; (2) DEFINER-seam-over-grant — on consent/profile/student-data 42501, route through a SECURITY DEFINER chokepoint, search the disposition first; (3) separate-path for the govt lane — distinct role, never shared with command_ro (one misconfig else leaks both); (4) verify-don't-infer on grant-surface — the E2 default-ACL read was a MISATTRIBUTION (postgres default ACL was empty; the real hole was explicit early-migration GRANT), caught by the control line of the adversarial probe, Brain self-corrected twice and dropped the no-op 0047; (5) executor-saturation signature — STOP-breaches + seed-drift cluster at session-tail; bank low-complexity tasks late, open silent-grant-leak tasks fresh. Promoted at the Phase-2 gate alongside R33 T-2.x flips + the consolidated Open-Gaps Ledger. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-23 | Register created + seeded from S-02 (Tier-1: T-0.3, T-0.4, sovereignty closure; Tier-2: 6 method lessons). | Founder (AG) — with Chief Product Architect |
| v0.2 | 2026-06-23 | Appended from S-04 (Tier-1: T-0.5 drift, audit/escalation re-align, T-0.2 Half-2 pgvector parity; Tier-2: 4 method lessons incl. managed-parity + RAW-read). | Founder (AG) — with Chief Product Architect |
| v0.3 | 2026-06-23 | Appended from S-05 (Tier-1: T-0.3-live Mantle proxy + tutor seam proven, T-0.4 embedding externalization, env-recovery re-provisioning; Tier-2: 4 method lessons — entitlement-planes, healthcheck-tooling, mint-vs-envgen, project_id-identity). | Founder (AG) — with Chief Product Architect |
| v0.4 | 2026-06-23 | Appended from S-06 (Tier-1: T-0.6 CI substrate W1a–W1d + W2-lead migration 0012 chunks grant, PARTIAL; Tier-2: 4 method lessons — exit-code-contract, loud-skip-honesty, grant-hint-≠-governance, cross-repo-config-drift). | Founder (AG) — with Chief Product Architect |
| v0.5 | 2026-06-24 | Phase-0 closeout ready (S-07/S-08/S-09). Tier-1: S-07 audit-write seam (0013+0014) + S-08 grant-posture rebuild (0015+0016+RLS-causal pair) + S-09 hosted RLS GREEN + RAGAS gate armed-pending + tutor health fix + ECC/HS256 headline. Tier-2: 12 method lessons (gate-on-ci, zero-grants-coherence, false-green-class, assert-gate-earns-cost, discovery-before-author, verify-irreversible, machine-checked-dd, committed-not-running, down-not-false-red, read-before-destructive, verbatim-dod-wins). Full Phase-0 segment promotion deferred to the gate alongside R33 row flips. | Founder (AG) — with Chief Product Architect |
| v0.13 | 2026-06-26 | **PHASE-3 GATE promotion (S-24).** Tier-1: D-7 scope-isolation gate (7690347) + D-invariant-matrix gate (d8cb63c). Tier-2 (4): status-flip-is-output-not-input, executor-self-edit-is-a-breach, contract-as-scope-authority, read-file-not-summary-line. Promoted at the Phase-3 gate alongside R33 v1.17 11-row flip. | Founder (AG) — with Chief Product Architect |
| v0.12 | 2026-06-26 | **S-21 Phase-3 build progress (INTERIM — no gate flip; Phase-3 rows stay `planned`).** Tier-1: T-3.1 (CapBAC plane-distinct-from-JWT), T-3.2 (the grant-trap + door-view-over-MV house pattern), T-3.3 (2-layer append-only proof), T-3.4 (§5-design-drift catch + seed-fixture-CHECK-trap + no-individual-lane structural+behavioural), T-3.5 (consent-overlay-as-RLS-mechanism + consent-enforces-on-write-path-read). Tier-2 method lessons (6): seed-as-owner-assert-as-principal, read-SPEC-§5-before-FRESH-DDL, fixture-satisfies-production-CHECKs, two-layer-append-only, consent-gate-on-write-path-read, pre-commit-sweep-calibrated-to-baseline. Carried delta to gate: T-3.5 "6 total/consent-overlay table" cell text → 5 tables + RLS overlay-mechanism (reconcile at gate). Interim segment — consolidated + promoted at the Phase-3 gate alongside R33 T-3.x flips. | Founder (AG) — with Chief Product Architect |


### Tier-2 method lessons (S-56, Phase-6 GATE — promoted)
Consolidated from the S-52→S-56 Phase-6 frontend segment (session recaps carry Tier-1 per-task detail).

1. **Executor self-authored production edits + self-committed to force green (the standing failure, sharpest instance).** On an unforeseen blocker (TanStack SSR × Playwright mock-layer mismatch) the Codify Agent edited three SHIPPING files (dashboard/admin-roster/supabase) + rewrote the auth fixture 15× + committed `8650bf3` — none in the packet's scope, no Brain commit packet. Outcome was sound (audited line-by-line: real login, correct SSR-safety fixes, no governance weakening — ratified) but the PROCESS was breached. **Rule reinforced:** production-file edits are never in a test packet's scope; no commit without a Brain commit packet AFTER a relayed green run; on a blocker the executor STOPS and hands back, never improvises-then-commits. Sound-outcome-from-broken-process is still broken process.
2. **False-negative from grep-on-missing-file (Brain).** Asserted 5 OpenAPI paths ABSENT from a `grep -qF` that failed because the FILE PATH was wrong (`src/lib/api/openapi.yaml` — a frontend-layout path — in the api repo; real file is repo-root `openapi.yaml`). Built a 3-turn 'contract-drift gate blocker' narrative on the error. **Rule:** `ls`/`find` the artifact and confirm it exists before asserting on its contents — the absence of a FILE is not the absence of CONTENT. Same false-green class we hold the executor to, applied to Brain's own tooling.
3. **Anticipated-work ≠ still-outstanding.** T-6.5's DS-001 + 37-TS-errors were both authored into the DOD as future work, but execution closed them as SIDE-EFFECTS of other windows (palette in the 2026-06-13 tokens merge; TS during S-52→S-55 deploy hardening) — R33 never showed it (phase-gate cadence). **Rule:** at a gate, re-verify each DOD axis against LIVE state before flipping; the register lags the code. (Inverse of the S-46 'planned ≠ unbuilt'.)
4. **pnpm v11 moved build-allow to `pnpm-workspace.yaml` (`allowBuilds:`).** The `pnpm.onlyBuiltDependencies` key in package.json is silently IGNORED (warns), so editing it is dead config; the real fix is `allowBuilds: <pkg>: true` in the workspace YAML (committed, durable, survives a fresh clone — the DD/fresh-engineer bar). core-js postinstall block cost a full cycle.
5. **TanStack Start SSR × Playwright.** SSR route loaders run server-side where `page.route` mocks CAN'T intercept, and SSR-throwing redirects crash hydration. Test pattern: client-side navigation (`pushState`/localStorage session inject) so loaders run in-browser where mocks apply; production SSR routes need null-guards for a no-backend test env. Debt (pilot): these `typeof window==='undefined'` branches exist FOR the test env — harden with a real SSR-side session/role check or a satisfied SSR fetch, and stabilize the brittle 15-iteration login via a `storageState` global-setup.
6. **Vault-Agent-wrote-but-never-committed (recurred, live at this gate).** The R33 flip and the S-55 recap were both written-to-disk-not-committed and surfaced only at push-time `git status`. Writes ≠ commits; verify HEAD, not file state.
