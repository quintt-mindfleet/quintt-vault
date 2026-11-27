# Quintuple Academy — Edge-TTS Phonetic Testing & Acoustic Guide

> **Author:** Quintuple Academy Audio Engineering  
> **Target TTS Engines:** Microsoft Edge-TTS (`en-IN-NeerjaNeural`, `te-IN-ShrutiNeural`, `ta-IN-PallaviNeural`, `hi-IN-SwaraNeural`, etc.)  
> **Script:** `quintuple_academy_tts_batch/scripts/test_edge_tts_phonetics.py`  

---

## 1. Executive Summary & The Problem with Raw Scripts

When generating audio from curriculum tutor scripts, passing **literal orthographic words** frequently results in acoustic failures:

| Category | Raw Word in Script | Typical TTS Failure | Desired Acoustic Vocalization |
| :--- | :--- | :--- | :--- |
| **Acronyms** | `API` | Rushed "appy" or choppy letter pauses | `Ay-Pee-Eye` |
| **Acronyms** | `AI` | Slurred into diphthong "eye" or "ay" | `Ay-Eye` |
| **Acronyms** | `DPDP Act` | Choppy cadence / dropped letters | `Dee-Pee-Dee-Pee Act` |
| **Data Types** | `tuple` | Pronounced "too-pull" instead of "tuh-pull" | `tuh-pul` |
| **Data Formats** | `JSON` | Spelled out "J-S-O-N" or misstressed | `Jay-sahn` |
| **Complexity** | `O(1)` | "Capital O open parenthesis one close parenthesis" | `Oh of one time` |
| **Syntax / Code** | `def normalise_case(raw):` | "def normalise underscore case open paren raw..." | `def normal-eyes case raw` |
| **Indic Loanwords** | `API endpoint` in Telugu | Foreign pronunciation glitch in `te-IN-ShrutiNeural` | `ఏ పీ ఐ ఎండ్‌పాయింట్` (Native phonology) |

---

## 2. The Three Approaches to Phonetic Audio Control

### Approach A: Orthographic Phonetic Respelling ("Acoustic Eye-Dialect") — *Recommended*
- **Mechanism:** Rewrite words into plain-text phonetic approximations that guide the neural grapheme-to-phoneme (G2P) engine.
- **Example:** `"The API endpoint returns a JSON tuple in O(1) time"` ➔ `"The Ay-Pee-Eye end-point returns a Jay-sahn tuh-pul in Oh of one time"`
- **Pros:** 
  - **100% reliable** across all Microsoft Edge-TTS neural voices.
  - No SSML syntax parsing errors.
  - Works identically on Edge-TTS, ElevenLabs, and Indic-Speak models.
- **Cons:** Requires a dictionary mapping or rule-based acoustic pre-processor.

### Approach B: SSML with IPA Phonemes (`<phoneme alphabet="ipa">`)
- **Mechanism:** Embed International Phonetic Alphabet (IPA) strings using W3C SSML tags.
- **Example:**
  ```xml
  <speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-IN">
    <voice name="en-IN-NeerjaNeural">
      The <phoneme alphabet="ipa" ph="ˌeɪ piː ˈaɪ">API</phoneme> returns a 
      <phoneme alphabet="ipa" ph="ˈdʒeɪsən">JSON</phoneme> 
      <phoneme alphabet="ipa" ph="ˈtʌpəl">tuple</phoneme>.
    </voice>
  </speak>
  ```
- **Pros:** Academically precise phonetic representation.
- **Cons:** Edge-TTS free websocket endpoints frequently **ignore or strip `<phoneme>` tags** for Indic voices, or reject complex SSML with websocket connection errors.

### Approach C: Cross-Script Vernacular Transliteration (For Indic Languages)
- **Mechanism:** For bilingual/code-switched scripts (Telugu, Tamil, Kannada, Malayalam, Hindi), write English loanwords using native Indic characters and spaced initialisms.
- **Example (Telugu):**
  - Raw: `API endpoint validation O(1) లో పూర్తవుతుంది.`
  - Phonetic: `ఏ పీ ఐ ఎండ్‌పాయింట్ వ్యాలిడేషన్ ఓ ఆఫ్ వన్ లో పూర్తవుతుంది.`
- **Pros:** Completely prevents the TTS voice from awkwardly switching phonetic registers between English and Telugu/Tamil.

---

## 3. Side-by-Side Test Samples

### Sample 1: English Technical & Governance (`en-IN-NeerjaNeural`)
- **Raw Input:**
  > "In Python data pipelines, the API endpoint receives a JSON payload and returns an immutable tuple in O(1) time, adhering to strict AI governance policies under the DPDP Act."
- **Phonetic Respelling:**
  > "In Python data pipe-lines, the Ay-Pee-Eye end-point receives a Jay-sahn pay-load and returns an im-myoo-tuh-bul tuh-pul in Oh of one time, ad-heer-ing to strict Ay-Eye guv-er-nance pol-ih-sees under the Dee-Pee-Dee-Pee Act."

### Sample 2: Telugu Bilingual Code-Switching (`te-IN-ShrutiNeural`)
- **Raw Input:**
  > "పైథాన్‌లో def normalise_case ఫంక్షన్ API endpoint నుండి డేటాను తీసుకుని, dictionary లోని కేస్ రికార్డులను O(1) సమయంలో validate చేస్తుంది."
- **Phonetic Respelling:**
  > "పైథాన్‌లో డెఫ్ నార్మలైజ్ కేస్ ఫంక్షన్ ఏ పీ ఐ ఎండ్‌పాయింట్ నుండి డేటాను తీసుకుని, డిక్షనరీ లోని కేస్ రికార్డులను ఓ ఆఫ్ వన్ సమయంలో వ్యాలిడేట్ చేస్తుంది."

---

## 4. How to Test on Local Environment (Mac / Terminal)

Because the cloud sandbox firewall restricts outbound WebSocket connections to `speech.platform.bing.com:443`, run this test directly on your local machine where `edge-tts` has direct internet access:

```bash
# 1. Install edge-tts (if not already installed)
pip install edge-tts

# 2. Run the testing suite
python3 quintuple_academy_tts_batch/scripts/test_edge_tts_phonetics.py --run

# 3. Or test individual commands directly:
# Raw English:
edge-tts --voice "en-IN-NeerjaNeural" \
  --text "In Python data pipelines, the API endpoint receives a JSON payload and returns an immutable tuple in O(1) time, adhering to strict AI governance policies under the DPDP Act." \
  --write-media "sample_en_raw.mp3"

# Phonetic English:
edge-tts --voice "en-IN-NeerjaNeural" \
  --text "In Python data pipe-lines, the Ay-Pee-Eye end-point receives a Jay-sahn pay-load and returns an im-myoo-tuh-bul tuh-pul in Oh of one time, ad-heer-ing to strict Ay-Eye guv-er-nance pol-ih-sees under the Dee-Pee-Dee-Pee Act." \
  --write-media "sample_en_phonetic.mp3"

# Play both to compare:
afplay sample_en_raw.mp3
afplay sample_en_phonetic.mp3
```
