---
title: "Academy Platform ADR P-008 — Scheduled Premium Mentor Model for Interactive Voice Tutor"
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
  - "[[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.1]]"
  - "[[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
vault_path: Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P008-Scheduled-Premium-Mentor-v1.1.md
tags: [vertical-adr, academy-platform, voice-tutor, schedule, premium-mentor, complex-questions, locked]
---

> **Programme link (2026-11-07).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 7 November 2026 — hosting, region, GPU sizing — sits in `02_Functions/03_Engineering-and-Technology/`.
> Where this document and function documents disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.**

# Academy Platform ADR P-008 — Scheduled Premium Mentor Model for Interactive Voice Tutor

> **Sub-ADR under** [[Platform-Architecture-ADR-v1.0]] (umbrella). Governs the interactive voice tutor's operating schedule, the premium mentor positioning (complex questions only), the triage model between text tutor and voice mentor, and the name confirmation flow.
>
> **v1.1 (2026-11-07):** Schedule reduced from 7-hour two-session model to a 2-hour single session (4:30–6:30 PM). Interactive tutor repositioned as premium mentor for complex questions only. Lesson voiceover (ADR P-010) handles primary learning. Text tutor handles routine questions.

---

## Intent

1. **Define the interactive voice tutor schedule** — a 2-hour daily window, positioned as premium mentor time.
2. **Establish the triage model** — text tutor handles routine questions (24/7); voice mentor handles complex questions (scheduled).
3. **Position the interactive voice tutor as premium** — not the primary learning tool (lesson voiceover is), not the primary Q&A tool (text tutor is). It is the "mentor experience."
4. **Define the name confirmation flow** — first-time, one-time, during the interactive tutor window.

---

## Scope

**This ADR governs:**
- Interactive voice tutor schedule (2 hours, single session)
- Premium mentor positioning (complex questions only)
- Text tutor triage (routine questions, 24/7)
- Name confirmation flow (first-time, one-time)
- Product positioning and messaging

**This ADR does NOT govern:**
- TTS model selection — governed by [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]]
- GPU sizing and scaling — governed by [[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.1]]
- Lesson voiceover model — governed by [[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]]
- Text tutor content and RAG pipeline — governed by [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]

---

## Context

### Why the Interactive Voice Tutor Exists

The lesson voiceover (ADR P-010) handles primary learning — the tutor teaches each lesson via pre-generated audio, available 24/7. The text tutor handles routine Q&A — students type questions, get text answers, 24/7.

The interactive voice tutor exists for a specific purpose: **complex questions that need voice explanation.** When a student is stuck on a deep concept, confused about real-world application, or needs a mentor's perspective, they can talk to the voice tutor in real-time.

This is the "professor's office hours" experience — not for every question, but for the ones that need a human-like voice conversation.

### Why 2 Hours (Not 7)

The original model had 7 hours/day (two sessions with a break). This was over-provisioned:

- Lesson voiceover covers primary learning (24/7, pre-generated)
- Text tutor covers routine Q&A (24/7)
- Interactive voice tutor is for complex questions only — a subset of usage

With only 2 hours, we can afford a much larger GPU instance (see ADR P-009), giving more students concurrent access during the peak homework window.

**4:30 PM – 6:30 PM** is when students start homework after school. They've listened to lesson voiceovers during the day. They might have complex follow-up questions they want to ask in voice. Two hours covers this peak period.

### The Triage Model

```
STUDENT QUERY TRIAGE
────────────────────

Student has a question
    │
    ├── Simple/routine? → Text Tutor (24/7)
    │   "What is AI governance?"
    │   "Define NIST framework"
    │   → Text response, instant, no GPU
    │
    └── Complex/needs voice? → Interactive Voice Tutor (2 hrs)
        "I'm confused about how NIST applies to real AI systems..."
        "Can you explain this with a real-world example?"
        → Voice response, like talking to a mentor
        → Available 4:30–6:30 PM, Mon–Sat
```

This is exactly how a real mentor works — you don't go to your professor for "what is a neural network?" You go when you're stuck on something deep.

### Name Confirmation

The student's name audio is recorded during the interactive voice tutor window. This is a one-time interaction:

1. Student opens voice tutor for the first time
2. Tutor says: "Please confirm your name"
3. TTS generates name audio
4. Student listens and confirms
5. Audio saved to profile

This uses the scheduled GPU but only for a few seconds. The name audio is then reused across all lesson voiceovers (see ADR P-010).

---

## Decision

| Component | Decision | Rationale |
|-----------|----------|-----------|
| **Interactive voice tutor schedule** | 4:30 PM – 6:30 PM (2 hours) | Peak homework window; covers complex follow-up questions |
| **Days** | Monday – Saturday | Covers school week |
| **Daily GPU hours** | 2 hours | 72% cost reduction vs 7-hour model |
| **Positioning** | Premium mentor | Not primary learning (lesson voiceover is), not primary Q&A (text tutor is) |
| **Question scope** | Complex questions only | Like a professor's office hours — for deep, confusing questions |
| **Text tutor** | 24/7, first-line for routine questions | Safety net; handles simple/routine queries instantly |
| **Lesson voiceover** | 24/7, pre-generated (ADR P-010) | Primary learning tool; available anytime |
| **Name confirmation** | First-time, one-time, during tutor window | Student confirms name audio; saved to profile for all lessons |
| **Name language** | English mandatory + one optional regional language | ~98% of students prefer one regional language |
| **Notification** | Sent during tutor hours if name not confirmed | Ensures all students complete name setup |
| **Availability** | All students (free) | Premium experience offered at no cost |

### Standard Interactive Voice Tutor Schedule

```
MONDAY – SATURDAY (ALL INSTITUTIONS)
─────────────────────────────────────

INTERACTIVE VOICE TUTOR (Premium Mentor)
  04:25 PM → GPU auto-start (auto-scaling trigger)
  04:30 PM → Model loading begins (~2-3 min)
  04:33 PM → Voice mentor ready
  04:30 PM – 6:30 PM → Students can ask complex questions
  06:30 PM → Session ends → GPU stops

Outside this window:
  Text Tutor: 24/7 (available)
  Lesson Voiceover: 24/7 (available)
  Voice Mentor: "Available tomorrow 4:30–6:30 PM.
                 Text help is available now."
```

### Name Confirmation Flow

```
FIRST VOICE TUTOR INTERACTION (during 4:30–6:30 PM window)
──────────────────────────────────────────────────

1. Student opens voice tutor for first time
   │
2. Tutor says (TTS): "Hello! I'm your voice mentor.
   Before we begin, let me confirm your name.
   Your name is Rahul, correct?"
   │
3. Student clicks: "Yes, sounds good"
   │
4. Tutor saves name audio to profile:
   └── name_audio_en: "Rahul" (English, mandatory)
   └── name_audio_ta: "Rahul" (Tamil, if selected)
   │
5. Tutor: "Perfect, Rahul! Let's begin..."

FUTURE LESSONS
──────────────────────────────────────────────────
- Name audio retrieved from profile
- Used in all lesson voiceovers (ADR P-010)
- No re-recording needed
```

---

## Architecture

```
STANDARD SCHEDULE (ALL INSTITUTIONS)
─────────────────────────────────────────────────────

┌─────────────────────────────────────────────────┐
│  INTERACTIVE VOICE TUTOR (4:30 PM – 6:30 PM)    │
│  GPU: RUNNING                                    │
│  Voice Mentor: AVAILABLE                         │
│  Text Tutor: AVAILABLE (24/7)                    │
│  Lesson Voiceover: AVAILABLE (24/7)              │
│  Cost: ~$0.51/hr (g5.4xlarge, Spot)             │
└─────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────┐
│  OUTSIDE WINDOW (6:30 PM – 4:30 PM next day)    │
│  GPU: STOPPED ($0)                               │
│  Voice Mentor: OFF                               │
│  Text Tutor: AVAILABLE (24/7)                    │
│  Lesson Voiceover: AVAILABLE (24/7)              │
│  Student sees: "Voice mentor available tomorrow   │
│               4:30–6:30 PM. Text help available."│
└─────────────────────────────────────────────────┘

─────────────────────────────────────────────────────
WEEKENDS (Sunday)
  GPU: STOPPED
  Voice Mentor: OFF
  Text Tutor: AVAILABLE (24/7)
  Lesson Voiceover: AVAILABLE (24/7)
─────────────────────────────────────────────────────

MONTHLY COST (g5.4xlarge, Spot, Mumbai):
  2 hrs/day × 6 days/week × 4.33 weeks = ~52.8 hrs
  ~$0.51/hr × 52.8 = ~$27/month
```

---

## Alternatives Considered

### 1. 7-Hour Two-Session Model (Original v1.0)
**Rejected:** Over-provisioned. Lesson voiceover covers primary learning (24/7, pre-generated). Text tutor covers routine Q&A (24/7). The interactive voice tutor is for complex questions only — a subset of usage. 7 hours was wasteful.

### 2. Eliminate Interactive Voice Tutor Entirely
**Rejected:** Voice is more natural than text for some students. The "mentor experience" — a real voice that responds in real-time — is a differentiator. Name confirmation also requires voice interaction. $27–51/month for a premium mentor experience is worth it.

### 3. 24/7 Interactive Voice Tutor
**Rejected:** ~$775/month (g5.xlarge On-Demand, 24/7) vs ~$27–51/month (2-hour window). Most student needs are covered by lesson voiceover + text tutor. The interactive voice tutor is for complex questions during peak homework hours.

### 4. Per-Institution Custom Schedule
**Rejected:** Would stretch GPU window and inflate cost. Standard timing keeps the GPU window fixed at 2 hours/day regardless of institution count.

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-11-07 | Initial ADR. Two-session model (10AM-1PM, 4:30PM-8:30PM) with break. 7 hours/day. | masterpod (Strategy & Capital) |
| v1.1 | 2026-11-07 | Schedule reduced to 2 hours (4:30-6:30 PM). Interactive tutor repositioned as premium mentor for complex questions only. Lesson voiceover (ADR P-010) handles primary learning. Text tutor handles routine questions. Name confirmation during tutor window. | masterpod (Strategy & Capital) |
