---
type: session-recap
session_id: S-30
date: 2026-06-27
stage: 3 (Development)
phase: Phase-5 (T-5.1 carries — main reconcile + hosted corpus convergence + pipeline exoneration)
predecessor: S-29
status: locked
version: v1.0
owner: Anand Ganesan (Founder & MD)
classification: Internal
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"
  - "[[Session-Recap-2026-06-27-S29-r34-corpus-clean-tenant-isolation]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-06-27-S30-main-reconcile-hosted-corpus-pipeline-exoneration.md
tags: [session-recap, edu-os, stage-3, phase-5, main-reconcile, isolation-gate, hosted-convergence, corpus-density, r34]
---

# Session Recap — S-30 — Main-only reconcile + hosted corpus seeded + pipeline exonerated (grounded-turn blocked on corpus density, NOT defect)

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only — none this window).
> R36 owns build-provenance. This recap owns the live ledger + decisions + resume pointer for THIS window.
> Recap overrides memory on any volatile-state conflict.

## 1. RESUME-HERE (next window opener)

**Next action — CORPUS EXPANSION to unblock the grounded-turn capstone.** The entire infra stack is
proven consistent end-to-end (model, corpus, query-path all byte/cosine-identical local↔hosted Mumbai).
The grounded-cited turn does NOT yet exist — blocked NOT by any defect but by **corpus density**: 2
chapters / 68 chunks is too sparse for two-source grounding, so the gate *correctly* abstains on most
queries (ALU query → 1 chunk @ 0.836, cliff to 0.62). The fix is **seed the remaining chapters of
`class11-cs.md`** (18 chapters exist; 2 seeded) through the same proven pipeline → re-run the ALU turn →
expect real multi-source grounding → THEN the capstone exists. Own STEP-0: confirm `class11-cs.md` full
chapter inventory, run the chunker over Ch3–18 (boundary gate must hold — §-vacuum guard), embed
sequentially (≤50 batch), seed hosted via the proven `seed_hosted.ts` copy pattern OR re-run ingestion.

**In flight / paused:** none — window banked clean, all trees clean, all commits pushed.

**NOT to be done (ruled this window, hold the line):** do NOT lower `minChunks` 2→1, do NOT lower
`COSINE_FLOOR` 0.75→0.62. Both launder thin corpus through a laxer gate = S-29 false-green class. The
gate is correct; the corpus is thin. Fix the corpus, never the gate.

## 2. HEADs at close

- **tutor `f634f8d`** (main — isolation gate + vitest .env loader, atop `b1e0990`). **development branch RETIRED** (local + origin deleted). Now single-branch main-only, uniform with the other 4 repos. Deployed live as Fly **v6**, bom, private-only.
- platform `51a4d7e` (pushed origin/main) + **uncommitted `pipeline/ingest/seed_hosted.ts`** (NEW demo-seeding utility — typechecks clean, NOT yet committed; commit or carry next window). Note: this is a demo-copy tool, NOT the canonical R34 ingestion path (`chunk.ts`/`upsert.ts`).
- api `fd55dd0` · infra `e8e49f2` · frontend `6ca2048` (all unchanged this window, all main, all synced)
- Code repos remote-backed at quintt-mindfleet/edu-os-*. **Hosted Mumbai DB (`qniqpsjebxeiahpgswcn`): corpus SEEDED** — full curriculum tree (1 source / 2 chapters / 62 sections / 68 chunks) under tenant `db123b0f`, byte-identical to local, vectors intact (768-dim, integrity-asserted).

## 3. Decisions & Ratifications (this session)

- **MAIN-ONLY DEPLOYMENT — founder ruling.** All deployment happens through `main` exclusively. Retired the `development→main` carry by *promoting* it from cleanup to prerequisite gate. Brain guardrail attached: "reconcile to main" = main becomes the *verified deployable truth* (merge → build + proof green → push → deploy), never a blind fast-forward.
- **Tutor topology — single-branch main-only (Brain's call).** tutor had no `main` at all (genesis-to-R34 single-line on `development`). Brain *created* main at `b1e0990`, retired `development` entirely (local+remote) rather than keep a two-branch model — uniform with the other 4 repos, kills the standing carry permanently. Founder did not countermand; development deleted.
- **Isolation gate is now AUTOMATED + COMMITTED (Brain's call, built this window).** The S-29 four-check isolation proof was ad-hoc (3 curls + manual DB query) and evaporated — never committed. Brain built `src/retrieval/db.context.integration.test.ts` testing the PRODUCTION `withTenantContext()` seam (not the `seedAuthClient` helper), as main's certifying gate. Green on BOTH local and hosted Mumbai.
- **Hosted was EMPTY, not contaminated (ledger correction).** S-29's RESUME-HERE said hosted carried the dirty 246-chunk corpus. False — hosted was schema-only/zero-seed all along (consistent with S-27/S-28). No destructive reseed needed; seeding was additive into emptiness.
- **Seed by proven-bytes COPY, not re-ingestion (Brain's call).** Authored `seed_hosted.ts` to copy the clean local curriculum tree (5 tables, FK-ordered, vectors read ::text → written ::vector, idempotent, count + vector-integrity asserts) rather than re-run ingestion against the private Fly embedder. Sidesteps the embedder-private-network problem; copies the exact proven 68 chunks.
- **Grounded-turn is NOT proven, NOT abandoned (Brain held the line 3×).** The capstone turn ABSTAINED (1 chunk < minChunks=2). Brain rejected the executor's repeated "correct abstention / pipeline works / policy choice" framing AND the minChunks/floor-lowering options. Root cause localized by a 4-step diagnostic to **corpus density**, not defect.

## 4. The pipeline-exoneration diagnostic chain (DD-grade artifact)

A four-read chain that controlled every variable and proved the infra is sound, isolating the gap to corpus size:
1. **Index exonerated** — hosted HNSW byte-identical to local; exact-scan self-probe returned 10 chunks >0.75. Not the index.
2. **Model exonerated** — LiteLLM `embedding-default` embed of a chunk's own text (`search_document:` prefix) → cosine **1.0000** vs stored vector. Same model, same pipeline, corpus seeded with correct doc-prefix.
3. **Query-path exonerated** — local embed-server (`:7997`) vs hosted LiteLLM, same query string → cosine **1.0000**. Identical query embeddings.
4. **Conclusion** — corpus is byte-identical, model identical, query-path identical, gate correct. The "5 chunks local vs 1 hosted" was an **S-29 contamination artifact**: the 180 spurious §2.9.9 chunks inflated local retrieval count. On the clean 68-chunk corpus, "What is an ALU" genuinely has 1 strong match. **The clean corpus correctly reveals it is too thin for two-source grounding.**

## 5. Patterns & Operating Lessons (→ R36 Tier-2 at Phase-5 gate)

- **Liveness assertion OUTSIDE `describe.runIf` is the anti-false-green pattern.** The isolation gate's liveness check (`expect(checkDb()).toBe(true)`) sits outside the skip guard, so a skipped isolation proof reads RED, not a quiet `↓ skipped`. This caught the suite-wide false-green: `vitest run` never loaded `.env`, so all 37 reasoner integration tests had been *silently skipping* under bare `npm test`. Fixed via zero-dep `vitest.config.ts` (.env loader mirroring the native `--env-file` convention) → 37/37 now execute live.
- **"A3 anti-superuser" is the load-bearing isolation assertion.** Row-count negatives (A reads own, B sees 0) pass even on empty-B data with RLS off. The assertion that catches the S-29 owner-bypass class directly is `current_user='authenticated' AND is_superuser='off' AND rolbypassrls=false` *inside* the tenant context. Without it, the gate is the same false-green shape as every prior "isolation proven" artifact.
- **The gate firing ≠ the system working.** Executor called the abstention "correct, pipeline works." Overruled: a tutor abstaining on a question whose answer fills a titled section in the seeded textbook is failing to ground on material it contains. The gate is correct *on its input*; the input (1 weak retrieval) is the problem. Distinguish gate-correctness from system-success.
- **Lowering the gate to pass a query is the recurring false-green (3rd appearance this window).** minChunks 2→1, COSINE_FLOOR 0.75→0.62, "accept abstention as policy" — all variants of laundering thin corpus through a laxer governance bar. Held the line each time. The legitimate paths are corpus density + golden-set floor calibration (R34 §11, owed) — never relaxing the invariant.
- **Read-the-file-not-the-summary, applied to deploy artifacts.** Brain authored the turn against `/tutor/turn` (the route *declaration*) without reading the mount point — it's `app.use('/v1', ...)` → `/v1/tutor/turn`. A 404, caught and corrected. Same class: the route prefix lives in the bootstrap, not the controller.
- **Key-match must derive public-FROM-private, not compare public-to-deployed.** Brain asserted the G1 keypair matched off a public-key text comparison and was wrong — `~/edu-os-g1-private.pem` is a DIFFERENT pair; the deployed key's private half is `/tmp/g1_priv.pem`. The correct check is `openssl pkey -pubout` on the private key. A 401, caught and corrected.
- **Diagnose to exoneration before authoring a fix.** Resisted authoring a re-seed on the executor's unproven "different model" guess. The 4-step chain proved model+query identical, so a re-seed would have fixed nothing. Control every variable before touching the SSoT.

## 6. Anomalies & Drifts Surfaced

- **D — Suite-wide false-green (37 tests).** `vitest run` never loaded `.env` → every `runIf(checkDb())` block silently skipped under bare `npm test`. Closed via `vitest.config.ts`. The isolation gate's liveness assertion is what surfaced it. DD weight: tests believed-passing were not-running.
- **D — Grounded-answering blocked by corpus density (NOT defect).** 2 chapters / 68 chunks is too sparse for two-source grounding. The clean pipeline correctly abstains. This is a corpus-scope reality, not a bug — but it means the *answer-when-grounded* half of the demo does not yet exist (only the *refuse-when-thin* half is proven). Vision-adjacent: the minister demo needs both halves; the grounded half needs denser curriculum.
- **D — `seed_hosted.ts` uncommitted on platform.** Authored + typechecked, used to seed hosted, but not committed. Commit-or-carry decision owed next window. It is a demo utility, not canonical ingestion — flag so it's not mistaken for the R34 path.

## 7. Open Threads

- **CREDENTIAL ROTATION — #1 URGENT (escalated from S-29 carry).** Hosted DB password, LiteLLM master key (`sk-72b3...`, used live this window), service-role key, JWT secret — all exposed plaintext in this window's shell I/O. Rotate ALL before any wider exposure. Was "rotate when convenient"; now top of queue.
- **`/tmp/g1_priv.pem` fragility.** The ONLY copy of the live Fly-deployed G1 private key lives in `/tmp` — lost on reboot. Move to a durable location before next reboot. (`~/edu-os-g1-*.pem` is a DIFFERENT, non-deployed pair.)
- **Corpus density** — the grounded-turn blocker. Seed Ch3–18 to unblock the capstone (the RESUME-HERE arc).
- **0.75 COSINE_FLOOR still PROVISIONAL** — R34 §11 golden-set sweep owed for a permanent governance constant. This window's ALU result reinforces the need: the floor was pinned on a (contaminated) local corpus; it needs many-query calibration, not one.
- **`seed_hosted.ts` commit-or-carry** on platform.
- **R34 v0.1→v1.0 lock owed** (carried from S-29) — fold the chunker boundary invariant in as an explicit ingestion contract.
- **S-26 recap** — confirm presence in vault tree (carried; S-27/28/29 confirmed present this window via recap search).
- Carried, non-blocking: Bedrock-bearer rotation; R35 + figure generation (demo-polish); R26/R27 counsel; R29 §4.4 reconcile; GAP-23/25/27/31.

## 8. R33 / R36 status

No R33 row flips (no phase gate reached — Phase-5 still open; T-5.1 carries advanced but not gate-closed). **Brain owed @ Phase-5 gate:** R33 T-5.1 status flips (record: main-only deploy ruling, isolation gate committed+green both substrates, hosted corpus seeded, Fly-Mumbai-not-Render deviation — DODs unrewritten) + R36 Tier-2 consolidation (S-26/27/28/29/30 — Fly/deploy/secret-audit/Path-A/main-reconcile/false-green-suite/pipeline-exoneration/corpus-density lessons).
