---
title: "Academy Programme Catalogue and Delivery Roadmap"
type: registry
status: living
version: v1.0
last_updated: 2026-12-21
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, pmopod, engineer]
related:
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[ADR-ENG-003-Inference-Gateway-Without-LiteLLM-v1.0]]"
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]]"
  - "[[Academy-Platform-ADR-P008-Scheduled-Premium-Mentor-v1.1]]"
  - "[[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.1]]"
  - "[[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/07_Programme/Academy-Programme-Catalogue-v1.0.md
tags: [academy, programme-catalogue, roadmap, pmo, aws, tutor, tts, rds, fly]
---

# Academy Programme Catalogue and Delivery Roadmap

> **Programme pivot, 12 November 2026.** Fly is deactivated and unreachable. The tutor, the embedding service, and the official website are down with it. This catalogue records the resulting plan: tutor migration to AWS first, RDS cutover in parallel, backend hardening, and the frontend redesign deferred. It is the catalogue layer above [[academy-platform-completion-tracker]] (task state) and [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] (the dated plan of record, now v1.14).

## 1. What this document is

A programme catalogue: what the Academy offers, what state each programme is in, how the platform is hosted, and the sequence in which the remaining work ships. The vertical documents (`03_Verticals/02_Academy/`) say what the product **is**; this document and the function documents say what we are doing about it now. Where they disagree, the function documents win for delivery, and the vertical remains authoritative for the product.

## 2. Programmes

| Programme | Status | Content | Voice |
|---|---|---|---|
| **AI Governance** | **Live** — 25 lessons (Tier 1 ×10, Tier 2 ×15) | Assessment-gated; certificate on viva pass | Pre-recorded voiceover: launch batch WS-T1 S01–S10, English + Tamil; live voice tutor 4:30–6:30 PM window |
| **FDE** (Forward Deployed Engineer) | **Locked** — sellable; content locked at v0.1, module build follows the AG launch | 5 modules · 12 units · 36 lessons; seeded into local PG, migrates to RDS in the same cutover event | Voiceover batch follows the AI Governance launch batch |

Both programmes require AI Governance completion before FDE — a learner cannot enter FDE directly.

## 3. Repository topology ([[Academy-Platform-ADR-P004-Repo-Topology-v1.0]])

| Repository | Role |
|---|---|
| `academy-frontend` | Learner and admin surfaces |
| `academy-api` | 101 endpoints, persistence |
| `academy-tutor` | Text tutor + voice tutor |
| `academy-platform` | Schema, migrations, curriculum content |
| `academy-infra` | Deploy, compose, IAM, monitoring |

Contracts live in `@academy/contracts`. The official website (`quintt-official-website`) is a sixth repository outside the relay; it was on Fly and is down — it gets its own S3 + CloudFront packet.

## 4. Hosting state (2026-11-12)

| Component | State |
|---|---|
| Frontend + API | Live on AWS — `t4g.small`, Caddy edge, `learn.quintt.co.in` |
| Database | Supabase free tier — still the only copy of production data; RDS cutover is immediate |
| Tutor (text) | **Down** — was on Fly via LiteLLM; Fly is dead |
| Embeddings (Ollama) | **Down** — was on Fly; moves with the tutor |
| Official website | **Down** — was on Fly |

## 5. Delivery phases

**Phase 0 — Tutor migration (tutor-first; forced by Fly's death).** Text tutor restored via direct Bedrock Mantle (`openai.gpt-oss-20b`, IAM instance role, per [[ADR-ENG-003-Inference-Gateway-Without-LiteLLM-v1.0]] v1.1); embeddings on the app box; GPU box (`g5.4xlarge`, Indic-Speak) serving the live voice tutor in the 4:30–6:30 PM window; batch voiceover of WS-T1 S01–S10 (English + Tamil) into the new S3 bucket. The tutor goes live with this migration.

**Phase 1 — RDS cutover (parallel with Phase 0).** One event per D32: schema + production data + FDE content → RDS together. Precondition: reconcile the production migration ledger (`0061` → chain head). ~$14–20/mo, within the $1,000 Activate credit.

**Phase 2 — Backend hardening (after cutover).** The 13 PILOT-GATE rows, INC-001, the FDE content pack as a real DB-backed pack, FDE reindex into the tutor corpus.

**Phase 3 — Frontend redesign (deferred).** Lesson-module redesign, name-recording flow, branching audio, hi/ta voiceover, CloudFront for audio. Via a separate arena account, one repository at a time.

## 6. TTS plan — two deployments, one GPU box

Mapped to the locked ADRs; no open design questions, only sequencing.

| Deployment | What | Locked ADR |
|---|---|---|
| 1 — Platform TTS (live tutor voice) | Indic-Speak (AI4Bharat), self-hosted on `g5.4xlarge` (spot, ~$27/mo), 2-hour window 4:30–6:30 PM Mon–Sat | [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]], [[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.1]], [[Academy-Platform-ADR-P008-Scheduled-Premium-Mentor-v1.1]] |
| 2 — Script→voice batch (one-time) | Pre-generated lesson voiceover; launch batch WS-T1 S01–S10 in English + Tamil (20 files); rest follows post-launch | [[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]] |

Polly is excluded — no Tamil (verified 2026-11-12; Polly's Indian coverage is Hindi + Indian English only). The batch runs on the same GPU box as Deployment 1, in a window before go-live.

## 7. Launch definition

A visitor reaches `learn.quintt.co.in`, signs up, enrolls in AI Governance, and can: do lessons 1–10 with the pre-recorded voice tutor; ask the text tutor 24/7; ask the live voice tutor during the 4:30–6:30 PM window; reach a certificate through the viva path.

## 8. Open gates

- The production migration ledger (`0061` → chain head) — gates any deploy carrying a migration.
- The 13 PILOT-GATE rows — none started as of 15 Oct 2026.
- INC-001 — admin-students route HTTP 500.

## 9. Decision log (2026-11-12)

| # | Decision | Rationale |
|---|---|---|
| M1 | **Mantle locked as the direct Bedrock surface** | Zero model change (gpt-oss-20b is a Mantle model); smallest diff from the LiteLLM setup; IAM instance-role auth satisfies ADR-ENG-003. Converse remains the fallback in the in-app routing layer. |
| M2 | **Tutor first, RDS in parallel** | Fly's death forces the tutor; the RDS cutover is unblocked (credits + Wix access) and gates everything downstream. |
| M3 | **One GPU box for both TTS deployments** | The batch is one-time; it runs in a window on the same instance that then serves live TTS. |
| M4 | **Launch batch: WS-T1 S01–S10, English + Tamil** | 10 lessons covers a learner's first stretch; the pipeline cost is fixed regardless of lesson count. The remaining 163 files follow post-launch. |
| M5 | **New S3 bucket for voiceover audio** | ADR-P010; presigned URLs now, CloudFront with the frontend redesign. |
| M6 | **Tutor goes live with the migration** | Founder ruling; the text tutor is restored and the voice tutor goes live in the same window. |
| M7 | **RDS is immediate** | No wait — AWS credits and Wix access are no longer constraints. |

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-12 | Initial document. Programme pivot recorded: Fly deactivated; tutor forced to AWS; Mantle locked; RDS immediate; TTS two-deployment plan; launch definition; decision log M1–M7. |
| v1.0 | 2026-12-21 | FDE correction: "36 modules" → 5 modules · 12 units · 36 lessons, per the FDE programme definition and the Academy page. Status clarified as sellable with content locked; confirmed by the Founder. |
