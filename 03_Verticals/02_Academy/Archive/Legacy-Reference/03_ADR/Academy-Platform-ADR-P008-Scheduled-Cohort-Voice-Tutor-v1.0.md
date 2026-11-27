---
title: "Academy Platform ADR P-008 — Scheduled Two-Session Cohort Model for Voice Tutor"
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
  - "[[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
vault_path: Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P008-Scheduled-Cohort-Voice-Tutor-v1.0.md
tags: [vertical-adr, academy-platform, voice-tutor, schedule, cohort, break, text-tutor, locked]
---

> **Programme link (2026-11-07).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 7 November 2026 — hosting, region, GPU sizing — sits in `02_Functions/03_Engineering-and-Technology/`.
> Where this document and function documents disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.**

# Academy Platform ADR P-008 — Scheduled Two-Session Cohort Model for Voice Tutor

> **Sub-ADR under** [[Platform-Architecture-ADR-v1.0]] (umbrella). Governs the voice tutor's operating schedule, the two-session cohort model with a mid-day break, the standard timing applied to all institutions, the break experience, and the 24/7 text tutor baseline.

---

## Intent

1. **Define the voice tutor schedule** — when the voice tutor is available, when it takes breaks, and why this schedule benefits both cost and product.
2. **Establish the two-session cohort model** — morning and evening sessions with a mid-day break, creating a structured, classroom-like experience.
3. **Standardize timing across all institutions** — no per-institution customization, to prevent GPU window stretching and cost inflation.
4. **Define the break experience** — pre-recorded tutor message, text routing, and zero GPU cost during the break.
5. **Maintain the 24/7 text tutor** — always-available text help as the safety net, regardless of voice tutor schedule.

---

## Scope

**This ADR governs:**
- Voice tutor operating schedule (sessions, break, days)
- Standard timing policy (same schedule for all institutions)
- Break experience (pre-recorded message, text routing)
- Text tutor availability (24/7 baseline)
- Schedule configuration (global, not per-institution)
- Cold start handling (pre-warm before session)

**This ADR does NOT govern:**
- TTS model selection — governed by [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]]
- GPU instance sizing and scaling — governed by [[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.0]]
- Text tutor content and RAG pipeline — governed by [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]
- Exam season extended hours — not applicable in current scope (own curriculum only); revisit when expanding

---

## Context

### The 24/7 Assumption Problem

Running a GPU-powered voice tutor 24/7 is wasteful. Educational usage is concentrated in specific hours:
- School hours: students studying during the day
- Homework hours: students doing assignments and revision after school
- Late night: minimal usage — students are asleep or not studying

A 24/7 GPU instance costs ~$775/month (g5.xlarge On-Demand). The actual need is ~7 hours/day, reducing cost to ~$219/month (On-Demand) or ~$109/month (Spot). That's a **70% cost reduction**.

### The "Timed Cohort" Product Insight

Restricting voice tutor to specific hours isn't just about cost. It transforms the product:

- **Always-available tutor:** Feels like a search engine. Students use it reactively, sporadically. Low engagement.
- **Timed-cohort tutor:** Feels like a real teacher. Students plan their study time around it. High engagement, high ritual, high retention.

This mirrors how classrooms work — you don't call your teacher at midnight. The constraint creates the value.

### The Two-Session Model with a Break

A single 7-hour block (e.g., 2 PM–9 PM) works for cost, but a two-session model with a break is better:

1. **Morning session (10 AM–1 PM):** Focused study period. Students engage with the tutor for lessons, practice, and questions.
2. **Break (1 PM–4:30 PM):** Tutor "goes on break." Students have lunch, rest, or do other activities. Text tutor remains available.
3. **Evening session (4:30 PM–8:30 PM):** Return with renewed focus. Tutor resumes for homework help and revision.

**Why the break matters:**
- **Authenticity:** A real tutor doesn't work 7 hours straight. "Tutor is on break" is normalizing.
- **Pacing:** Prevents overuse. Students return with fresh energy.
- **Cost:** GPU stops during the break — zero cost for 3.5 hours.
- **Structure:** Creates two natural study sessions, like a school's morning and afternoon classes.

### The "Stretched Schedule" Problem (Why Standard Timing)

If every institution sets its own timing, the GPU window stretches:

```
Institution A: 9 AM – 12 PM, 4 PM – 7 PM
Institution B: 8 AM – 11 AM, 3 PM – 6 PM
Institution C: 11 AM – 2 PM, 5 PM – 8 PM
Institution D: 12 PM – 3 PM, 6 PM – 9 PM

GPU must run: 8 AM – 9 PM = 13 hours/day (vs 7 hours standard)
Cost increase: ~85%
```

**Standard timing for all institutions** keeps the GPU window fixed at 7 hours/day, regardless of how many institutions use it.

### The Text Tutor Safety Net

The text tutor runs 24/7 on LLM API calls (no GPU). This ensures:
- Students always have help, even outside voice hours
- During the break, text help is the routing destination
- After 8:30 PM, text help is the only option
- No student is stranded — the text tutor is the baseline, voice is the premium

---

## Decision

| Component | Decision | Rationale |
|-----------|----------|-----------|
| **Voice tutor schedule** | Two sessions: 10 AM–1 PM, 4:30 PM–8:30 PM | Structured, classroom-like, cost-efficient |
| **Break** | 1 PM–4:30 PM (3.5 hours) | Authenticity, pacing, GPU cost savings |
| **Days** | Monday–Saturday | Covers school + homework hours |
| **Daily GPU hours** | 7 hours (3 + 4) | 70% reduction vs 24/7 |
| **Standard timing** | Same schedule for ALL institutions | Prevents GPU window stretching; predictable cost |
| **Per-institution customization** | None | Would stretch GPU window and inflate cost |
| **Break experience** | Pre-recorded tutor voice message + text routing | Feels like a real teacher; no GPU cost during break |
| **Text tutor** | 24/7 (always on) | Safety net; LLM API calls only, no GPU |
| **Cold start** | Auto-scaling trigger 5 min before session; model pre-warmed | No student experiences degraded experience |
| **Exam season** | Not applicable (current scope: own curriculum only) | Revisit when expanding to third-party institutions |
| **Availability** | All students (no paid tier) | Reduces friction; builds adoption; creates network effects |

### Standard Voice Tutor Schedule

```
MONDAY – SATURDAY (ALL INSTITUTIONS)
─────────────────────────────────────────────
MORNING SESSION
  09:55 AM → GPU auto-start (auto-scaling trigger)
  10:00 AM → Model loading begins (~2-3 min)
  10:03 AM → Voice tutor ready
  10:00 AM – 1:00 PM → Students can use voice tutor
  01:00 PM → Morning session ends → GPU stops

BREAK
  01:00 PM – 4:30 PM → Tutor "on break"
  Pre-recorded voice message plays
  Text tutor: 24/7 (available)
  Voice tutor: OFF
  GPU: STOPPED ($0 cost)

EVENING SESSION
  04:25 PM → GPU auto-start (auto-scaling trigger)
  04:30 PM → Model loading begins (~2-3 min)
  04:33 PM → Voice tutor ready
  04:30 PM – 8:30 PM → Students can use voice tutor
  08:30 PM → Evening session ends → GPU stops

TEXT TUTOR
  Always on, 24/7
  Available during all hours (sessions, break, overnight)
```

### Break Experience

When a student tries to access voice tutor during the break:

```
┌─────────────────────────────────────┐
│  🎵 Playing recorded message...    │
│                                     │
│  "Hello student! I'm taking a     │
│   short break and will be back at  │
│   4:30 PM. You can still reach me   │
│   through text help anytime."       │
│                                     │
│  [ Text Help (24/7) ]              │
│  [ Voice Tutor resumes at 4:30 PM ]│
└─────────────────────────────────────┘
```

The break message is a **one-time pre-recorded audio file** — no GPU required, no real-time generation.

---

## Architecture

```
STANDARD SCHEDULE (ALL INSTITUTIONS)
─────────────────────────────────────────────────────

┌─────────────────────────────────────────────────┐
│  MORNING SESSION (10:00 AM – 1:00 PM)          │
│  GPU: RUNNING                                    │
│  Voice Tutor: AVAILABLE                          │
│  Text Tutor: AVAILABLE                           │
│  Cost: ~$0.15/hr (Spot)                          │
└─────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────┐
│  BREAK (1:00 PM – 4:30 PM)                      │
│  GPU: STOPPED ($0)                               │
│  Voice Tutor: OFF (pre-recorded message)         │
│  Text Tutor: AVAILABLE (24/7)                    │
│  Student sees: "Tutor on break, text help avail" │
└─────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────┐
│  EVENING SESSION (4:30 PM – 8:30 PM)            │
│  GPU: RUNNING                                    │
│  Voice Tutor: AVAILABLE                          │
│  Text Tutor: AVAILABLE                           │
│  Cost: ~$0.15/hr (Spot)                          │
└─────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────┐
│  NIGHT (8:30 PM – 10:00 AM)                     │
│  GPU: STOPPED ($0)                               │
│  Voice Tutor: OFF                                │
│  Text Tutor: AVAILABLE (24/7)                    │
└─────────────────────────────────────────────────┘

─────────────────────────────────────────────────────
WEEKENDS (Sunday)
  GPU: STOPPED
  Voice Tutor: OFF
  Text Tutor: AVAILABLE (24/7)
─────────────────────────────────────────────────────

MONTHLY COST (Spot, Mumbai):
  7 hrs/day × 6 days/week × 4.33 weeks = ~181.6 hrs
  g5.xlarge Spot: ~$0.60/hr × 181.6 = ~$109/month
```

---

## Alternatives Considered

### 1. Single Block Schedule (e.g., 2 PM–9 PM)
**Rejected:** Same cost as two-session model, but lacks the break. The break adds authenticity, pacing, and a second GPU lifecycle (clean start/stop). The two-session model creates a more structured, classroom-like experience.

### 2. Per-Institution Custom Schedule
**Rejected:** If institutions set their own timing, the GPU window stretches to cover the widest range (e.g., 8 AM–9 PM = 13 hours). Cost increases by ~85%. Standard timing keeps the GPU window fixed at 7 hours/day regardless of institution count.

### 3. 24/7 Voice Tutor
**Rejected:** ~$775/month (On-Demand) vs ~$219/month (scheduled). The actual usage is concentrated in 7 hours/day. The remaining 17 hours have minimal usage. 24/7 also removes the "timed cohort" product benefit — the tutor feels like a chatbot, not a real teacher.

### 4. On-Demand Voice Tutor (start on first request)
**Rejected:** Cold start delay of 2–3 minutes for the first student. Scheduled mode pre-warms the model before session start, so no student experiences a wait. The scheduled model also creates a "classroom" rhythm that on-demand lacks.

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-11-07 | Initial ADR. Two-session cohort model with mid-day break. Standard timing for all institutions. 24/7 text tutor baseline. Pre-recorded break message. | masterpod (Strategy & Capital) |
