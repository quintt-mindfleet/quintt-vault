---
title: "Academy Platform ADR P-010 — Lesson Voiceover Model"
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
  - "[[Academy-Platform-ADR-P008-Scheduled-Premium-Mentor-v1.1]]"
  - "[[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.1]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
vault_path: Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0.md
tags: [vertical-adr, academy-platform, lesson-voiceover, pre-generated-audio, teaching-script, branching-audio, name-recording, locked]
---

> **Programme link (2026-11-07).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 7 November 2026 — hosting, region, GPU sizing — sits in `02_Functions/03_Engineering-and-Technology/`.
> Where this document and function documents disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.**

# Academy Platform ADR P-010 — Lesson Voiceover Model

> **Sub-ADR under** [[Platform-Architecture-ADR-v1.0]] (umbrella). Governs the lesson voiceover — pre-generated audio where the tutor teaches each lesson in a conversational, one-on-one style. Available 24/7 with no GPU at playback time. Includes personalized greetings, student name audio, teaching scripts, and branching alternatives.

---

## Intent

1. **Define the lesson voiceover model** — pre-generated audio per lesson, available 24/7, no GPU at playback.
2. **Define the audio segments** — greeting (time-based), student name, lesson script, and branching alternatives.
3. **Define the name recording flow** — mandatory, one-time, during interactive tutor hours.
4. **Define the teaching script format** — conversational, one-on-one style (not reading). LLM-drafted, teacher-reviewed.
5. **Define the language strategy** — phased rollout of regional languages.
6. **Define the GPU cost model** — negligible (one-time batch generation).

---

## Scope

**This ADR governs:**
- Lesson voiceover model (pre-generated audio, 24/7 playback)
- Audio segments: greeting, student name, lesson script, alternatives
- Name recording flow (mandatory, during tutor hours)
- Teaching script format and generation
- Branching audio (analogy, ELI5, examples)
- Language strategy (phased)
- Audio storage (S3) and delivery
- Regeneration (on lesson content update)
- GPU cost model (batch generation)

**This ADR does NOT govern:**
- TTS model selection — governed by [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]]
- Interactive voice tutor schedule — governed by [[Academy-Platform-ADR-P008-Scheduled-Premium-Mentor-v1.1]]
- Interactive voice tutor GPU sizing — governed by [[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.1]]
- Text tutor — always available, LLM API only
- Lesson content authoring — separate content pipeline

---

## Context

### Why Lesson Voiceover Exists

The lesson voiceover is the **primary learning tool** for MindFleet Academy students. When a student opens a lesson, the tutor is already there — greeting them by name, teaching the lesson in a conversational style, offering alternative explanations.

This is not a chatbot. It's not a recorded video. It's a voice that knows the student's name, speaks their language, and teaches the lesson like a private tutor.

### Why Pre-Generated (Not On-Demand)

Generating audio on-demand would require GPU at the time the student opens the lesson. This contradicts the scheduled model (ADR P-008) and the 24/7 availability goal.

Pre-generated audio solves this:
- All audio is generated once (batch), stored in S3
- Playback requires no GPU — students can listen at 2 AM
- Consistent quality — same script every time
- GPU cost is negligible (one-time per lesson per language)

### Why Teaching Scripts (Not Reading)

The lesson voiceover is not "text-to-speech of the lesson content." It's a tutor **teaching** the lesson — with analogies, examples, engagement, and personality. This requires a teaching script that's different from the lesson text.

**Lesson text (input):**
```
AI Governance Frameworks — NIST AI RMF 1.0
The NIST AI Risk Management Framework is a voluntary framework
designed to help organizations manage AI risks...
```

**Tutor script (what the tutor says):**
```
"Good morning students! Today we're going to understand AI Governance
Frameworks. Now, you might be wondering — why do we need rules for AI?
Think of it like traffic rules on a road. Without traffic rules,
everyone would drive however they want, and accidents would happen.
AI works the same way..."
```

### Why Branching Audio

Students learn differently. Some need analogies. Some need the simplest possible explanation. Some need real-world examples. The lesson voiceover offers **branching audio** — at key points, the student can choose an alternative explanation.

```
[Main script]
  "...think of AI governance like traffic rules on a road..."
  │
  ├── [Need more understanding] → Alternative: different analogy
  ├── [Need more clarity] → Alternative: ELI5 (Explain Like I'm 5)
  └── [Got it, continue] → Continue with main script
```

All audio segments are pre-generated — no GPU at playback time.

### Why Student Name Audio

Personalization matters. A tutor who knows your name feels real. The student's name is recorded as audio once, during the interactive tutor window, and reused across all lessons.

```
"Good afternoon, Rahul, let's begin today's lesson..."
  ├── "Good afternoon" → Pre-stored greeting (time-based)
  ├── "Rahul" → Student's name audio (from profile)
  └── "let's begin..." → Pre-stored lesson script
```

---

## Decision

| Component | Decision | Rationale |
|-----------|----------|-----------|
| **Model** | Pre-generated audio, 24/7 playback | No GPU at playback; available anytime |
| **Greeting** | 3 time-based variants (morning/afternoon/evening) | Pre-stored; system detects time and selects |
| **Student name** | Recorded once during tutor hours, saved to profile | Mandatory; one-time; reused across all lessons |
| **Name language** | English mandatory + one optional regional language | ~98% of students prefer one regional language |
| **Name recording** | Auto-confirmation on first tutor interaction | Student listens, confirms, saves |
| **Name notification** | Sent during tutor hours if not completed | Ensures all students complete setup |
| **Lesson script** | Teaching style (not reading); LLM-drafted, teacher-reviewed | Like a real tutor teaching, not reading text |
| **Alternatives** | Analogy, ELI5, examples — pre-generated, branching | Student chooses how to learn best |
| **Playback** | Segment concatenation; no GPU at playback | Greeting + name + script = combined audio |
| **Languages** | Phase 1: English, Tamil, Hindi; Phase 2: Telugu, Malayalam; Phase 3: all 22 | Phased rollout based on student demand |
| **Storage** | S3 (audio files per lesson per language) | ~$0.09/month for 100 lessons |
| **Regeneration** | On lesson content update — all segments regenerated | Ensures audio matches updated content |
| **GPU cost** | Negligible (one-time batch, ~$3-5 per language batch) | 100 lessons × 4 segments × 3 languages = ~1,200 audio files |

### Audio Segments

```
LESSON: "AI Governance Frameworks"
─────────────────────────────────────

1. GREETING (pre-stored, 3 variants)
   "Good morning,"
   "Good afternoon,"
   "Good evening,"
   → Selected by system based on current time

2. STUDENT NAME (from profile)
   "Rahul"
   → Recorded once during tutor hours
   → Stored in student's audio profile

3. MAIN SCRIPT (pre-stored, teaching style)
   "Let's begin today's lesson on AI Governance Frameworks.
    Think of it like traffic rules on a road..."
   → One per lesson per language

4. ALTERNATIVES (pre-stored, branching)
   Alternative 1: "Actually, let me explain with a different analogy..."
   Alternative 2: "Okay, let me explain it super simply..."
   Alternative 3: "Here's a real-world example..."
   → Played when student clicks a choice during playback
```

### Playback Flow

```
Student opens lesson at 3:30 PM
    │
    ▼
System detects time → "Good afternoon" (pre-stored)
    │
    ▼
Student's name audio → "Rahul" (from profile)
    │
    ▼
Lesson script → "Let's begin today's lesson..." (pre-stored)
    │
    ▼
Playback: "Good afternoon, Rahul, let's begin today's lesson on
           AI Governance Frameworks..."
    │
    ├── [Continue] → rest of main script
    ├── [Need more understanding] → alternative 1 (analogy)
    ├── [Need more clarity] → alternative 2 (ELI5)
    └── [Need more examples] → alternative 3 (real-world)
```

### Name Recording Flow

```
FIRST VOICE TUTOR INTERACTION (4:30-6:30 PM, Mon-Sat)
────────────────────────────────────────────────────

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

If student hasn't completed name setup:
  Notification sent during tutor hours:
  "Please complete your voice profile to personalize your learning."
```

### Language Strategy

| Phase | Languages | Lessons | Audio Files | GPU Time |
|-------|-----------|---------|-------------|----------|
| **Phase 1** | English, Tamil, Hindi | 100 | 100 × 4 × 3 = 1,200 | ~2-3 hours |
| **Phase 2** | + Telugu, Malayalam | 100 | 100 × 4 × 5 = 2,000 | ~4-5 hours |
| **Phase 3** | + all 22 Indic-Speak languages | 100 | 100 × 4 × 22 = 8,800 | ~20-25 hours |

**Cost:** Even Phase 3 is ~$15-20 in GPU time. One-time cost per language per lesson.

### Storage Cost

```
100 lessons × 4 segments × 3 min × ~3 MB/min = ~3.6 GB
S3 storage: ~$0.09/month
```

Negligible.

---

## Architecture

```
LESSON VOICEOVER ARCHITECTURE
─────────────────────────────────────────────────────

GENERATION PHASE (one-time, batch):

  Lesson content (text)
    │
    ▼
  Tutor LLM generates teaching script
    ├── Main script (teaching style)
    ├── Alternative 1 (analogy)
    ├── Alternative 2 (ELI5)
    └── Alternative 3 (examples)
    │
    ▼
  Teacher reviews and edits scripts
    │
    ▼
  Indic-Speak TTS converts scripts to audio
    │
    ▼
  Audio stored in S3 (per lesson per language)
    └── lesson_ai_governance_en_main.mp3
    └── lesson_ai_governance_en_analogy.mp3
    └── lesson_ai_governance_en_eli5.mp3
    └── lesson_ai_governance_en_examples.mp3
    └── lesson_ai_governance_ta_main.mp3
    └── ... (per language)

PLAYBACK PHASE (24/7, no GPU):

  Student opens lesson
    │
    ▼
  System detects time → selects greeting
    │
    ▼
  Student's name audio (from profile)
    │
    ▼
  Lesson script (from S3)
    │
    ▼
  Audio concatenated → played to student
    │
    ├── [Continue] → rest of main script
    ├── [Need more understanding] → alternative 1
    ├── [Need more clarity] → alternative 2
    └── [Need more examples] → alternative 3

GREETING GENERATION (pre-stored):
  3 audio files: morning, afternoon, evening
  → Generated once, stored in S3

NAME RECORDING (one-time, during tutor hours):
  Student confirms name → TTS generates name audio
  → Saved to student profile
  → Reused across all lessons
```

---

## Alternatives Considered

### 1. On-Demand Audio Generation
**Rejected:** Would require GPU at playback time. Breaks 24/7 availability. Contradicts scheduled model (ADR P-008). Pre-generation solves this — all audio stored, no GPU needed.

### 2. Per-Student Audio Generation
**Rejected:** Generating complete audio per student (name + greeting + lesson) would require 10,000+ audio files for 100 students × 100 lessons. Pre-generated lesson audio + on-demand greeting is simpler and cheaper.

### 3. Pre-Recorded Human Audio
**Rejected:** Hiring voice actors to record all lessons is expensive, slow to update, and doesn't scale to 22 languages. TTS-generated audio is consistent, scalable, and easy to regenerate.

### 4. Reading Lesson Text (No Teaching Script)
**Rejected:** Text-to-speech of the lesson content sounds robotic and un engaging. Teaching scripts add analogies, examples, and personality — making it feel like a real tutor.

### 5. Single Audio Per Lesson (No Alternatives)
**Rejected:** Students learn differently. Some need analogies, some need ELI5, some need examples. Branching audio lets students choose what works for them. All alternatives are pre-generated — no extra cost at playback.

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-11-07 | Initial ADR. Pre-generated audio model. Teaching scripts (LLM-drafted, teacher-reviewed). Branching alternatives (analogy, ELI5, examples). Student name recording (mandatory, during tutor hours). Phased language rollout. GPU cost: negligible. | masterpod (Strategy & Capital) |
