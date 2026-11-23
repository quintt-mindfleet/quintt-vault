# Quintuple Academy — Kaggle Batch Voiceover Generation Deliverable Package

**Product:** Quintuple Academy (formerly MindFleet Academy Platform)  
**Lane:** Founder-owned Kaggle batch-audio generation lane  
**Owner:** Anand Ganesan (Founder & MD)  
**Date:** 2026-11-16  
**Status:** Approved Batch Generation in Progress — Slice 1 Trilingual & Common Scripts Complete (QC Passed)  

---

## 1. Operating Boundaries and Safety Rules

This package is produced under strict operational constraints defined in `07_Operations/Project-Tracking/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0.md` (§5, R3):

1. **Kaggle Sandbox Isolation:** All audio generation takes place strictly in Kaggle GPU notebooks. No AWS CLI commands, EC2/GPU instances, S3 buckets, or IAM changes are executed or authorized here.
2. **No Production Integration:** Output is classified as *production-quality batch output pending Founder approval and later integration*. It is not connected to Academy API, RDS, Cognito, frontend, or live tutor services.
3. **No Student Personal Data:** No student names, personal profiles, or learner-specific audio are generated.
4. **Verbatim Script Fidelity:** Curriculum teaching prose is preserved word-for-word. No factual statements, regulatory citations, or framework names have been altered, shortened, or translated.
5. **No Scope Expansion:** FDE scripts, assessment banks, answer keys, and trainer-only materials are strictly excluded.
6. **No Vault Path Changes:** The existing Vault path `03_Verticals/03_MindFleet-Academy-Platform/` is preserved intentionally while the vault-wide rename remains deferred.

---

## 2. Governing Vault Authority Set

| Document Path | Role | Key Rulings |
|---|---|---|
| `07_Operations/Project-Tracking/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0.md` | Execution Authority | R3: Voice tutor and AWS TTS deployment are out of scope for launch. Kaggle batch generation is separate Founder-owned lane. |
| `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0.md` | Model Authority | Selected model family: Indic-Speak / AI4Bharat Indic Parler-TTS. Apache-2.0 license. 22+ languages, named-speaker consistency. |
| `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0.md` | Voiceover Product Authority | Pre-generated lesson audio, available 24/7 with no GPU at playback time. Teaching scripts, branching alternatives (`script`, `alt:analogy`, `alt:eli5`, `alt:examples`), common time-based greetings and closings. |
| `03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/INDEX-Tutor-Scripts.md` | Script Authority | 25 lessons across Tier 1 (10) and Tier 2 (15). Complete in English; Tier 1 Tamil translations pending rollout. |
| `03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Programme-Blueprint/build-packets/BUILD-C2-C5-voiceover-schema-and-serve-v1.0.md` | Integration Reference Only | Downstream schema mapping: `lesson_id`, `language`, `segment`, `audio_key`, `duration_ms`, `model_id`, `script_sha256`. |

---

## 3. Approved Voices & Rollout Strategy

Per Founder ruling:
- **Approved English Voice:** `Kavya` (warm, pedagogical classroom educator tone; clear Indian English enunciation at ~140 WPM).
- **Approved Tamil Voice:** `Anitha` (warm, explanatory classroom teacher; native Tamil prosody with clear English technical term delivery at ~120 WPM).
- **Approved Hindi Voice:** `Rohit` (steady, formal explanatory cadence at ~125 WPM).
- **Batch Sequencing Policy:**
  1. **Slice 1 (Completed):** Lesson 1 (`WS-T1-S01`) Trilingual Complete (`en`, `ta`, `hi`) — 12 assets + Common Reusable Voiceover Assets (`en`, `ta`, `hi`) — 27 assets = **39 approved assets generated and verified**.
  2. **Slice 2 (Next Target):** Complete AI Governance Program Tier 1 (Lessons `WS-T1-S01` through `WS-T1-S10`) across all 3 languages = **120 assets**.
  3. **Slice 3 (Deferred Target):** AI Governance Program Tier 2 (Lessons `WS-T2-S01` through `WS-T2-S15`) across all 3 languages = **180 assets**.

---

## 4. Package Structure

```text
quintuple_academy_tts_batch/
├── README.md                                  # This governing deliverable document
├── notebook-reproduction.md                   # Complete Kaggle GPU T4 reproduction runbook
├── notebooks/
│   └── quintuple-academy-batch-tts.ipynb      # Standalone executable Kaggle batch notebook
├── manifests/
│   ├── source-inventory.csv                  # Complete read-only inventory (300 assets across 75 scripts)
│   ├── approved-batch-manifest.jsonl          # Candidate batch manifest with rollout phases
│   ├── generation-ledger.jsonl                # Checkpoint ledger tracking render state per asset (327 rows)
│   ├── rendered-batch-summary.json            # Exact metadata and QC metrics for rendered assets
│   └── exceptions.jsonl                       # Provenance discrepancies and draft status audit
├── audio/
│   ├── preview/                               # Technical preview audio samples (WAV masters + MP3 derivatives)
│   │   ├── preview-WS-T1-S01-en-kavya.mp3
│   │   ├── preview-WS-T1-S01-en-aman.mp3
│   │   ├── preview-WS-T1-S01-ta-anitha.mp3
│   │   ├── preview-WS-T1-S01-ta-jaya.mp3
│   │   ├── preview-WS-T1-S01-ta-arun.mp3
│   │   └── preview-manifest.json
│   └── approved/                              # Output target tree (<lesson_id>/<language>/<segment>.mp3)
│       ├── WS-T1-S01/                         # Lesson 1 Trilingual Assets (12 assets: en, ta, hi)
│       │   ├── en/ [script, alt-analogy, alt-eli5, alt-examples] (.wav + .mp3)
│       │   ├── ta/ [script, alt-analogy, alt-eli5, alt-examples] (.wav + .mp3)
│       │   └── hi/ [script, alt-analogy, alt-eli5, alt-examples] (.wav + .mp3)
│       └── common/                            # General Reusable Voiceover Assets (27 assets: en, ta, hi)
│           ├── en/ [greetings: morning/afternoon/evening, closings: standard/next/assessment, cues]
│           ├── ta/ [greetings: morning/afternoon/evening, closings: standard/next/assessment, cues]
│           └── hi/ [greetings: morning/afternoon/evening, closings: standard/next/assessment, cues]
├── qc/
│   ├── qc-report.md                           # Automated technical quality control report & gate criteria
│   └── listening-review-checklist.md          # Human listening review protocol (8 evaluation dimensions)
├── hashes/
│   └── SHA256SUMS.txt                         # Full cryptographic checksum ledger of all files
└── logs/
    ├── environment-and-model-ledger.json      # Runtime, model revision, hyperparameters & specifications
    └── package-versions.txt                   # Exact pinned Python dependency versions
```

---

## 5. Rendered Assets Summary (Slice 1)

### Lesson 1 (`WS-T1-S01`) — Trilingual Teaching Scripts
- **English (`en`):**
  - `WS-T1-S01/en/script.mp3` (10m 36.6s, 1484 words, Kavya, Peak: -1.51 dBFS, QC: PASS)
  - `WS-T1-S01/en/alt-analogy.mp3` (1m 12.6s, 168 words, Kavya, Peak: -1.51 dBFS, QC: PASS)
  - `WS-T1-S01/en/alt-eli5.mp3` (1m 09.2s, 160 words, Kavya, Peak: -1.51 dBFS, QC: PASS)
  - `WS-T1-S01/en/alt-examples.mp3` (2m 05.3s, 291 words, Kavya, Peak: -1.51 dBFS, QC: PASS)
- **Tamil (`ta`):**
  - `WS-T1-S01/ta/script.mp3` (9m 43.1s, 1164 words, Anitha, Peak: -1.51 dBFS, QC: PASS)
  - `WS-T1-S01/ta/alt-analogy.mp3` (1m 03.1s, 124 words, Anitha, Peak: -1.51 dBFS, QC: PASS)
  - `WS-T1-S01/ta/alt-eli5.mp3` (1m 04.6s, 127 words, Anitha, Peak: -1.51 dBFS, QC: PASS)
  - `WS-T1-S01/ta/alt-examples.mp3` (1m 59.1s, 236 words, Anitha, Peak: -1.51 dBFS, QC: PASS)
- **Hindi (`hi`):**
  - `WS-T1-S01/hi/script.mp3` (12m 13.6s, 1526 words, Rohit, Peak: -1.51 dBFS, QC: PASS)
  - `WS-T1-S01/hi/alt-analogy.mp3` (1m 22.7s, 171 words, Rohit, Peak: -1.51 dBFS, QC: PASS)
  - `WS-T1-S01/hi/alt-eli5.mp3` (1m 13.1s, 151 words, Rohit, Peak: -1.51 dBFS, QC: PASS)
  - `WS-T1-S01/hi/alt-examples.mp3` (2m 42.8s, 338 words, Rohit, Peak: -1.51 dBFS, QC: PASS)

### Common Reusable Scripts across All Lessons (Trilingual)
- **Time-based Greetings (9 assets):** `greeting:morning`, `greeting:afternoon`, `greeting:evening` (en, ta, hi).
- **Session Closings (9 assets):** `closing:standard`, `closing:next_lesson`, `closing:assessment` (en, ta, hi).
- **Branching Cues (9 assets):** `cue:analogy`, `cue:eli5`, `cue:examples` (en, ta, hi).

---

## 6. Downstream Conceptual Contract Mapping

When approved voiceover assets are later integrated via `BUILD-C2-C5-voiceover-schema-and-serve-v1.0.md`, each asset maps directly to the `public.lesson_voiceovers` schema:

| Schema Column | Value in Delivery Asset |
|---|---|
| `lesson_id` | Lesson UUID (e.g. `be67feac-8b76-48ce-8488-41bd40e2b5b2` for WS-T1-S01; common anchor UUID for common scripts) |
| `language` | `'en'`, `'ta'`, or `'hi'` (BCP-47 short code) |
| `segment` | `'script'`, `'alt:analogy'`, `'alt:eli5'`, `'alt:examples'`, `'greeting:morning'`, etc. |
| `audio_key` | `{lesson_id}/{language}/{segment}.mp3` |
| `byte_length` | Exact MP3 file byte length (e.g. 1,526,808 bytes for WS-T1-S01 EN script) |
| `duration_ms` | Exact duration in milliseconds (e.g. 636,600 ms for WS-T1-S01 EN script) |
| `model_id` | `'ai4bharat/indic-parler-tts'` |
| `script_sha256` | SHA-256 of the cleaned spoken teaching prose |
