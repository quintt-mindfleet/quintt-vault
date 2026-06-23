---
title: "Edu OS — Lessons-Learned Register"
type: vertical-kb
status: active
version: v0.4
last_updated: 2026-06-23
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

---

## Changelog
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-23 | Register created + seeded from S-02 (Tier-1: T-0.3, T-0.4, sovereignty closure; Tier-2: 6 method lessons). | Founder (AG) — with Chief Product Architect |
| v0.2 | 2026-06-23 | Appended from S-04 (Tier-1: T-0.5 drift, audit/escalation re-align, T-0.2 Half-2 pgvector parity; Tier-2: 4 method lessons incl. managed-parity + RAW-read). | Founder (AG) — with Chief Product Architect |
| v0.3 | 2026-06-23 | Appended from S-05 (Tier-1: T-0.3-live Mantle proxy + tutor seam proven, T-0.4 embedding externalization, env-recovery re-provisioning; Tier-2: 4 method lessons — entitlement-planes, healthcheck-tooling, mint-vs-envgen, project_id-identity). | Founder (AG) — with Chief Product Architect |
| v0.4 | 2026-06-23 | Appended from S-06 (Tier-1: T-0.6 CI substrate W1a–W1d + W2-lead migration 0012 chunks grant, PARTIAL; Tier-2: 4 method lessons — exit-code-contract, loud-skip-honesty, grant-hint-≠-governance, cross-repo-config-drift). | Founder (AG) — with Chief Product Architect |
