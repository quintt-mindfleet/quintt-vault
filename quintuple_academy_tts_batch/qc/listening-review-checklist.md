# Quintuple Academy — Voiceover Listening Review Checklist

**Reviewer:** Founder & MD (or Designated Editorial Reviewer)  
**Batch Scope:** Pre-generated Academy Lesson Voiceovers  
**Target Architecture:** 24/7 Playback, No GPU at Learner Playback Time (ADR P-010)  

---

## Instructions for Listening Review

For each generated voiceover file, listen to the complete audio asset while following the approved written teaching script from `03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/`. Score each item on the 8 criteria below. Any `FAIL` must be documented in `exceptions.jsonl` with timestamp and segment description.

---

## Evaluation Criteria (8 Dimensions)

| Criterion | Code | Target Expectation | Acceptable Range | Unacceptable (Fail) |
|---|---|---|---|---|
| **Intelligibility** | `INT` | Clear, crisp phonetic clarity; syllables distinctly audible | Every word easily understood without straining | Slurred words, muffled speech, mechanical garbling |
| **Naturalness** | `NAT` | Conversational tutor style; organic breathing and cadences | Sounds like a dedicated human private tutor | Robotic monotonicity, unnatural pitch shifts |
| **Language & Accent** | `LNG` | Proper Indian English / Regional Tamil accent; natural prosody | Authentic native cadence for target region | Foreign/robotic accent, mispronounced regional vowels |
| **Speaker Identity** | `SPK` | Consistent vocal identity across all lessons and segments | Exact match to approved speaker persona (e.g. Kavya, Anitha) | Audible timbre shift, speaker switching mid-lesson |
| **Pedagogical Pacing** | `PACE` | 130–145 WPM (EN), 110–125 WPM (TA/HI); clear pauses at ideas | Allows learner time to absorb complex concepts | Rushed speech (>160 WPM) or lethargic dragging (<100 WPM) |
| **Text Fidelity** | `FID` | Exact match to approved teaching prose; zero hallucinated text | 100% word-for-word preservation | Words omitted, phantom phrases added, text truncated |
| **Regulatory & Technical Terms** | `VOC` | Accurate pronunciation of laws, frameworks, and metrics | DPDPA, RBI, IRDAI, NIST AI RMF, OWASP, SEBI pronounced correctly | Regulatory abbreviations mangled or spelled incorrectly |
| **Branching Consistency** | `BRN` | Main script and branching alts (`alt:analogy`, `alt:eli5`, `alt:examples`) sound continuous | Equal volume, identical acoustics and speaker presence | Volume jumps between main script and alternative branches |

---

## Lesson-by-Lesson Listening Log Template

```markdown
### Review Item: [Lesson ID] — [Segment] ([Language])
- **File:** `audio/approved/[lesson_id]/[language]/[segment].mp3`
- **Speaker:** [Candidate Name, e.g., Kavya]
- **Duration:** [MM:SS]
- **Script SHA-256:** `[hash]`

| Check | Verdict (PASS / REVISE / FAIL) | Notes |
|---|---|---|
| Intelligibility (`INT`) | | |
| Naturalness (`NAT`) | | |
| Language & Accent (`LNG`) | | |
| Speaker Identity (`SPK`) | | |
| Pedagogical Pacing (`PACE`) | | |
| Text Fidelity (`FID`) | | |
| Regulatory Terms (`VOC`) | | |
| Branching Continuity (`BRN`) | | |

- **Overall Disposition:** [APPROVED / REJECTED / RETRY_REQUESTED]
- **Sign-off:** [Founder Initials] [Date]
```
