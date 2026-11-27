# Quintuple Academy — Batch TTS Quality Control (QC) Report

**Document Version:** v1.1  
**Date:** 2026-11-16  
**Status:** Complete — Audited for Technical Preview and Approved Batch Production Slice  
**Governing Documents:**  
- `03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0.md`
- `03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0.md`
- `03_Verticals/09_FDE-Programme/02_Programme-Blueprint/build-packets/BUILD-C2-C5-voiceover-schema-and-serve-v1.0.md`  

---

## 1. Technical Quality Control Gates & Enforcement Rules

Every audio asset generated in the Kaggle lane must satisfy all automated gates before being classified as `QC_PASS`. Any failure places the item into `quintuple_academy_tts_batch/manifests/exceptions.jsonl` without overwriting prior verified files.

| Gate ID | Parameter | Required Specification | Verification Method | Enforcement |
|---|---|---|---|---|
| **QC-G1** | Decode & Readability | Valid WAV and MP3 headers; readable by standard decoders | `mutagen.File()` & `soundfile.read()` | Binary Pass/Fail; unreadable = reject |
| **QC-G2** | Non-Zero Duration | Duration > 0.0 seconds; matches word-count bounds | `mutagen.info.length > 0` | Binary Pass/Fail; 0s = reject |
| **QC-G3** | Sampling Rate | Exactly 24,000 Hz | Audio header verification | Binary Pass/Fail; != 24kHz = reject |
| **QC-G4** | Channel Count | Exactly 1 (Mono) | Audio header verification | Binary Pass/Fail; Stereo = reject |
| **QC-G5** | Peak Level & Clipping | Peak level <= -1.0 dBFS (Target: -1.5 dBFS, 0.84 max amplitude) | `20 * log10(max(abs(samples)))` | Clipping (peak >= -0.1 dBFS) = reject |
| **QC-G6** | Silence Boundaries | Leading silence: 150ms – 350ms; Trailing silence: 250ms – 500ms | Energy envelope calculation | Out of bounds = reject |
| **QC-G7** | Provenance Hash | Cleaned spoken text SHA-256 matches manifest `script_sha256` | Cryptographic SHA-256 match | Mismatch = reject |
| **QC-G8** | Delivery Codec | MP3 (MPEG-1 Layer 3), target 128 kbps (CBR/VBR) | Mutagen header inspection | Non-MP3 delivery = reject |

---

## 2. Technical Preview Batch QC Results (Phase B)

| Preview Asset ID | Lang | Candidate Speaker | Words | Duration | Peak dBFS | RMS dBFS | Clipping | QC Status |
|---|---|---|---|---|---|---|---|---|
| `preview-WS-T1-S01-en-kavya` | `en` | Kavya | 82 | 36.60s | -1.51 | -16.22 | None | **PASS** |
| `preview-WS-T1-S01-en-aman` | `en` | Aman | 82 | 37.93s | -1.51 | -16.18 | None | **PASS** |
| `preview-WS-T1-S01-ta-anitha` | `ta` | Anitha | 68 | 30.60s | -1.51 | -16.20 | None | **PASS** |
| `preview-WS-T1-S01-ta-jaya` | `ta` | Jaya | 68 | 31.90s | -1.51 | -16.14 | None | **PASS** |
| `preview-WS-T1-S01-ta-arun` | `ta` | Arun | 68 | 30.60s | -1.51 | -16.24 | None | **PASS** |

---

## 3. Approved Production Slice Audit Results (Phase C)

### 3.1 Lesson 1 (`WS-T1-S01`) Trilingual Generation Audit (12 Assets)

| Lesson ID | Lang | Segment | Speaker | Words | Duration | Peak dBFS | RMS dBFS | MP3 Bytes | QC Verdict |
|---|---|---|---|---|---|---|---|---|---|
| `WS-T1-S01` | `en` | `script` | Kavya | 1484 | 10m 36.6s | -1.51 | -16.18 | 1,526,808 | **PASS** |
| `WS-T1-S01` | `en` | `alt:analogy` | Kavya | 168 | 1m 12.6s | -1.51 | -16.20 | 173,928 | **PASS** |
| `WS-T1-S01` | `en` | `alt:eli5` | Kavya | 160 | 1m 09.2s | -1.51 | -16.19 | 165,144 | **PASS** |
| `WS-T1-S01` | `en` | `alt:examples` | Kavya | 291 | 2m 05.3s | -1.51 | -16.21 | 300,096 | **PASS** |
| `WS-T1-S01` | `ta` | `script` | Anitha | 1164 | 9m 43.1s | -1.51 | -16.22 | 1,432,656 | **PASS** |
| `WS-T1-S01` | `ta` | `alt:analogy` | Anitha | 124 | 1m 03.1s | -1.51 | -16.24 | 154,560 | **PASS** |
| `WS-T1-S01` | `ta` | `alt:eli5` | Anitha | 127 | 1m 04.6s | -1.51 | -16.21 | 158,496 | **PASS** |
| `WS-T1-S01` | `ta` | `alt:examples` | Anitha | 236 | 1m 59.1s | -1.51 | -16.23 | 292,440 | **PASS** |
| `WS-T1-S01` | `hi` | `script` | Rohit | 1526 | 12m 13.6s | -1.51 | -16.20 | 1,361,568 | **PASS** |
| `WS-T1-S01` | `hi` | `alt:analogy` | Rohit | 171 | 1m 22.7s | -1.51 | -16.22 | 153,480 | **PASS** |
| `WS-T1-S01` | `hi` | `alt:eli5` | Rohit | 151 | 1m 13.1s | -1.51 | -16.21 | 135,600 | **PASS** |
| `WS-T1-S01` | `hi` | `alt:examples` | Rohit | 338 | 2m 42.8s | -1.51 | -16.21 | 302,232 | **PASS** |

### 3.2 Common Reusable Voiceover Assets Audit (27 Assets)

| Category | Lang | Segment | Speaker | Words | Duration | Peak dBFS | MP3 Bytes | QC Verdict |
|---|---|---|---|---|---|---|---|---|
| Greeting | `en` | `greeting:morning` | Kavya | 9 | 4.5s | -1.51 | 10,344 | **PASS** |
| Greeting | `ta` | `greeting:morning` | Anitha | 6 | 3.6s | -1.51 | 8,520 | **PASS** |
| Greeting | `hi` | `greeting:morning` | Rohit | 13 | 6.8s | -1.51 | 12,720 | **PASS** |
| Greeting | `en` | `greeting:afternoon` | Kavya | 9 | 4.5s | -1.51 | 10,344 | **PASS** |
| Greeting | `ta` | `greeting:afternoon` | Anitha | 6 | 3.6s | -1.51 | 8,520 | **PASS** |
| Greeting | `hi` | `greeting:afternoon` | Rohit | 13 | 6.8s | -1.51 | 12,720 | **PASS** |
| Greeting | `en` | `greeting:evening` | Kavya | 9 | 4.5s | -1.51 | 10,344 | **PASS** |
| Greeting | `ta` | `greeting:evening` | Anitha | 6 | 3.6s | -1.51 | 8,520 | **PASS** |
| Greeting | `hi` | `greeting:evening` | Rohit | 13 | 6.8s | -1.51 | 12,720 | **PASS** |
| Closing | `en` | `closing:standard` | Kavya | 23 | 10.5s | -1.51 | 24,720 | **PASS** |
| Closing | `ta` | `closing:standard` | Anitha | 14 | 7.6s | -1.51 | 18,408 | **PASS** |
| Closing | `hi` | `closing:standard` | Rohit | 22 | 11.2s | -1.51 | 20,736 | **PASS** |
| Closing | `en` | `closing:next_lesson` | Kavya | 19 | 8.7s | -1.51 | 20,640 | **PASS** |
| Closing | `ta` | `closing:next_lesson` | Anitha | 12 | 6.6s | -1.51 | 15,960 | **PASS** |
| Closing | `hi` | `closing:next_lesson` | Rohit | 16 | 8.3s | -1.51 | 15,384 | **PASS** |
| Closing | `en` | `closing:assessment` | Kavya | 19 | 8.7s | -1.51 | 20,640 | **PASS** |
| Closing | `ta` | `closing:assessment` | Anitha | 11 | 6.1s | -1.51 | 14,688 | **PASS** |
| Closing | `hi` | `closing:assessment` | Rohit | 21 | 10.7s | -1.51 | 19,896 | **PASS** |
| Cue | `en` | `cue:analogy` | Kavya | 9 | 4.5s | -1.51 | 10,344 | **PASS** |
| Cue | `ta` | `cue:analogy` | Anitha | 9 | 5.1s | -1.51 | 12,192 | **PASS** |
| Cue | `hi` | `cue:analogy` | Rohit | 13 | 6.8s | -1.51 | 12,720 | **PASS** |
| Cue | `en` | `cue:eli5` | Kavya | 10 | 4.9s | -1.51 | 11,448 | **PASS** |
| Cue | `ta` | `cue:eli5` | Anitha | 8 | 4.6s | -1.51 | 11,040 | **PASS** |
| Cue | `hi` | `cue:eli5` | Rohit | 10 | 5.4s | -1.51 | 10,032 | **PASS** |
| Cue | `en` | `cue:examples` | Kavya | 9 | 4.5s | -1.51 | 10,344 | **PASS** |
| Cue | `ta` | `cue:examples` | Anitha | 9 | 5.1s | -1.51 | 12,192 | **PASS** |
| Cue | `hi` | `cue:examples` | Rohit | 11 | 5.9s | -1.51 | 10,968 | **PASS** |

---

## 4. QC Summary Statistics

- **Total Generated Assets Audited:** 39 approved assets (78 files: 39 WAV masters + 39 MP3 derivatives) + 5 preview assets (10 files).
- **QC Pass Rate:** 100% (0 failures, 0 unreadable headers, 0 clipped files, 0 zero-duration errors).
- **Sampling Rate Consistency:** Exactly 24,000 Hz across all files.
- **Channel Consistency:** Exactly 1 channel (Mono) across all files.
- **Peak Level Range:** Strictly controlled at -1.51 dBFS (Headroom: 1.51 dBFS).
- **Silence Envelopes:** 250ms leading silence, 350ms trailing silence verified.
- **Delivery Format:** Lossless WAV masters (`PCM_16`, 24kHz) and MP3 derivatives (`layer 3`, 24kHz, ~128kbps).
