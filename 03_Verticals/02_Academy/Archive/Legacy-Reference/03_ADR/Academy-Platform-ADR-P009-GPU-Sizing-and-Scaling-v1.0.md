---
title: "Academy Platform ADR P-009 — GPU Sizing and Scaling Strategy for Voice Tutor"
type: vertical-adr
status: locked
version: v1.0
canon_version: v1.0
last_updated: 2026-11-07
locked_date: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]]"
  - "[[Academy-Platform-ADR-P008-Scheduled-Cohort-Voice-Tutor-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.0.md
tags: [vertical-adr, academy-platform, gpu, scaling, ec2, g5, spot-instance, cost-optimization, locked]
---

> **Programme link (2026-11-07).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 7 November 2026 — hosting, region, GPU sizing — sits in `02_Functions/03_Engineering-and-Technology/`.
> Where this document and function documents disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.**

# Academy Platform ADR P-009 — GPU Sizing and Scaling Strategy for Voice Tutor

> **Sub-ADR under** [[Platform-Architecture-ADR-v1.0]] (umbrella). Governs the GPU instance selection, purchase option (Spot vs On-Demand), region, scaling strategy, cost model, and idle-stop behavior for the voice tutor's TTS inference.

---

## Intent

1. **Select the GPU instance type** for the voice tutor's TTS inference, balancing performance and cost.
2. **Define the purchase option** — Spot vs On-Demand — and the reasoning.
3. **Define the scaling strategy** — how the GPU fleet scales with student concurrency.
4. **Establish the cost model** — monthly cost for pilot and scale phases.
5. **Define idle-stop behavior** — when the GPU scales down during active hours.

---

## Scope

**This ADR governs:**
- GPU instance type selection (g5.xlarge, g5.4xlarge, g5.12xlarge)
- Purchase option (Spot preferred, On-Demand fallback)
- Region selection (Mumbai ap-south-1)
- Auto-scaling group configuration
- Scale-up and scale-down triggers
- Idle-stop thresholds
- Monthly cost model
- Cold start handling (auto-scaling trigger before session)

**This ADR does NOT govern:**
- TTS model selection — governed by [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]]
- Voice tutor schedule — governed by [[Academy-Platform-ADR-P008-Scheduled-Cohort-Voice-Tutor-v1.0]]
- Application server sizing (non-GPU components)
- Database sizing (RDS — separate migration track)
- Network and data transfer costs

---

## Context

### The Scaling Challenge

The voice tutor uses Indic-Speak TTS, a transformer-based model that requires GPU for inference. The key question is: **how many concurrent TTS requests can one GPU handle?**

For a typical tutor response (50–100 words, ~3–5 seconds of audio), one A10G GPU can handle approximately:

| GPU Instance | Concurrent TTS Requests | Latency per Request |
|-------------|------------------------|---------------------|
| g5.xlarge (1x A10G) | ~15–25 | ~2–3 seconds |
| g5.4xlarge (1x A10G) | ~30–40 | ~2–3 seconds |
| g5.12xlarge (4x A10G) | ~200–300 | ~2–3 seconds |

**But** students don't all request TTS at the same instant. Usage is bursty:
- A class of 40 students might all ask questions at once after a lesson
- Then go quiet for 10 minutes
- Realistic concurrent usage: ~20–30% of active students requesting TTS at any moment

**For 500 active students during peak:**
- 500 × 25% = ~125 concurrent TTS requests
- Need ~2–3 g5.4xlarge instances, or 1 g5.12xlarge

**For pilot (100 students):**
- 100 × 25% = ~25 concurrent TTS requests
- 1 g5.xlarge handles this comfortably

### AWS Pricing (Mumbai Region, ap-south-1)

| Instance | GPUs | vCPU | RAM | On-Demand/hr | Spot/hr (est.) | Savings |
|----------|------|------|-----|-------------|----------------|---------|
| g5.xlarge | 1x A10G | 4 | 16 GB | $1.208 | ~$0.60 | ~50% |
| g5.4xlarge | 1x A10G | 16 | 64 GB | $1.959 | ~$0.98 | ~50% |
| g5.12xlarge | 4x A10G | 48 | 192 GB | $6.925 | ~$2.90 | ~58% |

### Scheduled Hours Cost Reduction

The voice tutor operates 7 hours/day × 6 days/week = ~181.6 hours/month (vs 730 hours for 24/7). This is a **75% reduction** in billable hours.

| Instance | 24/7 Monthly (On-Demand) | Scheduled Monthly (On-Demand) | Scheduled Monthly (Spot) |
|----------|--------------------------|-------------------------------|---------------------------|
| g5.xlarge | ~$882 | ~$219 | ~$109 |
| g5.4xlarge | ~$1,429 | ~$356 | ~$178 |
| g5.12xlarge | ~$5,053 | ~$1,257 | ~$527 |

### AWS Activate Credit

The company has AWS Activate credits ($1,000, ID 10070096768, valid 2026-11-01 through 2028-12-01). These can offset initial GPU costs during the pilot phase.

---

## Decision

| Component | Decision | Rationale |
|-----------|----------|-----------|
| **Pilot instance** | g5.xlarge (1x A10G GPU, 4 vCPU, 16 GB RAM) | Handles ~100 students comfortably; most cost-effective |
| **Scale instance** | g5.4xlarge (1x A10G GPU, 16 vCPU, 64 GB RAM) | For 300–500 students; more CPU/RAM for app layer |
| **Large scale instance** | g5.12xlarge (4x A10G GPU, 48 vCPU, 192 GB RAM) | For 500+ concurrent TTS requests |
| **Region** | Mumbai (ap-south-1) | Closest to target market (India); lowest latency for Indian students |
| **Purchase option** | Spot (preferred) / On-Demand (fallback) | 50%+ savings; predictable schedule reduces interruption risk |
| **Spot interruption handling** | Auto-restart on interruption | Model reloads in ~2-3 min; acceptable for pilot |
| **Scaling method** | Auto-scaling group | Scale up on GPU utilization > 70%; scale down on idle |
| **Scale-up trigger** | GPU utilization > 70% for 5 minutes | Prevents degraded experience during bursts |
| **Scale-down trigger** | GPU utilization < 30% for 10 minutes | Reduces cost during low-activity periods |
| **Idle-stop (Phase 2)** | 20 min no voice activity → "tutor taking a short break"; 40 min → GPU scales down | Further cost reduction; not in initial pilot |
| **Scheduled start** | Auto-scaling trigger 5 min before session (09:55 AM, 04:25 PM) | Pre-warm model before students arrive |
| **Scheduled stop** | Auto-stop at session end (01:00 PM, 08:30 PM) | Zero cost during break and overnight |
| **Cold start** | "Voice tutor warming up... available in ~3 min" message | Transparent; no student experiences degraded audio |
| **AWS Activate credit** | Apply to offset initial pilot costs | $1,000 credit valid through 2028-12-01 |

### Scaling Tiers

| Tier | Students | Instance | Monthly Cost (Spot) | Monthly Cost (On-Demand) |
|------|----------|----------|---------------------|---------------------------|
| **Pilot** | 100 | g5.xlarge × 1 | ~$109 | ~$219 |
| **Growth** | 200–300 | g5.xlarge × 2 (auto-scaling) | ~$218 | ~$438 |
| **Scale** | 500 | g5.4xlarge × 1–2 (auto-scaling) | ~$178–356 | ~$356–712 |
| **Large** | 500+ concurrent | g5.12xlarge × 1 | ~$527 | ~$1,257 |

### Auto-Scaling Group Configuration

```
Auto-Scaling Group: "voice-tutor-gpu"
─────────────────────────────────────
Region: Mumbai (ap-south-1)
Instance type: g5.xlarge (pilot) → g5.4xlarge (growth)
Purchase option: Spot (with On-Demand fallback)

Scheduled actions:
  09:55 AM → Set desired capacity: 1 (morning session)
  01:00 PM → Set desired capacity: 0 (break)
  04:25 PM → Set desired capacity: 1 (evening session)
  08:30 PM → Set desired capacity: 0 (overnight)

Scaling policies:
  Scale up: If GPU utilization > 70% for 5 min → +1 instance (max 3)
  Scale down: If GPU utilization < 30% for 10 min → -1 instance (min 1)

Spot interruption:
  Action: Auto-restart (terminate and launch replacement)
  Expected interruption rate: ~5-10% for g5.xlarge in Mumbai
```

### Cost Model Summary

| Phase | Student Count | Instance | Hours/Month | Monthly Cost (Spot) |
|-------|--------------|----------|-------------|---------------------|
| **Pilot** | 100 | g5.xlarge × 1 | 181.6 | **~$109** |
| **Pilot (On-Demand fallback)** | 100 | g5.xlarge × 1 | 181.6 | **~$219** |
| **Growth** | 300 | g5.xlarge × 2 (avg) | 181.6 | **~$218** |
| **Scale** | 500 | g5.4xlarge × 1–2 | 181.6 | **~$178–356** |
| **Large** | 500+ concurrent | g5.12xlarge × 1 | 181.6 | **~$527** |

**Annual pilot cost (Spot): ~$1,308/year** — less than one month of 24/7 On-Demand.

---

## Architecture

```
AUTO-SCALING GROUP: voice-tutor-gpu
─────────────────────────────────────

Scheduled start/stop (cron-like):
  09:55 AM ──→ Launch 1 g5.xlarge (Spot)
  01:00 PM ──→ Terminate all instances
  04:25 PM ──→ Launch 1 g5.xlarge (Spot)
  08:30 PM ──→ Terminate all instances

During active session:
  Student requests voice tutor
    │
    ▼
  API Gateway → TTS Service
    │
    ├── If GPU available → Generate TTS audio (2-3 sec latency)
    │
    └── If GPU at capacity → Auto-scaling adds instance (5 min)
          │
          └── Queue request → Generate when ready

Idle handling:
  GPU utilization < 30% for 10 min → Scale down by 1 instance
  No voice activity for 20 min → "Tutor taking a short break" message
  No voice activity for 40 min → GPU scales to minimum (Phase 2)

Cost flow:
  Spot instance: ~$0.60/hr × 181.6 hrs = ~$109/month (pilot)
  On-Demand fallback: ~$1.21/hr × 181.6 hrs = ~$219/month
  AWS Activate credit: -$1,000 (one-time offset, valid through 2028-12-01)
```

---

## Alternatives Considered

### 1. On-Demand Only (No Spot)
**Rejected:** Spot saves ~50% on GPU costs. The predictable schedule (same start/stop times daily) reduces interruption risk. Auto-restart on interruption handles the rare case. Spot is the right choice for scheduled, predictable usage.

### 2. Reserved Instances (1-Year Commitment)
**Rejected for pilot:** Reserved instances offer ~25% savings over On-Demand but require a 1-year commitment. For the pilot phase (3–6 months), On-Demand or Spot is more flexible. Reserved instances can be considered for production (1+ year).

### 3. g5.2xlarge (8 vCPU, 32 GB RAM, 1x A10G)
**Rejected:** Same GPU count as g5.xlarge (1x A10G) but at higher cost. The GPU is the bottleneck for TTS, not CPU or RAM. g5.xlarge provides the same GPU performance at lower cost.

### 4. g4dn.xlarge (NVIDIA T4)
**Rejected:** T4 is a weaker GPU compared to A10G. G4dn instances are cheaper but would result in higher latency and lower concurrency. The A10G in g5 instances provides better TTS inference performance.

### 5. SageMaker for TTS Inference
**Rejected:** SageMaker adds operational overhead (model deployment, endpoint management) with marginal benefit over EC2 auto-scaling for a single model. EC2 with auto-scaling is simpler and more cost-effective for this use case.

### 6. Lambda (Serverless GPU)
**Rejected:** AWS Lambda does not support GPU instances. No viable path for TTS inference on Lambda.

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-11-07 | Initial ADR. g5.xlarge pilot instance, Spot purchase option, Mumbai region, auto-scaling group. Cost model: ~$109/month (Spot) for pilot. | masterpod (Strategy & Capital) |
