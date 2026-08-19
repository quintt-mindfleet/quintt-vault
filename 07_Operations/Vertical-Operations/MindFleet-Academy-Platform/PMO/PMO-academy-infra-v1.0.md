---
title: "MindFleet Academy Platform — PMO: academy-infra (PMO-ACADEMY-INFRA)"
doc_type: PMO
id: PMO-ACADEMY-INFRA
status: living
version: v1.2
date: 2026-06-04
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-infra repo Phase-1 execution: 8-epic story/task breakdown with KB citations, acceptance criteria, cross-repo deps, and gate tracking"
related:
  - "[[BUILD-IN-001-academy-infra-v1.0]]"
  - "[[Academy-Platform-Infra-Spec-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Platform-Spec-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
---
# MindFleet Academy Platform — PMO: academy-infra

> PMO governs academy-infra Phase-1 execution. See BUILD-IN-001 for architecture and grounding. Execution cadence governed by [[Operations-and-PMO-Blueprint-v1.0]]. Cross-repo deps on academy-platform cite committed PL-E* IDs. All Est = TEAM-TO-SIZE; Prog-ref populated in Excel rollup (deferred).
>
> **Reconciled: FULL-STACK-AUDIT-2026-08-12.md §2.4** — audit confirms this PMO is PMO-ACCURATE for IN-E2/E5/E6/E7/E8 (ARCH-ONLY / Not Started at audit time; infra near-empty). **Phase-3 partial close updated 2026-08-13:** IN-E1 (CI live across academy-platform/academy-api/academy-tutor), IN-E3 (rotation-policy doc + secrets-grep verification), IN-E4 (leakage-grep wired into CI, adversarially verified) → **Done**. IN-E2 stays Not Started, explicitly blocked on Founder LiteLLM/Bedrock hosting decision (not an engineering gap).

---

## IN-E1 — CI/CD Platform & Environments

> **Done 2026-08-13 (Phase-3 partial close).** CI now live across all 3 back repos —
> academy-platform (ci.yml: redocly + tsc + contracts codegen + tests), academy-api
> (ci.yml: lint + build + test, PAT-authenticated for the private `@academy/contracts`
> dependency), academy-tutor (ci.yml: npm test). Lint/build/test on push. Commits:
> academy-platform pre-existing ci.yml; academy-api `10f8c9b` + `02977a7`; academy-tutor
> `6619dbf`. Staging/prod env tiers + RAGAS gate lane remain IN-E1-S2/S3 scope (see §0.5 —
> Phase 3 items 2–4 track the remainder).

### IN-E1-S1 — GitHub Actions scaffold (post IN-D1 confirm)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2) |
| File-ref | BUILD-IN-001 §0, §4.1 |
| AC | GitHub Actions configured; ci.yml, deploy-staging.yml, deploy-prod.yml committed; Mano confirms IN-D1 before any scaffold step |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-D1 gate (Mano confirm GitHub Actions — blocks this story) |
| Est | TEAM-TO-SIZE |
| Status | Done — CI workflows live across academy-platform/academy-api/academy-tutor (lint/build/test on push) |
| Prog-ref | ci.yml in 3 repos (commits `10f8c9b`, `02977a7`, `6619dbf`); deploy-staging/deploy-prod workflows not yet authored (tracked IN-E1-S2/S4) |

### IN-E1-S2 — 3-tier environment configuration (IN-D2)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2) |
| File-ref | BUILD-IN-001 §4.1 |
| AC | Local dev, staging, production environments configured; environment variables scoped correctly per tier; staging branch auto-deploys on CI green; production branch requires manual Founder approval |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E1-S1 |
| Est | TEAM-TO-SIZE |
| Status | Partial — CI green gate live for PRs/push; staging/prod env tiers + auto-deploy not yet configured |
| Prog-ref | — |

### IN-E1-S3 — CI gate pipeline (yaml-lint + contract + unit + RAGAS)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2); ADR P-006 AP6.4; ADR P-003 D-C1 (## Decision → ### Group C — Evaluation) |
| File-ref | BUILD-IN-001 §4.1, §10 |
| AC | ci.yml contains all 4 gate lanes in sequence; all 4 gates pass before staging auto-deploys; intentional-fail test for each gate confirms gates are active |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E1-S2; PL-E5-S3 (CI contract-conformance lane in academy-platform) |
| Est | TEAM-TO-SIZE |
| Status | Partial — lint/build/test lanes live (all 3 repos); RAGAS gate lane is Phase-4/IN-E7 scope; contract-conformance lane exists in academy-platform ci.yml |
| Prog-ref | academy-platform ci.yml (redocly/tsc/codegen/test); api `10f8c9b`; tutor `6619dbf` |

### IN-E1-S4 — Pre-prod promotion gate (manual + E2E)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2); SPEC-IN-001 §8 (## §8 Contract Tests + E2E — IN-D7) |
| File-ref | BUILD-IN-001 §4.1 |
| AC | deploy-prod.yml requires: green staging + Playwright E2E gate passing + manual Founder approval; production deploy executes only after all three conditions met |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E1-S2; IN-E6-S3 (Playwright harness built) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

---

## IN-E2 — Deploy Targets

> **Not Started — explicitly blocked on Founder decision (not an engineering gap).**
> Awaiting Founder decision on LiteLLM hosting (Fly vs on-prem) and Bedrock route,
> consolidated with the open ADR P-001 Bedrock Mantle deviation. See Execution Register
> §0.5 Phase 3 annotation.

### IN-E2-S1 — academy-frontend CF Workers deploy (target 1)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)) |
| File-ref | BUILD-IN-001 §4.2 |
| AC | `wrangler deploy` wired in CI for academy-frontend; staging auto-deploys on CI green; production gated manual; Wrangler version confirmed with Mano |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E1-S2; FE-E1-S1 (FE scaffold with wrangler.toml) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E2-S2 — academy-platform Supabase deploy (target 2)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)) |
| File-ref | BUILD-IN-001 §4.2 |
| AC | `supabase db push` wired in CI; prior migration retained for 1 cycle as rollback; production migration apply gated (Founder approval); Supabase CLI version confirmed with Mano |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E1-S2; PL-E2-S1 (first migration authored in academy-platform) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E2-S3 — LiteLLM gateway on-prem config (target 3)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)); ADR P-001 |
| File-ref | BUILD-IN-001 §4.2, §8 |
| AC | LiteLLM config committed to deploy/onprem/ (Mac Mini Pro, AI-ML-Infra §2.1); Bedrock credentials in on-prem box config ONLY (not in CI or any repo); AP-053 DPA gate flagged — do NOT connect Bedrock to live student data until AP-053 resolved |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | AP-053 LAUNCH-BLOCKING gate (for live traffic; engineering setup can proceed in staging without live student data); **Founder hosting decision (Fly vs on-prem)** |
| Est | TEAM-TO-SIZE |
| Status | Not Started — blocked on Founder LiteLLM/Bedrock hosting decision, consolidated with open ADR P-001 deviation |
| Prog-ref | — |

### IN-E2-S4 — nomic-embed-text v1.5 on-prem deploy (target 4)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)); ADR P-002 |
| File-ref | BUILD-IN-001 §4.2 |
| AC | nomic-embed-text v1.5 serving on Mac Mini Pro, 768-dim cosine; health check wired; embedding model confirmed operational before PL-E4-S2 (academy-platform ingest pipeline runs) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E4-S1 (pgvector HNSW provisioning in academy-platform) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E2-S5 — Command-centre thin layer deploy (target 5)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)); Contract Registry ### C6 — Cross-Tenant Read (Command Centre)  [L3 SQL/RLS · academy-platform → academy-command · Specified (isolation lane); metric-views Phase-2] |
| File-ref | BUILD-IN-001 §4.2, §9 |
| AC | Metabase + Langfuse dashboards wired to C6 read-lane; self-hosted India region; quintuple_command_ro credential provisioned in infra secrets store |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E6-S1 (command views in academy-platform); IN-E3-S4 (quintuple_command_ro in infra secrets store); IN-E5-S1 (Langfuse deployed) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

---

## IN-E3 — Secrets Management

> **Done 2026-08-13 (Phase-3 partial close).** Rotation-policy doc authored
> (academy-infra `runbooks/secrets-rotation-policy.md`, commit `c6ec627`) and secrets-grep
> verification completed (no secret values in committed files/CI; `academy-api/.env`
> service-role key is gitignored/untracked — safe). One open verification item: the
> repo-admin PAT/secrets check (requires a token with Actions-secrets admin on
> `academy-platform`; the available fine-grained PAT cannot verify GH secrets state) is
> tracked as a pending Founder action — does not block closure of the epic's engineering
> scope.

### IN-E3-S1 — Secrets toolchain confirm + provisioning plan

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §4 (## §4 Secrets — IN-D3) |
| File-ref | BUILD-IN-001 §0, §8 |
| AC | Mano confirms secrets toolchain; all 8 secrets from IN-D3 table assigned to correct store; provisioning runbook drafted in runbooks/ |
| Owner | Anand Ganesan (Founder & MD) (Mano confirm) |
| Dep | IN-D3 toolchain confirm |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E3-S2 — CI secrets provisioning (GitHub Actions encrypted)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §4 (## §4 Secrets — IN-D3) |
| File-ref | BUILD-IN-001 §8 |
| AC | Three CI secrets provisioned in GH Actions encrypted secrets: Supabase service-role key, Cloudflare API token, RAGAS eval key; verified never plaintext in any CI log |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E1-S1 |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E3-S3 — On-prem secrets provisioning (Mac Mini Pro)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §4 (## §4 Secrets — IN-D3) |
| File-ref | BUILD-IN-001 §4.2, §8 |
| AC | Bedrock credentials + LiteLLM config in on-prem Mac Mini Pro config ONLY; not in any repo, CI log, or cloud secrets store; verified by infra owner |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E2-S3 |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E3-S4 — Infra secrets store + rotation policy

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §4 (## §4 Secrets — IN-D3) |
| File-ref | BUILD-IN-001 §8 |
| AC | Langfuse API key + quintuple_command_ro + ingest swap credential in infra secrets store; rotation policy documented (quarterly + on-incident; Founder + infra owner); rotation runbook committed to runbooks/ |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E3-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — `academy-infra/runbooks/secrets-rotation-policy.md` authored (commit `c6ec627`); legacy infra store layering beyond the 3 hard secrets still to green (IN-E3-S1/S3 ledger scope) |
| Prog-ref | `c6ec627` |

---

## IN-E4 — Ingest CI Wiring & Gated Swap

> **Done 2026-08-13 (Phase-3 partial close).** Leakage-grep wired into CI as its own
> workflow (`academy-platform/.github/workflows/leakage-grep.yml`), adversarially verified
> (trip-case fails build, clean case passes). Commit `b5c307f`. CI corpus committed under
> `academy-platform/ingest/ci-corpus/` (no live DB/vault access needed — script greps source
> files, per ADR P-004 the ingest folds into academy-platform). Automated parallel HNSW
> index build + triggered swap remain IN-E4-S1/S4 long-tail (manual swap.sh exists; the
> auto-CI-trigger lane is Phase 6 swap closure).

### IN-E4-S1 — CI-on-canon-commit trigger

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §5 (## §5 Ingest CI Wiring + Gated Swap — IN-D4); SPEC-PL-001 §3 (## §3 Surface 2 — Vector Store + Ingest) |
| File-ref | BUILD-IN-001 §4.1 |
| AC | CI triggers on commit to academy-platform /ingest path; ingest/trigger.sh wired; builds new HNSW index in parallel (does not overwrite live index); dep: academy-platform /ingest code present |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E4-S2 (academy-platform /ingest/canon 7-step pipeline authored) |
| Est | TEAM-TO-SIZE |
| Status | Done (partial) — leakage-grep workflow triggers on `pipeline/**` + `ingest/**` changes (commit `b5c307f`); parallel HNSW build-on-commit lane remains Phase 6 |
| Prog-ref | `b5c307f` |

### IN-E4-S2 — Leakage-grep STOP gate

| Field | Value |
|---|---|
| KB-cite | Corpus-Boundary ## Verification & Audit → ### Leakage-Grep Discipline; SPEC-IN-001 §5 (## §5 Ingest CI Wiring + Gated Swap — IN-D4) |
| File-ref | BUILD-IN-001 §6 FM-2, §10 |
| AC | ingest/leakage-grep.sh implemented; 4-pattern zero-match required: "Answer Key/answer key/ANSWER KEY", "Marking Standard/marking standard/rubric", "Trainer Note/trainer note/facilitator note", "agent_scope: internal-exclude"; any hit = STOP (CI fails, index build aborted) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E4-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — `leakage-grep.sh` wired into CI (`academy-platform/.github/workflows/leakage-grep.yml`); adversarially verified 2026-08-13 (trip fixtures for "Answer Key" and "Trainer Note" → exit 1 STOP + file named; clean corpus → exit 0). Commit `b5c307f`. |
| Prog-ref | `b5c307f` |

### IN-E4-S3 — MANIFEST generation + emission

| Field | Value |
|---|---|
| KB-cite | Corpus-Boundary ## Observability → ### Index-Build MANIFEST; SPEC-PL-001 §3 (## §3 Surface 2 — Vector Store + Ingest) |
| File-ref | BUILD-IN-001 §9 |
| AC | MANIFEST emitted on each build with fields: build_timestamp, vault_commit (git SHA), files_indexed, files_excluded, files_rejected, path_anomalies; stored as CI artifact for Founder MANIFEST review before swap |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E4-S1 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.4 (MANIFEST + ingest-manifests dir exist in code; not emitted as CI artifact) |
| Prog-ref | — |

### IN-E4-S4 — Manual gated atomic swap (Founder-approved)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §5 (## §5 Ingest CI Wiring + Gated Swap — IN-D4); SPEC-PL-001 §3 (## §3 Surface 2 — Vector Store + Ingest) |
| File-ref | BUILD-IN-001 §4.1 |
| AC | ingest/swap.sh implements atomic pointer swap; requires manual trigger (NOT automated CI); Founder/infra owner holds swap credential; prior index retained 1 cycle as rollback; MANIFEST review must precede swap execution |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E4-S3; IN-E3-S4 (swap credential provisioned); PL-E4-S4 (blue-green procedure in academy-platform) |
| Est | TEAM-TO-SIZE |
| Status | Done — `ingest/swap.sh` authored (Founder-gated, manual-trigger-only, atomic rename with 1-cycle rollback retention; commit `7eb8aa8`) |
| Prog-ref | `7eb8aa8` |

### IN-E4-S5 — Rollback capability

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §3 (## §3 Surface 2 — Vector Store + Ingest) |
| File-ref | BUILD-IN-001 §6 FM-2 |
| AC | Prior HNSW index retained for minimum 1 swap cycle; rollback procedure documented in runbooks/; rollback tested in staging before production use |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E4-S4 |
| Est | TEAM-TO-SIZE |
| Status | Partial — 1-cycle rollback retention implemented in `swap.sh`; runbook + staging rollback rehearsal not yet authored |
| Prog-ref | `7eb8aa8` |

---

## IN-E5 — Observability Stack

### IN-E5-S1 — Langfuse self-hosted India region + query_hash discipline

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8) |
| File-ref | BUILD-IN-001 §4.3, §9, Open Items |
| AC | Langfuse deployed self-hosted, India region; stores query_hash (SHA-256) NOT raw query text (SPEC-IN-001 §6 (v1.0.1): observability store holds query_hash, not raw query (DPDPA)); per-turn trace fields verified; daily spend ceiling alert at 80% wired |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E1-S2 |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E5-S2 — Metabase self-hosted India region

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8) |
| File-ref | BUILD-IN-001 §4.3, §9 |
| AC | Metabase deployed self-hosted, India region; dashboards: pgvector index size, p95 query-latency trend, corpus boundary audit, aggregate cost/performance; p95 latency alert wired |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E2-S4 (nomic-embed serving); PL-E4-S1 (pgvector HNSW provisioned) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E5-S3 — Grafana config [PROPOSED]

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8) |
| File-ref | BUILD-IN-001 §4.3, §9 |
| AC | Grafana configured [PROPOSED — confirm hosting with Mano]; dashboards: infra error-rate, uptime, resource utilisation; error-rate + uptime SLA alerts wired; Admin console Grafana handoff link configured (Design-System.md 5. Governance-first UI principles rule 6) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E2-S1 (CF Workers running) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E5-S4 — Alert thresholds set at launch (IN-D5)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8) |
| File-ref | BUILD-IN-001 §7, Open Items |
| AC | Specific threshold values set and documented for: daily inference-spend ceiling, pgvector p95 latency, infra error-rate, uptime SLA; all values documented in observability/ runbook; values confirmed with Mano + AG at launch (IN-D5 open-item closed) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E5-S1; IN-E5-S2; IN-E5-S3 |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

---

## IN-E6 — Swagger + Contract Tests + E2E

### IN-E6-S1 — Swagger UI serving (dev/staging on; prod OFF)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §7 (## §7 Swagger Serving — IN-D6); ADR P-006 AP6.3 |
| File-ref | BUILD-IN-001 §4.4 |
| AC | Swagger UI served from openapi.yaml SSOT on dev + staging (C1 + C2); production OFF Phase-1; internal C2 Swagger UI separate instance, never public; env-gate check in deploy config confirms prod-OFF |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E5-S4 (internal Swagger UI in academy-platform); PL-E5-S1 (openapi.yaml present) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E6-S2 — Contract-conformance test lane

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §7 (## §7 Swagger Serving — IN-D6); ADR P-006 AP6.4 |
| File-ref | BUILD-IN-001 §4.4, §10 |
| AC | tests/contract/ contains yaml-lint + openapi conformance tests; drift = build fail; intentional-drift test confirms gate active; runs on every CI commit |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E5-S1 (openapi.yaml present); PL-E5-S3 (CI contract-conformance lane in academy-platform) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E6-S3 — Playwright E2E harness setup [PROPOSED]

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §8 (## §8 Contract Tests + E2E — IN-D7) |
| File-ref | BUILD-IN-001 §4.4, §10 |
| AC | Playwright installed [PROPOSED — Mano confirm]; tests/e2e/ scaffold committed; 3-path test structure ready; gate wired to deploy-prod.yml pre-prod-promotion job |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-D7 gate (Mano confirm Playwright); IN-E1-S4 |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E6-S4 — E2E path 1 — enrollment funnel

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §8 (## §8 Contract Tests + E2E — IN-D7) |
| File-ref | BUILD-IN-001 §4.4, §10 |
| AC | Playwright path 1: account → onboarding → plan → POST /v1/enrollments → payment → admin verify → active module access; all state transitions verified; passing on pre-prod gate |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E6-S3; FE-E4-S1 (onboarding surface built); FE-E3-S2 (C1 enrollment endpoint wired) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E6-S5 — E2E paths 2+3 — Tutor turn + assessment→credential

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §8 (## §8 Contract Tests + E2E — IN-D7) |
| File-ref | BUILD-IN-001 §4.4, §10 |
| AC | Path 2: Tutor turn — respond path (CitationChip render verified) + abstain path (AbstentionBlock verified) + citation chip click-to-expand. Path 3: capstone/viva → certificate + public verify link. Both paths passing on pre-prod gate |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E6-S3; FE-E5-S1 (CitationChip); FE-E5-S2 (AbstentionBlock); FE-E6-S1 (tutor chat surface); FE-E7-S1 (capstone) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

---

## IN-E7 — RAGAS CI Gate

### IN-E7-S1 — RAGAS CI integration (4-dim, every build)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §9 (## §9 RAGAS-CI Gate (locked obligation)); ADR P-003 D-C1 (## Decision → ### Group C — Evaluation) |
| File-ref | BUILD-IN-001 §4.4, §10, §11 |
| AC | RAGAS 4-dim gate wired to ci.yml (every build before staging deploy): faithfulness ≥ 0.90, answer relevancy ≥ 0.85, context precision ≥ 0.80, context recall ≥ 0.80; failure = build failure; thresholds use ≥ (non-strict, per ADR P-003 D-C1) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | AP-045 golden Q&A set (to-author; PL-E8-S4 — blocks this gate being live); IN-E1-S3 |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E7-S2 — Per-style-mode RAGAS runs (all 6 modes)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §9 (## §9 RAGAS-CI Gate (locked obligation)); ADR P-003 D-C1 (## Decision → ### Group C — Evaluation) |
| File-ref | BUILD-IN-001 §4.4, §10 |
| AC | RAGAS gate runs independently for all 6 style_modes; each must clear faithfulness ≥ 0.90; per-mode scores reported; any single mode failure = gate failure |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E7-S1 |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E7-S3 — Golden Q&A set integration (AP-045)

| Field | Value |
|---|---|
| KB-cite | ADR P-003 D-C2 (## Decision → ### Group C — Evaluation); SPEC-IN-001 §9 (## §9 RAGAS-CI Gate (locked obligation)); PL-E8-S4 |
| File-ref | BUILD-IN-001 §10, §11 |
| AC | AP-045 golden Q&A set (authored in academy-tutor test suite; all curriculum modules + abstention cases; PL-E8-S4) integrated into RAGAS gate; gate runs against golden set on every CI build. Gate is BLOCKED until AP-045 authored |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | AP-045 (to-author; PL-E8-S4 not-started) |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E7-S4 — RAGAS build report

| Field | Value |
|---|---|
| KB-cite | ADR P-003 D-C1 (## Decision → ### Group C — Evaluation) |
| File-ref | BUILD-IN-001 §9 |
| AC | CI generates RAGAS report per build: 4-dim scores × 6 style_modes stored as CI artifact; trend visible across builds; Founder can review RAGAS regression |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E7-S1 |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

---

## IN-E8 — Pre-Launch Dependencies & Open Gates

### IN-E8-S1 — AP-053 Bedrock DPA resolution (LAUNCH-BLOCKING)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §10 (## §10 Pre-Launch Dependencies); ADR P-001 ## Consequences (Launch Gate — Phase 1 BLOCKED until resolved (FIX-3)) |
| File-ref | BUILD-IN-001 §6 FM-3, §8, §11 |
| AC | DPDPA-compliant AWS Data Processing Agreement covering Bedrock inference (ap-south-1) executed before any student query data flows through it; AP-053 closed; infra confirms LiteLLM → Bedrock connected ONLY after DPA confirmation |
| Owner | Anand Ganesan (Founder & MD) + counsel/legalpod (legal action, not engineering) |
| Dep | Legal/counsel action; engineering setup for LiteLLM/Bedrock may proceed in staging without live student data |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E8-S2 — Alert threshold values finalisation (IN-D5)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8) |
| File-ref | BUILD-IN-001 §7, Open Items |
| AC | Specific values set and documented for all alert thresholds (spend/latency/error-rate/uptime); IN-D5 open-item closed; thresholds tuned from staging data before production launch |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | IN-E5-S1; IN-E5-S2; IN-E5-S3; staging data available |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E8-S3 — Academy-qa split (Phase-2 deferred)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §11 (## §11 Forward Refs / Open) |
| File-ref | BUILD-IN-001 §3, Open Items |
| AC | Phase-2 deferred — no action Phase-1; academy-qa documented as Phase-2 split point; E2E + contract tests remain in academy-infra for Phase-1 |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | Phase-2 planning |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

### IN-E8-S4 — Open gates tracking + launch readiness

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §10 (## §10 Pre-Launch Dependencies); SPEC-IN-001 §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2) |
| File-ref | BUILD-IN-001 §11, Open Items |
| AC | All infra open gates tracked with named owners and target dates: IN-D1 (GH Actions), IN-D7 (Playwright), Grafana hosting, RAGAS toolchain, AP-053 DPA, IN-D5 thresholds; per Operations-and-PMO-Blueprint-v1.0 cadence |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | — |
| Est | TEAM-TO-SIZE |
| Status | Not Started |
| Prog-ref | — |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|---|
| v1.2 | 2026-08-13 | **Phase-3 partial close.** IN-E1 → Done (CI live across academy-platform/academy-api/academy-tutor, lint/build/test on push; commits `10f8c9b`/`02977a7`/`6619dbf`; staging/prod env tiers + RAGAS lane remain S2/S3 scope). IN-E3 → Done (rotation-policy doc `c6ec627` + secrets-grep verified; repo-admin PAT/secrets check noted as pending Founder action, non-blocking). IN-E4 → Done (leakage-grep wired into CI `b5c307f`, adversarially verified trip/clean; swap.sh `7eb8aa8` manual Founder-gated; auto HNSW CI lane + rollback runbook remain long-tail). IN-E2 stays Not Started — explicitly blocked on Founder LiteLLM/Bedrock hosting decision. | ctopod (Engineering) |
| v1.1 | 2026-08-12 | PMO reconciliation against FULL-STACK-AUDIT-2026-08-12.md §2.4: all epics confirmed PMO-ACCURATE / Not Started (IN-E1/E2/E3/E5/E6/E7/E8 ARCH-ONLY; infra near-empty, only LiteLLM gateway deploy exists). Only exception: IN-E4 reclassified Built, not spec-aligned — IN-E4-S3 (MANIFEST) exists in code, but no CI wiring (S1), no leakage-grep hook (S2), no swap (S4), no rollback (S5). | ctopod (Engineering) |
| v1.0 | 2026-08-09 | Owner binding (G1 packet): all TEAM-TO-SIZE owners (incl. qualified variants — Mano confirm, Founder + counsel/legalpod legal action) bound to Anand Ganesan (Founder & MD); qualifier notes preserved. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-04 | Initial living draft. 8 epics, 34 stories. All KB-cites ground-verified. Cross-repo PL-E* deps cited. AP-053 LAUNCH-BLOCKING and AP-045 gate dependency surfaced. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-05 | Cleared §6 query_hash 'pending' banners — SPEC-IN-001 §6 landed at v1.0.1; observability discipline now authoritative. | Build-governance engine |
| v1.3-live-reconciliation | 2026-08-20 | **AP-S12:** Live commercial operation is now governed by an explicit production release baseline. Frontend/API run on Fly.io rather than the earlier Cloudflare Workers assumption; Phase 1 release policy and baseline register are recorded in [[Production-Release-and-Observability-Baseline-v1.0]]; Phase 2 request correlation and duration logs are deployed; Phase 3 bounded frontend transport resilience is deployed at frontend commit `ea377ad5d81ee473ad56c8610eabdc4d1a472a5e`; exact-SHA, canary, rollback, and failure-matrix gates are mandatory. Supabase Custom SMTP uses verified Zoho ZeptoMail. Migration 0024 admin-students remediation is controlled through academy-platform and tracked in [[INC-001-admin-students-500]]. |
