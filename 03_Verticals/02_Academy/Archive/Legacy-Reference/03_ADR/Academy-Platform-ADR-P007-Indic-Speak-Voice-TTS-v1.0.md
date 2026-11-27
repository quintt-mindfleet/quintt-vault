---
title: "Academy Platform ADR P-007 — Indic-Speak as Voice Tutor TTS Model"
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
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P008-Scheduled-Cohort-Voice-Tutor-v1.0]]"
  - "[[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0.md
tags: [vertical-adr, academy-platform, tts, voice-tutor, indic-speak, ai4bharat, huggingface, locked]
---

> **Programme link (2026-11-07).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 7 November 2026 — hosting, region, GPU sizing — sits in `02_Functions/03_Engineering-and-Technology/`.
> Where this document and function documents disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.**

# Academy Platform ADR P-007 — Indic-Speak as Voice Tutor TTS Model

> **Sub-ADR under** [[Platform-Architecture-ADR-v1.0]] (umbrella). Governs the text-to-speech (TTS) model selection for the Academy Intelligent Tutor's voice output, the language coverage for Indian regional languages, and the model source and licensing.

---

## Intent

1. **Select the TTS model** for the Academy Tutor's voice output — converting text responses to natural-sounding speech in Indian regional languages.
2. **Define language coverage** — which Indian languages the tutor voice can speak, and why these languages matter for the target market.
3. **Establish the model source and licensing** — where the model is hosted, how it is deployed, and under what license.

---

## Scope

**This ADR governs:**
- The TTS model technology for the Academy Tutor voice output
- Language coverage (which Indian regional languages are supported)
- Model source (HuggingFace), deployment method, and licensing
- Voice characteristics (speaker diversity, emotion rendering, customization)

**This ADR does NOT govern:**
- Text tutor output — governed by [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] (LLM text generation)
- Voice tutor scheduling — governed by [[Academy-Platform-ADR-P008-Scheduled-Cohort-Voice-Tutor-v1.0]]
- GPU instance sizing and scaling — governed by [[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.0]]
- RAG pipeline for tutor content — governed by [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]
- Qdrant persona LTM/STM — governed by [[Vector-Memory-Architecture-ADR-v1.0]]; unchanged by this decision

---

## Context

### The Problem: No Indian Language TTS on AWS Bedrock

AWS Bedrock does not offer text-to-speech models with Indian regional language support. The available TTS models on Bedrock (Amazon Polly) support a limited set of languages, and Indian regional languages (Tamil, Hindi, Bengali, Kannada, Telugu, Marathi, etc.) are either absent or of limited quality.

The Academy Tutor serves Indian educational institutions where students learn in regional languages. The tutor must be able to speak in the student's language, not just English.

### The Solution: Indic-Speak (AI4Bharat)

**Indic-Speak** is a multilingual text-to-speech model developed by AI4Bharat in collaboration with the HuggingFace audio team. It is the successor to **Indic Parler-TTS**, offering improved quality and broader language coverage.

**Key capabilities:**
- **22 Indian languages** supported (Assamese, Bengali, Bodo, Chhattisgarhi, Dogri, English, Gujarati, Hindi, Kannada, Konkani, Maithili, Malayalam, Manipuri, Marathi, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Tamil, Telugu, Urdu)
- **69+ unique speakers** across supported languages
- **Emotion rendering** — 10 languages support emotion-specific prompts (Happy, Sad, Narration, Conversation, Anger, Fear, Disgust, Surprise, Command, Proper Noun, News)
- **Descriptive prompt control** — pitch, speaking rate, expressivity, background noise, reverberation, voice quality
- **Speaker consistency** — named speakers (e.g., "Jaya" for Tamil, "Rohit" for Hindi) for consistent tutor voice
- **Auto language detection** — the model detects the language from the input text; no need to specify language separately

### Why Indic-Speak Over Alternatives

| Option | Indian Languages | Quality | Cost | Licensing |
|--------|-----------------|---------|------|-----------|
| **AWS Polly (Bedrock)** | Limited (Hindi only) | Good | Per-character | AWS |
| **Google Cloud TTS** | Several Indian languages | Good | Per-character | Google |
| **Azure TTS** | Several Indian languages | Good | Per-character | Microsoft |
| **Indic Parler-TTS (older)** | 20 languages | Good | Free (self-hosted) | Apache 2.0 |
| **Indic-Speak (selected)** | 22 languages | Better | Free (self-hosted) | Apache 2.0 |

**Why self-hosted over cloud API:**
- Cloud TTS APIs charge per-character, which scales unpredictably with student usage
- Self-hosted on GPU gives full control over cost (scheduled hours, spot instances)
- No vendor lock-in — the model is open-source and can be moved to any infrastructure
- The scheduled cohort model (ADR P-008) reduces GPU cost to ~$109/month for pilot

### Language Coverage for Target Market

The Academy serves Indian educational institutions. The primary markets are:
- **Tamil Nadu** — Tamil language primary, English secondary
- **Maharashtra** — Marathi primary, English secondary
- **Karnataka** — Kannada primary, English secondary
- **Andhra Pradesh / Telangana** — Telugu primary, English secondary
- **West Bengal** — Bengali primary, English secondary
- **Gujarat** — Gujarati primary, English secondary

Indic-Speak covers all these languages with high-quality native speaker models.

---

## Decision

| Component | Decision | Rationale |
|-----------|----------|-----------|
| **TTS Model** | Indic-Speak (AI4Bharat / HuggingFace) | 22 Indian languages, best quality, open-source |
| **Model Source** | HuggingFace Hub (`ai4bharat/indic-speech` or equivalent) | Official release, community-validated |
| **Deployment** | Self-hosted on AWS EC2 GPU instance | Full cost control, scheduled hours, no per-character pricing |
| **License** | Apache 2.0 | Commercially usable, no licensing restrictions |
| **Language Support** | 22 Indian languages + English | Covers all target market languages |
| **Voice Consistency** | Named speakers per language (e.g., "Jaya" for Tamil) | Consistent tutor voice across sessions |
| **Emotion Support** | Enabled for 10 languages (Happy, Narration, Conversation, etc.) | Enhances tutor engagement and naturalness |
| **Language Detection** | Auto-detect from input text | No need to specify language; simpler integration |

---

## Architecture

```
Tutor LLM (text response in student's language)
    │
    ▼
TTS Module (Indic-Speak)
    │
    ├── Prompt: Student's language text (e.g., Tamil: "வணக்கம், இன்று என்ன கற்போம்?")
    │
    ├── Description: "Jaya's voice, warm and encouraging tone, clear audio"
    │     [Controls: pitch, rate, emotion, voice quality]
    │
    ▼
Audio generation (Indic-Speak model on GPU)
    │
    ▼
Audio stream → Student's device

─────────────────────────────────────────────────────
VOICE TUTOR SCHEDULE (see ADR P-008):
  Morning:    10:00 AM – 1:00 PM
  Break:      1:00 PM – 4:30 PM (pre-recorded message + text routing)
  Evening:    4:30 PM – 8:30 PM
  Days:       Monday – Saturday

GPU (see ADR P-009):
  Instance:   g5.xlarge (1x A10G GPU, Mumbai region)
  Purchase:   Spot (preferred) / On-Demand (fallback)
  Cost:       ~$109/month (Spot) / ~$219/month (On-Demand)
```

---

## Alternatives Considered

### 1. AWS Polly (Amazon TTS on Bedrock)
**Rejected:** Only supports Hindi among Indian languages. Cannot serve Tamil, Bengali, Kannada, Telugu, Marathi, or Gujarati students. Per-character pricing at scale becomes expensive.

### 2. Google Cloud Text-to-Speech
**Rejected:** Supports several Indian languages, but per-character pricing. Self-hosting is not possible. Vendor lock-in.

### 3. Azure Cognitive Services TTS
**Rejected:** Similar to Google — supports Indian languages but per-character pricing, no self-hosting.

### 4. Indic Parler-TTS (older version)
**Rejected:** Indic-Speak is the successor with 22 languages (vs 20) and better quality. The HF page itself recommends Indic-Speak over Parler-TTS.

### 5. Coqui TTS / XTTS
**Rejected:** Good multilingual support but not specifically tuned for Indian languages. Lower quality for regional languages compared to Indic-Speak.

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-11-07 | Initial ADR. Indic-Speak selected as TTS model. 22 Indian languages, Apache 2.0 license, self-hosted on GPU. | masterpod (Strategy & Capital) |
