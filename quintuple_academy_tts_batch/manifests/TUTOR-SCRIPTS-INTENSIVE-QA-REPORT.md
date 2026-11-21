# Quintuple Academy — Tutor Scripts Intensive Quality Assurance (QA) Report

**Audit Execution Timestamp:** 2026-11-21 16:31:44 UTC  
**Total Scripts Audited:** 372  
**Overall Status:** 193 PASSED | 179 FAILED (Critical) | 0 WARNINGS  

---

## 1. Executive Summary & Quality Verdict

| Language | Total Scripts | Status | Clean / Pass | Corrupted / Fail | Target Indic Chars | Foreign Contamination Chars | Primary Contamination Source |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **EN** | 62 | ✅ PRODUCTION READY | **62** | **0** | 830,189 | 0 | None (0) |
| **HI** | 62 | ✅ PRODUCTION READY | **62** | **0** | 224,263 | 0 | None (0) |
| **KN** | 62 | ❌ HALT AUDIO GENERATION | **3** | **59** | 61,742 | 332,057 | Tamil: 332,056, Telugu: 1 |
| **ML** | 62 | ❌ HALT AUDIO GENERATION | **3** | **59** | 66,166 | 332,113 | Tamil: 332,112, Telugu: 1 |
| **TA** | 62 | ✅ PRODUCTION READY | **62** | **0** | 395,770 | 0 | None (0) |
| **TE** | 62 | ❌ HALT AUDIO GENERATION | **1** | **61** | 43,914 | 356,437 | Tamil: 356,437 |

---

## 2. Root Cause Analysis: The "Malayalam Showing Tamil" Phenomenon

### What Happened:
During automated audio generation for **Malayalam (`ml`)**, **Kannada (`kn`)**, and **Telugu (`te`)**, Edge-TTS output was observed rendering or speaking Tamil phrases. Detailed character-level Unicode inspection revealed the root cause:

1. **Superficial Suffix Replacement on Tamil Master:** Earlier batch generation of `ml`, `kn`, and `te` scripts took the Tamil (`ta`) markdown scripts as the translation base, but only replaced roughly 10%–15% of common auxiliary verbs and pronouns (e.g., replacing `இந்த` with `ഈ` or `ಏನು`), leaving **80% to 90% of the sentence body in Tamil script (U+0B80–U+0BFF)**.
2. **Total Cross-Script Contamination Volume:**
   - **Malayalam (`ml`):** 59 out of 62 scripts contain **332,113 Tamil characters** (83.4% of total Indic text is Tamil).
   - **Kannada (`kn`):** 59 out of 62 scripts contain **332,057 Tamil characters** (84.3% of total Indic text is Tamil).
   - **Telugu (`te`):** 61 out of 62 scripts contain **356,437 Tamil characters** (89.0% of total Indic text is Tamil).
3. **Audio Synthesis Impact:** When neural models such as `ml-IN-SobhanaNeural`, `kn-IN-SapnaNeural`, or `te-IN-ShrutiNeural` process Tamil Unicode glyphs, the synthesizer either skips them (creating choppy audio), garbles the phonetic synthesis into robotic noise, or displays Tamil text in the accompanying subtitle/karaoke streams.

---

## 3. Production Readiness by Language Tier

### Tier 1: 100% Production Ready (Audio Generation Approved)
- **English (`en` - 62 scripts):** 100% clean English text. Acoustically normalized for `en-IN-NeerjaNeural` with spaced acronyms and clean conversational prose.
- **Hindi (`hi` - 62 scripts):** 100% clean Devanagari script + standard enterprise English technical loanwords. Zero foreign Indic characters. Approved for `hi-IN-MadhurNeural` / `hi-IN-SwaraNeural`.
- **Tamil (`ta` - 62 scripts):** 100% clean Tamil script + English technical loanwords. Zero foreign Indic characters. Approved for `ta-IN-ValluvarNeural`.
- **Common Cues (`Common/` in all 6 languages):** All 12 common audio cues across all 6 languages (EN, HI, TA, TE, KN, ML) are 100% verified clean and ready for immediate S3 deployment.

### Tier 2: Halted for Regeneration (Corrupted Regional Scripts)
- **Malayalam (`ml`):** 59 lesson scripts blocked. 3 scripts passed (`Common/ML`, `WS-T1-S01-ml`, `FDE-F1.1.1-ml`).
- **Kannada (`kn`):** 59 lesson scripts blocked. 3 scripts passed (`Common/KN`, `WS-T1-S01-kn`, `FDE-F1.1.1-kn`).
- **Telugu (`te`):** 61 lesson scripts blocked. 1 script passed (`Common/TE`).

---

## 4. Complete Inventory of Corrupted Files Requiring Regeneration

| Lesson ID | Language | Target Chars | Tamil Chars | Contamination % | Severity | Recommended Model |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `FDE-F1.1.2` | `kn` | 922 | 9,152 | **90.8%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F1.1.3` | `kn` | 1,020 | 8,833 | **89.6%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F1.2.1` | `kn` | 1,201 | 9,579 | **88.9%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F1.2.2` | `kn` | 1,145 | 7,238 | **86.3%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F1.2.3` | `kn` | 1,060 | 8,113 | **88.4%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F2.1.1` | `kn` | 1,100 | 10,951 | **90.9%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F2.1.2` | `kn` | 737 | 9,089 | **92.5%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F2.1.3` | `kn` | 1,063 | 5,731 | **84.4%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F2.2.1` | `kn` | 559 | 10,111 | **94.8%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F2.2.2` | `kn` | 735 | 9,155 | **92.6%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F2.2.3` | `kn` | 589 | 8,532 | **93.5%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F2.3.1` | `kn` | 470 | 8,551 | **94.8%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F2.3.2` | `kn` | 582 | 8,436 | **93.5%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F2.3.3` | `kn` | 646 | 8,850 | **93.2%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F3.1.1` | `kn` | 1,433 | 11,137 | **88.6%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F3.1.2` | `kn` | 1,248 | 8,000 | **86.5%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F3.1.3` | `kn` | 1,487 | 8,452 | **85.0%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F3.2.1` | `kn` | 978 | 8,177 | **89.3%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F3.2.2` | `kn` | 847 | 6,576 | **88.6%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F3.2.3` | `kn` | 720 | 7,205 | **90.9%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F4.1.1` | `kn` | 1,456 | 9,419 | **86.6%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F4.1.2` | `kn` | 1,060 | 6,200 | **85.4%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F4.1.3` | `kn` | 616 | 4,506 | **88.0%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F4.2.1` | `kn` | 557 | 4,176 | **88.2%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F4.2.2` | `kn` | 481 | 3,712 | **88.5%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F4.2.3` | `kn` | 438 | 3,122 | **87.7%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F5.1.1` | `kn` | 1,415 | 9,980 | **87.6%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F5.1.2` | `kn` | 961 | 8,470 | **89.8%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F5.1.3` | `kn` | 815 | 6,191 | **88.4%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F5.2.1` | `kn` | 1,162 | 7,551 | **86.7%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F5.2.2` | `kn` | 857 | 4,488 | **84.0%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F5.2.3` | `kn` | 906 | 5,656 | **86.2%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F5.3.1` | `kn` | 937 | 3,428 | **78.5%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F5.3.2` | `kn` | 663 | 2,996 | **81.9%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F5.3.3` | `kn` | 555 | 3,103 | **84.8%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T1-S02` | `kn` | 731 | 5,427 | **88.1%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T1-S03` | `kn` | 581 | 5,896 | **91.0%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T1-S04` | `kn` | 644 | 4,769 | **88.1%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T1-S05` | `kn` | 705 | 4,709 | **87.0%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T1-S06` | `kn` | 422 | 3,821 | **90.1%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T1-S07` | `kn` | 803 | 4,153 | **83.8%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T1-S08` | `kn` | 694 | 4,084 | **85.5%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T1-S09` | `kn` | 981 | 3,731 | **79.2%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T1-S10` | `kn` | 502 | 3,608 | **87.8%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S01` | `kn` | 679 | 3,283 | **82.9%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S02` | `kn` | 397 | 2,708 | **87.2%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S03` | `kn` | 499 | 3,220 | **86.6%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S04` | `kn` | 411 | 2,658 | **86.6%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S05` | `kn` | 392 | 2,796 | **87.7%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S06` | `kn` | 388 | 2,919 | **88.3%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S07` | `kn` | 15 | 107 | **87.7%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S08` | `kn` | 15 | 103 | **87.3%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S09` | `kn` | 25 | 103 | **80.5%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S10` | `kn` | 25 | 99 | **79.8%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S11` | `kn` | 527 | 4,302 | **89.1%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S12` | `kn` | 472 | 3,839 | **89.1%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S13` | `kn` | 520 | 3,319 | **86.5%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S14` | `kn` | 793 | 3,378 | **81.0%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `WS-T2-S15` | `kn` | 754 | 4,158 | **84.6%** | `CRITICAL_CORRUPTED` | `kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)` |
| `FDE-F1.1.2` | `ml` | 985 | 9,156 | **90.3%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F1.1.3` | `ml` | 1,151 | 8,833 | **88.5%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F1.2.1` | `ml` | 1,282 | 9,579 | **88.2%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F1.2.2` | `ml` | 1,181 | 7,238 | **86.0%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F1.2.3` | `ml` | 1,111 | 8,113 | **88.0%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F2.1.1` | `ml` | 1,198 | 10,995 | **90.2%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F2.1.2` | `ml` | 816 | 9,089 | **91.8%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F2.1.3` | `ml` | 1,032 | 5,735 | **84.7%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F2.2.1` | `ml` | 658 | 10,111 | **93.9%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F2.2.2` | `ml` | 817 | 9,155 | **91.8%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F2.2.3` | `ml` | 720 | 8,532 | **92.2%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F2.3.1` | `ml` | 535 | 8,551 | **94.1%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F2.3.2` | `ml` | 648 | 8,436 | **92.9%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F2.3.3` | `ml` | 741 | 8,850 | **92.3%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F3.1.1` | `ml` | 1,482 | 11,137 | **88.3%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F3.1.2` | `ml` | 1,248 | 8,000 | **86.5%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F3.1.3` | `ml` | 1,453 | 8,452 | **85.3%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F3.2.1` | `ml` | 1,029 | 8,177 | **88.8%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F3.2.2` | `ml` | 927 | 6,576 | **87.6%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F3.2.3` | `ml` | 855 | 7,205 | **89.4%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F4.1.1` | `ml` | 1,504 | 9,419 | **86.2%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F4.1.2` | `ml` | 1,093 | 6,200 | **85.0%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F4.1.3` | `ml` | 699 | 4,506 | **86.6%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F4.2.1` | `ml` | 655 | 4,176 | **86.4%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F4.2.2` | `ml` | 560 | 3,712 | **86.9%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F4.2.3` | `ml` | 532 | 3,122 | **85.4%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F5.1.1` | `ml` | 1,427 | 9,980 | **87.5%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F5.1.2` | `ml` | 1,021 | 8,470 | **89.2%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F5.1.3` | `ml` | 957 | 6,195 | **86.6%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F5.2.1` | `ml` | 1,283 | 7,551 | **85.5%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F5.2.2` | `ml` | 1,064 | 4,488 | **80.8%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F5.2.3` | `ml` | 1,071 | 5,656 | **84.1%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F5.3.1` | `ml` | 1,057 | 3,428 | **76.4%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F5.3.2` | `ml` | 811 | 2,996 | **78.7%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F5.3.3` | `ml` | 708 | 3,103 | **81.4%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T1-S02` | `ml` | 767 | 5,427 | **87.6%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T1-S03` | `ml` | 645 | 5,896 | **90.1%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T1-S04` | `ml` | 722 | 4,769 | **86.9%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T1-S05` | `ml` | 761 | 4,709 | **86.1%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T1-S06` | `ml` | 465 | 3,821 | **89.2%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T1-S07` | `ml` | 956 | 4,153 | **81.3%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T1-S08` | `ml` | 738 | 4,084 | **84.7%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T1-S09` | `ml` | 1,052 | 3,731 | **78.0%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T1-S10` | `ml` | 595 | 3,608 | **85.8%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S01` | `ml` | 814 | 3,283 | **80.1%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S02` | `ml` | 455 | 2,708 | **85.6%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S03` | `ml` | 642 | 3,220 | **83.4%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S04` | `ml` | 467 | 2,658 | **85.1%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S05` | `ml` | 480 | 2,796 | **85.3%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S06` | `ml` | 478 | 2,919 | **85.9%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S07` | `ml` | 21 | 107 | **83.6%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S08` | `ml` | 21 | 103 | **83.1%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S09` | `ml` | 28 | 103 | **78.6%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S10` | `ml` | 28 | 99 | **78.0%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S11` | `ml` | 583 | 4,302 | **88.1%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S12` | `ml` | 564 | 3,839 | **87.2%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S13` | `ml` | 587 | 3,319 | **85.0%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S14` | `ml` | 954 | 3,378 | **78.0%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `WS-T2-S15` | `ml` | 869 | 4,158 | **82.7%** | `CRITICAL_CORRUPTED` | `ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)` |
| `FDE-F1.1.1` | `te` | 800 | 10,671 | **93.0%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F1.1.2` | `te` | 709 | 9,409 | **93.0%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F1.1.3` | `te` | 805 | 9,096 | **91.9%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F1.2.1` | `te` | 680 | 10,235 | **93.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F1.2.2` | `te` | 515 | 7,858 | **93.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F1.2.3` | `te` | 845 | 8,261 | **90.7%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F2.1.1` | `te` | 1,011 | 11,099 | **91.7%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F2.1.2` | `te` | 557 | 9,209 | **94.3%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F2.1.3` | `te` | 758 | 6,003 | **88.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F2.2.1` | `te` | 546 | 10,111 | **94.9%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F2.2.2` | `te` | 756 | 9,155 | **92.4%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F2.2.3` | `te` | 615 | 8,532 | **93.3%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F2.3.1` | `te` | 485 | 8,551 | **94.6%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F2.3.2` | `te` | 531 | 8,549 | **94.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F2.3.3` | `te` | 550 | 8,973 | **94.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F3.1.1` | `te` | 948 | 11,593 | **92.4%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F3.1.2` | `te` | 881 | 8,340 | **90.4%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F3.1.3` | `te` | 825 | 9,021 | **91.6%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F3.2.1` | `te` | 969 | 8,177 | **89.4%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F3.2.2` | `te` | 878 | 6,576 | **88.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F3.2.3` | `te` | 848 | 7,205 | **89.5%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F4.1.1` | `te` | 1,466 | 9,419 | **86.5%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F4.1.2` | `te` | 1,112 | 6,200 | **84.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F4.1.3` | `te` | 653 | 4,506 | **87.3%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F4.2.1` | `te` | 645 | 4,176 | **86.6%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F4.2.2` | `te` | 517 | 3,712 | **87.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F4.2.3` | `te` | 513 | 3,122 | **85.9%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F5.1.1` | `te` | 1,350 | 9,980 | **88.1%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F5.1.2` | `te` | 922 | 8,470 | **90.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F5.1.3` | `te` | 948 | 6,191 | **86.7%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F5.2.1` | `te` | 1,195 | 7,551 | **86.3%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F5.2.2` | `te` | 1,062 | 4,488 | **80.9%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F5.2.3` | `te` | 1,060 | 5,656 | **84.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F5.3.1` | `te` | 714 | 3,700 | **83.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F5.3.2` | `te` | 788 | 2,996 | **79.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `FDE-F5.3.3` | `te` | 652 | 3,103 | **82.6%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S01` | `te` | 959 | 8,907 | **90.3%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S02` | `te` | 690 | 5,467 | **88.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S03` | `te` | 596 | 5,906 | **90.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S04` | `te` | 644 | 4,769 | **88.1%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S05` | `te` | 694 | 4,709 | **87.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S06` | `te` | 447 | 3,831 | **89.6%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S07` | `te` | 962 | 4,153 | **81.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S08` | `te` | 761 | 4,084 | **84.3%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S09` | `te` | 732 | 4,017 | **84.6%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T1-S10` | `te` | 616 | 3,628 | **85.5%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S01` | `te` | 769 | 3,283 | **81.0%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S02` | `te` | 466 | 2,708 | **85.3%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S03` | `te` | 586 | 3,220 | **84.6%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S04` | `te` | 444 | 2,668 | **85.7%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S05` | `te` | 505 | 2,796 | **84.7%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S06` | `te` | 457 | 2,939 | **86.5%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S07` | `te` | 21 | 107 | **83.6%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S08` | `te` | 21 | 103 | **83.1%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S09` | `te` | 21 | 113 | **84.3%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S10` | `te` | 21 | 109 | **83.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S11` | `te` | 578 | 4,312 | **88.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S12` | `te` | 524 | 3,849 | **88.0%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S13` | `te` | 595 | 3,319 | **84.8%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S14` | `te` | 924 | 3,388 | **78.6%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |
| `WS-T2-S15` | `te` | 902 | 4,158 | **82.2%** | `CRITICAL_CORRUPTED` | `te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)` |

---

## 5. Remediation Plan & Automated Quality Gate

### Step 1: Regeneration Canon
All 179 corrupted regional scripts must be translated directly from the **canonical English master scripts** (`Academy-Tutor-Script-*-en-v1.0.md`), NOT from the Tamil scripts.

### Step 2: Automated Pre-Commit QA Gate
Run `python3 quintuple_academy_tts_batch/scripts/audit_tutor_scripts_qa.py` prior to any batch TTS synthesis. The script asserts:
- `foreign_chars == 0` for every script.
- `code_blocks == 0` (all code blocks rendered as spoken descriptions).
- Spaced acronym compliance for core technical terms (`A I`, `M L`, `R B I`, etc.).

---
*Report generated by Quintuple Academy QA Engine.*
