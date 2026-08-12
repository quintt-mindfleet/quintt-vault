---
title: "Academy Platform Engineering — Session AP-S3 (2026-08-12 Infra Build-Out)"
type: session-recap
status: living
version: v1.0
last_updated: 2026-08-12
owner: ctopod (Engineering)
classification: Internal
vault_path: "Quintuple-KB/07_Operations/Session-Summaries/Academy-Platform-Engineering/Academy-Platform-Engineering-Session-AP-S3-2026-08-12.md"
session_id: AP-S3
session_dates: "2026-08-12"
tags: [session-recap, academy-platform, engineering, ctopod, certificates, launch-readiness, sarvam, llm, tutor-persona, infra-build-out, supabase, litellm, fly-io, governance-chain]
related:
  - "[[Academy-Platform-Engineering-Session-AP-S2-2026-08-10]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
---

# Academy Platform Engineering — Session AP-S3 (2026-08-12 Infra Build-Out)

> Session Recap — MindFleet Academy Platform — AP-S3 (Extended)

**Session ID:** AP-S3 (continued through infra build-out — recommend closing this thread's work under AP-S3 and opening AP-S4 for the next window)
**Date:** 2026-08-12
**Role:** Engineering / ctopod
**Scope:** Engineering (Backend/Grading/Certificates) → Launch-Readiness Discovery → Strategic Decisions (LLM/Voice) → Tutor Persona → Infrastructure Build-Out
**Frontend:** Explicitly untouched throughout — noted repeatedly, not a gap in this recap's scope.

---

## 1. Headline

Closed the AP-S2-identified certificate-integrity gap; ran a full repo-wide launch-readiness discovery; made and grounded the Sarvam AI decision; rewrote the tutor's persona layer against the actual product differentiation thesis; then stood up real, live infrastructure — Supabase (Mumbai), a multi-model LiteLLM gateway on Fly, and all three backend services (academy-platform DB, academy-api, academy-tutor) — and proved the entire production governance chain end-to-end with a real database row as evidence, finding and fixing two genuine architecture/schema bugs along the way.

## 2. Completed This Session (by phase)

### Phase 1 — Engineering close-out (B1/B2/B3)

- **B1:** Fixed capstone submission versioning + enrollment linkage (migration 0028)
- **B2:** Built assessor assignment + viva submission API (academy-api)
- **B3 — the actual gap-closer:** practitioner_issue() SECURITY DEFINER function (migration 0029) + certificate gating — closes the defect where practitioner/builder certificates could be issued with zero grading evidence. Adversarially verified (422 GRADING_INCOMPLETE with no evidence; 201 with real pass).
- PMO reconciliation: PL-E3-S3, AP-E4-S2, AP-E4-S3/AP-E7-S3 → Done, with Builder-tier AC amended to match actual behavior.
- Branch cleanup: all four repos (academy-platform, academy-api, academy-tutor, academy-infra) confirmed on main only — stale development/audit-remediation branches (all confirmed strict ancestors of main, zero unique commits) deleted, local and remote.

### Phase 2 — Repo-wide launch-readiness discovery

Found the picture inverted from assumption: academy-tutor was substantially built (44 real files, real RAG, real 4-stage governance pipeline) — I had wrongly flagged it as the biggest risk earlier; academy-infra was the real gap (2 commits, empty CI, no deploy config); payments were code-complete but unconfigured; RAGAS and contract-conformance CI were confirmed missing entirely.

### Phase 3 — Strategic decisions

- **Sarvam AI selected as primary LLM/voice candidate:** India-hosted inference confirmed, native LiteLLM provider confirmed (near-zero integration cost), pricing pulled and confirmed (~10x cheaper than Bedrock), voice (Saaras STT / Bulbul TTS) confirmed available for later.
- **BharatGPT deprioritized** — wrong architectural fit (full conversational platform, not a raw completions API for custom RAG orchestration).
- **Assessor-via-Admin:** confirmed this needs no new code — assessor_certifications already decouples certification from base role; certifying your own admin user is a one-row ops action.
- **Razorpay:** merchant account confirmed already available by user.

### Phase 4 — Tutor persona rebuild

- Discovery found all 6 prompt templates were interchangeable one-liners with no shared teaching philosophy, no persona charter (despite BUILD-TU-001 naming one).
- Wrote src/persona/charter.ts (TU-D1): identity, teaching philosophy (individualized, Socratic-where-appropriate, anti-chatbot voice guardrails), learner-context usage pattern.
- Rewrote all 6 templates to derive from the charter.
- Added learnerContext plumbing through PromptBuilder/GroundingService (ready to receive per-student data; wiring that pipeline is a separate future task).
- Committed to academy-tutor — but to the wrong branch (development); caught and fixed in Phase 5.

### Phase 5 — Branch discipline

Confirmed academy-tutor was the only repo on development; fast-forwarded to main, then found and deleted stale development/audit-remediation branches on the other three repos after confirming (via merge-base --is-ancestor) they held zero unique commits.

### Phase 6 — Infrastructure build-out (the bulk of this session)

- **Deploy-target gap found:** canon's locked SPEC-IN-001 §3 never assigned a deploy target to academy-api/academy-tutor at all. Decided Fly.io Mumbai (bom) for both, matching the org's existing pattern (Edu-OS sibling apps). Fly org slug is personal, not the dashboard display name quintuple-technology — cost real debugging time to discover.
- **Supabase:** Provisioned hosted project (Mumbai, ap-south-1, project ref dqveqtiypwbgvwromfhd). Linked via CLI (had to resolve a Keychain-token lookup issue). Pushed all 27 migrations clean, ran seed, verified real counts (rubrics=2, assessors=2, assessor_users=2) against the live hosted DB.
- **academy-litellm gateway — the hardest debugging arc of the session:**
  - OOM crash-loop resolved via 256MB → 1GB → 2GB (root cause: Bedrock provider init spikes ~870MB on first exercise)
  - auto_stop_machines="stop" reproducibly wedged the process on idle-stop→auto-start (stuck at interpreter boot, never binding to port) — fixed by setting auto_stop_machines="off"
  - Wrong LiteLLM config key initially (aws_bearer_token_bedrock doesn't exist) — root-caused via LiteLLM docs to the dedicated bedrock_mantle/ provider (AWS's OpenAI-compatible Bedrock endpoint, a distinct entitlement plane from classic bedrock-runtime)
  - Traced Mantle key provenance via vault session-recap discovery (Edu-OS precedent) — original 30-day dev key had expired; generated fresh, rotated twice after two separate transcript-exposure incidents (never repeat: secrets go into files directly, never typed into chat first)
  - Discovered the Mantle account has zero Anthropic Claude access — only open-weight models. Mapped bedrock-sonnet → zai.glm-5, bedrock-haiku → openai.gpt-oss-20b. Flagged real Claude access (classic Bedrock + IAM) as a separate deferred task, needed for an honest RAGAS baseline later.
  - All three models (bedrock-sonnet, bedrock-haiku, sarvam-105b) verified with real inference, not just health checks.
- **academy-tutor deploy:** fly.toml/Dockerfile/.dockerignore created; found and fixed a real bug (healthCheck() called LiteLLM's /health with no auth header, always reporting DOWN); deployed and verified UP.
- **academy-api deploy:** fly.toml/Dockerfile created — the Dockerfile uses BuildKit --mount=type=secret to clone the private @academy/contracts dependency without ever baking the GitHub PAT into an image layer. env.ts audited for boot-critical vars. Deployed successfully, /health green.
- **G1 signing key bug found and fixed:** academy-api was minting G1 tokens with a fresh ephemeral RSA keypair on every boot — meaning every restart silently invalidated all outstanding tokens. Generated a persistent RSA-2048 keypair, set as JWT_RS256_PRIVATE_KEY/PUBLIC_KEY on academy-api and G1_JWT_PUBLIC_KEY on academy-tutor.
- **Governance architecture bug found and fixed — the most important discovery of this phase:** academy-tutor had its own self-audit/self-escalation code POSTing to a nonexistent /v1/tutor/audit endpoint on academy-api, causing AUDIT_FAIL on every single turn — including ones correctly routed through academy-api's relay, which already performs G2 audit + G3 escalation authoritatively in its own transaction. Diagnosed via Edu-OS vault precedent ("relay is sole G2+G3 author, tutor is side-effect-free"). Stripped the tutor's self-audit/self-escalation code; redeployed; verified clean.
- **Full production chain proven end-to-end, with real evidence:** real Supabase-issued JWT → academy-api auth + RLS → G1 mint → relay proxies to academy-tutor → real DB retrieval (Nomic embeddings) → abstention gate → G2 audit write persisted as a real row in audit_log (confirmed by direct query) → clean 200 response.
- **system_errors schema drift found and fixed:** the G2 failure path's own safety net was broken — code expected (operation, error_message, metadata), live table had (level, message) with NOT NULL/no-default constraints that would have made even the corrected columns fail on insert. Fixed via ALTER TABLE + defaults, verified with a real insert-then-rollback test. Updated academy-api/scripts/schema.sql to match reality (flagged: this file and academy-platform's migration history are two independent schema sources of truth — consolidation owed later, not urgent).

## 3. Current Live State

| Component | Status |
|---|---|
| Supabase (Mumbai) | ✅ Live — 27 migrations, seed verified |
| academy-litellm | ✅ Live — Bedrock Mantle (GLM-5, GPT-OSS-20b) + Sarvam-105b, all inference-tested |
| academy-tutor | ✅ Live — side-effect-free, healthy, real retrieval proven |
| academy-api | ✅ Live — persistent G1 key, real audit writes proven |
| Full governance chain | ✅ Proven with real DB evidence |
| Frontend | Not touched |

**Repo heads (approx, most recent known):**

- academy-platform: main @ 6b3f1bb
- academy-api: main @ 38981c5
- academy-tutor: main @ cdedd57
- academy-infra: main @ 46d4301

**Fly apps (org personal, region bom):** academy-litellm, academy-tutor, mindfleet-academy-api — all shared-cpu-1x, academy-litellm/academy-tutor at 2GB, auto_stop_machines="off" on both (idle-stop reproducibly wedges these processes — do not re-enable without re-testing).

**Local secrets (~/.secrets/, all chmod 600, never re-paste values into chat):** mindfleet-academy-litellm-master.key, mindfleet-academy-bedrock-mantle.key, mindfleet-academy-api.env, gh-pat-mindfleet.txt, g1-jwt-private.pem, g1-jwt-public.pem.

## 4. Standing Rules Established This Session (carry forward)

- Secrets never enter chat. File-handoff pattern only: user creates/edits the file directly in their own editor, Codify reads it, values are never echoed or pasted at any point.
- Fly.io org slug is personal, not the dashboard's display name.
- auto_stop_machines must stay "off" for academy-litellm/academy-tutor — idle-stop→auto-start reproducibly wedges the Node/Python process before it binds to its port.
- 2GB minimum VM size for these two services — Bedrock provider init spikes memory hard on first exercise.
- Bedrock access on this account is via Mantle (bedrock_mantle/ prefix, api_base: https://bedrock-mantle.ap-south-1.api.aws/v1), not classic bedrock-runtime/IAM SigV4 — and the account has no Claude models, only open-weight.
- Packets to Codify/OpenCode must be clean, copy-paste-ready code blocks — no narrative mixed into command blocks (explicit user correction this session).
- academy-api's Dockerfile pattern (BuildKit secret mount for private git deps) is the template for any future private-dependency build.

## 5. Open Items for Next Session (AP-S4)

**Highest priority — the biggest unverified claim right now:**

The tutor's answer path has never been proven. Every test this session hit the abstention path (seed content doesn't match test queries). Need either real curriculum ingestion or a query crafted to match existing seed chunks, to prove grounded answers + G3 escalation-on-abstain actually work.

**Quality/measurement gaps:**

- RAGAS golden Q&A set doesn't exist — blocks Sarvam-vs-Bedrock comparison and any quality regression gate.
- No pedagogical-warmth verification — the charter is written but never tested against a live model's actual output.

**People/ops gaps:**

- Real assessor certification (still only 2 placeholder rows).
- Real tenant onboarding (no code path exists at all).

**Money:**

- Razorpay keys never configured this session (merchant account confirmed available).

**Operational maturity:**

- academy-api CI lints/builds only — no tests run in CI.
- No observability (Langfuse/Metabase) wired despite being named in architecture.
- No E2E harness.
- Real Bedrock Claude access (classic bedrock-runtime + IAM) — deferred, needed for an honest frontier-model RAGAS baseline.
- Two schema sources of truth (academy-api/scripts/schema.sql vs. academy-platform migrations) — consolidate eventually.
- BUILD-PL-001 §4.1 migration-0008 reference still stale — blocked on Founder override of the reference-only vault zone (unrelated small item, still open from earlier in AP-S3).
- AP-053 (Bedrock DPA) status unknown — external, possibly less urgent now Sarvam is primary path, but Mantle/Bedrock is still live and serving traffic.

**Explicitly not started:** Frontend, in its entirety.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-12 | Session recap authored covering AP-S3 (2026-08-12 Infra Build-Out): certificate-integrity gap closed (migrations 0028/0029, practitioner_issue() SECURITY DEFINER); repo-wide launch-readiness discovery (inverted picture — academy-tutor substantially built, academy-infra the real gap); Sarvam selected as primary LLM/voice (BharatGPT deprioritized); tutor persona rebuilt (charter.ts TU-D1 + 6 templates + learnerContext plumbing); live infra stood up (Supabase Mumbai, academy-litellm on Fly, academy-tutor/academy-api deploys) with the full governance chain proven end-to-end via a real audit_log row; G1 persistent signing key and governance-architecture (tutor self-audit) bugs fixed; system_errors schema drift fixed; standing rules and AP-S4 open items (unproven answer path, RAGAS set, pedagogical-warmth, assessor/tenant ops, Razorpay, CI/observability/E2E) recorded. | ctopod (Engineering) |
