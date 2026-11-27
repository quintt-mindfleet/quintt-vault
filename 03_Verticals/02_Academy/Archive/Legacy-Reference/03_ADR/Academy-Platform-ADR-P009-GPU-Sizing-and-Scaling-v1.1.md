---
title: "Academy Platform ADR P-009 — GPU Sizing and Scaling Strategy for Interactive Voice Tutor"
type: vertical-adr
status: locked
version: v1.1
canon_version: v1.1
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
  - "[[Academy-Platform-ADR-P008-Scheduled-Premium-Mentor-v1.1]]"
  - "[[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.1.md
tags: [vertical-adr, academy-platform, gpu, scaling, ec2, g5, spot-instance, cost-optimization, locked]
---

> **Programme link (2026-11-07).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 7 November 2026 — hosting, region, GPU sizing — sits in `02_Functions/03_Engineering-and-Technology/`.
> Where this document and function documents disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.**

# Academy Platform ADR P-009 — GPU Sizing and Scaling Strategy for Interactive Voice Tutor

> **Sub-ADR under** [[Platform-Architecture-ADR-v1.0]] (umbrella). Governs the GPU instance selection, purchase option (Spot vs On-Demand), region, scaling strategy, and cost model for the interactive voice tutor's real-time TTS inference.
>
> **v1.1 (2026-11-07):** Schedule reduced from 7 hours to 2 hours (4:30–6:30 PM). GPU sizing upgraded — bigger instance for fewer hours. Pilot: g5.4xlarge (~$27/month). Scale: g5.12xlarge (~$151/month). Same cost, 10x more concurrent capacity.

---

## Intent

1. **Select the GPU instance type** for the interactive voice tutor's TTS inference, balancing performance and cost within the 2-hour window.
2. **Define the purchase option** — Spot preferred, On-Demand fallback.
3. **Define the scaling strategy** — bigger instance, not more instances.
4. **Establish the cost model** — monthly cost for pilot and scale phases.

---

## Scope

**This ADR governs:**
- GPU instance type selection (g5.4xlarge pilot, g5.12xlarge scale)
- Purchase option (Spot preferred, On-Demand fallback)
- Region selection (Mumbai ap-south-1)
- Auto-scaling group configuration
- Scale-up and scale-down triggers
- Monthly cost model
- Cold start handling

**This ADR does NOT govern:**
- TTS model selection — governed by [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]]
- Voice tutor schedule — governed by [[Academy-Platform-ADR-P008-Scheduled-Premium-Mentor-v1.1]]
- Lesson voiceover GPU cost — governed by [[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]] (negligible, batch)
- Application server sizing
- Database sizing (RDS)

---

## Context

### The 2-Hour Window Changes Everything

With the schedule reduced from 7 hours to 2 hours (ADR P-008 v1.1), the GPU cost equation changes dramatically:

| Model | Hours/Day | Monthly Hours | g5.xlarge Cost (Spot) | g5.12xlarge Cost (Spot) |
|-------|-----------|---------------|-----------------------|--------------------------|
| 7-hour (old) | 7 | ~181.6 | ~$109 | ~$527 |
| **2-hour (new)** | **2** | **~52.8** | **~$31** | **~$151** |

With only 2 hours, we can afford a **much larger instance**. The cost of g5.12xlarge at 2 hours ($151) is the same as g5.xlarge at 7 hours ($109) — but the 4-GPU instance handles 10x more concurrent students.

### Concurrent Capacity

| Instance | GPUs | Concurrent TTS Requests | Monthly (Spot, 2 hrs) |
|----------|------|------------------------|----------------------|
| g5.xlarge | 1x A10G | ~15–25 | ~$31 |
| g5.4xlarge | 1x A10G | ~30–40 | ~$27 |
| **g5.12xlarge** | **4x A10G** | **~200–300** | **~$151** |

**The insight:** With 2 hours, a single g5.12xlarge instance ($151/month) can handle 500+ students concurrently. This is the same cost as 5× g5.xlarge at 7 hours, but simpler and more capable.

### AWS Pricing (Mumbai Region, ap-south-1)

| Instance | GPUs | vCPU | RAM | On-Demand/hr | Spot/hr (est.) |
|----------|------|------|-----|-------------|----------------|
| g5.4xlarge | 1x A10G | 16 | 64 GB | $1.959 | ~$0.51 |
| g5.12xlarge | 4x A10G | 48 | 192 GB | $6.925 | ~$2.90 |

### AWS Activate Credit

The company has AWS Activate credits ($1,000, ID 10070096768, valid 2026-11-01 through 2028-12-01). These can offset initial GPU costs during the pilot phase.

---

## Decision

| Component | Decision | Rationale |
|-----------|----------|-----------|
| **Pilot instance** | g5.4xlarge (1x A10G, 16 vCPU, 64 GB) | Handles ~100 students; ~$27/month (Spot) |
| **Scale instance** | g5.12xlarge (4x A10G, 48 vCPU, 192 GB) | Handles 500+ concurrent; ~$151/month (Spot) |
| **Region** | Mumbai (ap-south-1) | Closest to target market; lowest latency |
| **Purchase option** | Spot (preferred) / On-Demand (fallback) | 50%+ savings; predictable schedule |
| **Spot interruption** | Auto-restart on interruption | Model reloads in ~2-3 min |
| **Scaling method** | Auto-scaling group | Scale up on GPU utilization > 70%; scale down on idle |
| **Scale-up trigger** | GPU utilization > 70% for 5 min | Prevents degraded experience |
| **Scale-down trigger** | GPU utilization < 30% for 10 min | Reduces cost during low-activity |
| **Scheduled start** | Auto-scaling trigger at 4:25 PM | Pre-warm model before students arrive |
| **Scheduled stop** | Auto-stop at 6:30 PM | Zero cost outside window |
| **Cold start** | "Voice mentor warming up... available in ~3 min" | Transparent message |
| **AWS Activate credit** | Apply to offset initial pilot costs | $1,000 credit valid through 2028-12-01 |

### Scaling Tiers

| Tier | Students | Instance | Monthly Cost (Spot) | Concurrent Capacity |
|------|----------|----------|---------------------|---------------------|
| **Pilot** | 100 | g5.4xlarge × 1 | ~$27 | ~30-40 |
| **Growth** | 200–300 | g5.4xlarge × 1–2 | ~$27–54 | ~30-80 |
| **Scale** | 500 | g5.12xlarge × 1 | ~$151 | ~200-300 |
| **Large** | 1000+ | g5.12xlarge × 2 | ~$302 | ~400-600 |

### Auto-Scaling Group Configuration

```
Auto-Scaling Group: "voice-tutor-gpu"
─────────────────────────────────────
Region: Mumbai (ap-south-1)
Instance type: g5.4xlarge (pilot) → g5.12xlarge (scale)
Purchase option: Spot (with On-Demand fallback)

Scheduled actions:
  04:25 PM → Set desired capacity: 1 (session start)
  06:30 PM → Set desired capacity: 0 (session end)

Scaling policies:
  Scale up: If GPU utilization > 70% for 5 min → +1 instance
  Scale down: If GPU utilization < 30% for 10 min → -1 instance

Spot interruption:
  Action: Auto-restart
  Expected interruption rate: ~5-10% for g5 in Mumbai
```

### Cost Model Summary

| Phase | Student Count | Instance | Hours/Month | Monthly Cost (Spot) |
|-------|--------------|----------|-------------|---------------------|
| **Pilot** | 100 | g5.4xlarge × 1 | 52.8 | **~$27** |
| **Pilot (On-Demand)** | 100 | g5.4xlarge × 1 | 52.8 | **~$104** |
| **Growth** | 300 | g5.4xlarge × 2 | 52.8 | **~$54** |
| **Scale** | 500 | g5.12xlarge × 1 | 52.8 | **~$151** |
| **Large** | 1000+ | g5.12xlarge × 2 | 52.8 | **~$302** |

**Annual pilot cost (Spot): ~$324/year** — less than one month of the old 7-hour model.

---

## Architecture

```
AUTO-SCALING GROUP: voice-tutor-gpu
─────────────────────────────────────

Scheduled start/stop:
  04:25 PM ──→ Launch 1 g5.4xlarge (Spot)
  06:30 PM ──→ Terminate all instances

During active session (4:30-6:30 PM):
  Student asks complex question
    │
    ▼
  API Gateway → TTS Service
    │
    ├── If GPU available → Generate TTS audio (2-3 sec)
    │
    └── If GPU at capacity → Auto-scaling adds instance
          │
          └── Queue request → Generate when ready

Idle handling:
  GPU utilization < 30% for 10 min → Scale down

Cost flow:
  g5.4xlarge Spot: ~$0.51/hr × 52.8 hrs = ~$27/month (pilot)
  g5.12xlarge Spot: ~$2.90/hr × 52.8 hrs = ~$151/month (scale)
  AWS Activate credit: -$1,000 (one-time offset)
```

---

## Alternatives Considered

### 1. g5.xlarge at 2 Hours (Same Instance, Fewer Hours)
**Rejected:** g5.xlarge at 2 hours (~$31/month Spot) handles only ~15-25 concurrent. For 100 students, that's borderline. For 500 students, you'd need 5-6 instances. g5.12xlarge at 2 hours (~$151) handles 200-300 concurrent in a single instance — same cost, way more capacity, way simpler.

### 2. Multiple g5.xlarge Instances (Horizontal Scaling)
**Rejected:** 5× g5.xlarge at 2 hours = ~$155/month, complex, 5 instances to manage. 1× g5.12xlarge at 2 hours = ~$151/month, simple, 1 instance. Same cost, less complexity.

### 3. On-Demand Only (No Spot)
**Rejected:** Spot saves ~50%. The predictable schedule (same start/stop times daily) reduces interruption risk. Auto-restart handles the rare case.

### 4. Reserved Instances (1-Year Commitment)
**Rejected for pilot:** For 3-6 months pilot, Spot or On-Demand is more flexible. Reserved can be considered for production (1+ year).

### 5. SageMaker for TTS Inference
**Rejected:** Adds operational overhead with marginal benefit over EC2 auto-scaling for a single model.

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-11-07 | Initial ADR. g5.xlarge pilot (7 hours, ~$109/month). Scaling to g5.4xlarge/g5.12xlarge. | masterpod (Strategy & Capital) |
| v1.1 | 2026-11-07 | Schedule reduced to 2 hours. GPU sizing upgraded: g5.4xlarge pilot (~$27/month), g5.12xlarge scale (~$151/month). Bigger instance for fewer hours. | masterpod (Strategy & Capital) |
