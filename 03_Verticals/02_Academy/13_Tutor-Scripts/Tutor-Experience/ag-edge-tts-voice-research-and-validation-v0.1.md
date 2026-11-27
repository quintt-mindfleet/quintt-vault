---
title: "AG Edge-TTS Voice Research and Validation Plan"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-english-voice-script-blueprint-v0.1]]"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.0]]"
  - "[[ag-tutor-persona-and-modular-script-proposal-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/13_Tutor-Scripts/Tutor-Experience/ag-edge-tts-voice-research-and-validation-v0.1.md"
tags: [academy, voice-tutor, edge-tts, research, locked]
---

# AG Edge-TTS Voice Research and Validation Plan

**Founder-approved and locked document.** Approval applies to the content and intended scope as written. It does not itself authorise learner release, audio production, infrastructure, real-learner access or resolve explicitly open standards, safeguards, legal checks or operational decisions. Previous draft-status language in historical entries records the earlier state.

## 1. Scope and evidence status

**Research and test plan, not acoustic certification.** The Founder intends to paste prepared English text into `edge-tts.com`, preferring **English – India – NeerjaExpressive** and secondarily **English – India – Neerja**. Sources below were inspected on 2026-11-23. No audio was generated, browser voice selection exercised, network calls to a speech endpoint made, or pronunciation, output quality, processing location or terms independently verified. The Founder confirmed that the supplied acoustic-normalization protocol documents actual listening-test feedback and rules developed for legacy scripts. These are Founder-observed results, not measurements independently reproduced during this research. The exact voice, settings, input and term-by-term outcomes were not supplied.

The website, Microsoft's underlying services and the independently maintained Python project called `edge-tts` are **not interchangeable products**. A claim about one does not automatically apply to another.

## 2. What sources establish and what they do not

| Question | Evidence and qualified conclusion | Still unverified |
|---|---|---|
| How does the chosen site present the workflow? | [edge-tts.com](https://edge-tts.com/) says to select a voice, enter text, adjust settings, generate audio and download MP3. Its page also says the tool supports the Microsoft Edge browser, offers speed choices and reports up to 50 recent results saved in the browser. | We did not run the interface or establish its exact text limit, failure behavior, output retention, current available voice selector labels or technical processing architecture. The page has differing language totals; counts should not be treated as a contract. |
| What are the likely voice IDs? | An independently maintained [Edge-style voice list](https://github.com/bytectlgo/edge-tts/blob/main/voice-list.md) lists `en-IN-NeerjaExpressiveNeural` and `en-IN-NeerjaNeural` as English-India female voices. | The list is not the selected site's live catalogue or a Microsoft guarantee. Verify exact display label and ID in the actual site if visible. Availability can change. |
| Are the two voices acoustically equivalent or is Expressive better? | Their names suggest distinct choices; third-party labels do not establish their actual prosody, pronunciation or suitability for this tutor. | No A/B audio has been generated or heard here. Compare the same text at the same settings and decide based on listening. Do not infer emotional controls from the word “Expressive.” |
| What does Microsoft document? | [Microsoft's Azure Speech voice support](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=stt-tts) lists `en-IN-NeerjaNeural` and describes Azure styles including cheerful, empathetic and newscast. Microsoft also documents [Azure SSML pronunciation features](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-pronunciation). | This is Azure documentation, not evidence that the chosen website exposes those styles, SSML, phonemes, custom lexicons, region choice or the same service terms. The Azure voice list does not independently establish `NeerjaExpressive` in the website. |
| Does the Python project support arbitrary SSML? | The unrelated open-source [`rany2/edge-tts` project](https://github.com/rany2/edge-tts) says it uses Microsoft's Edge online TTS service and removed custom SSML support; its stated implementation allows limited voice/prosody structure. | That statement describes the Python project, not a verified capability or restriction of edge-tts.com. Do not paste SSML or rely on its API or CLI for this copy-and-paste workflow. |
| Is this free and cleared for commercial Academy use? | The [website](https://edge-tts.com/) claims free personal and commercial use and downloadable audio. | Operator identity, third-party service terms, licence chain, enduring pricing, commercial rights, retention, security, region and processing geography remain unverified. Do not equate a software project's licence, Microsoft's Azure terms or the website's marketing claim with a full rights clearance. |
| Does the service automatically switch engines for mixed scripts? | The Founder supplied this as a possible explanation for glitches. | No source or audio test here establishes automatic engine switching, a universal glitch or a universal transliteration fix. Regional-language testing is separate. |

## 3. Founder listening-test feedback and legacy working rules

The Founder confirmed actual earlier listening tests revealed generation problems: IRDAI being pronounced as a word, JSON requiring a different spelling, raw code blocks being skipped and symbols omitted. Treat these as **actual Founder listening-test observations and the resulting legacy authoring baseline**. They were not independently reproduced in this research, and the specific voice and settings used were not supplied; do not infer all results apply identically to both selected voices in every context. Preserve the original input and settings when a new problem is observed; test the intended sound before changing the approved canonical content.

The Founder-developed list of initialism spacing, technical respellings and numerical expansions is a practical baseline for authoring, including the identified JSON workaround. Do not discard it or demand a retest before applying it as a draft convention. There is no established universal rule that spaces always force letters to be spoken separately, that a particular JSON spelling always works, or that punctuation produces exact pause lengths. Use [[ag-english-voice-script-blueprint-v0.1]] for candidate conversions and semantic safeguards.

## 4. Manual A/B listening protocol — only after separate authorisation

**Purpose:** Find which of the two requested website voices and which spoken inputs give understandable, accurate narration for the Academy's English material. This is a plan; no audio has been generated.

1. Use only fictional, non-sensitive content and the Founder's actual site/browser. Record test date, site URL, browser/version, voice label and any displayed ID. Confirm whether the chosen label is selectable; do not assume an ID from a third-party list is accepted.
2. Use the same short sentence, context, speed and other available settings with NeerjaExpressive and Neerja. Record the baseline setting as displayed; do not assume an unavailable setting or that “1x” maps identically between products.
3. Compare **clarity and comprehension first**: exact intended words, acronym letters, negation, numerical amount, sentence ending and missed or repeated content. Then compare pace, warmth, intelligibility, fatigue and suitability for a serious learning topic. Preference is a human judgment, not an assumed property of a model name.
4. For a term that fails, change one factor at a time: canonical form, spaced letters, expanded full term or a candidate phonetic spelling. Keep the surrounding sentence identical for the comparison. Listen again in a longer representative paragraph and at segment boundaries; a term that works alone may fail in context. Keep readable transcript text canonical.
5. Listen to the beginning and end of each downloaded file for truncation or missing words, then listen to neighbouring segments in order for continuity. Record actual site behavior rather than assuming a maximum length or a prescribed silence.
6. Where results are unstable or ambiguous, prefer an accurate plain-English expansion, rewrite and retest, or mark the issue unresolved. Do not approve a candidate on the basis of its spelling alone. Have a second reviewer and representative learners listen when available; record disagreements.

### Test matrix

| Test | Compare in both voices | Accept when a reviewer can confirm | Record if not |
|---|---|---|---|
| Initialisms | AI, RBI, IRDAI and DPDPA in full sentences; canonical vs spaced vs full expansion | Intended letters/name are intelligible without losing meaning. | Exact input, heard result and preferred candidate. |
| Technical words | JSON, SQL, API, LLM and plural in relevant sentences | Intended term and singular/plural are distinguishable. | Ambiguous pronunciation, contextual variant and proposed retest. |
| Numbers and currency | A lakh, a crore, version and decimals written out | Amount and unit match the canonical source. | Wrong number, grouping, omission or ambiguity. |
| Logic and code meaning | A written explanation of comparison, Boolean and mapping | “Not equal,” “and/or” and the intended operation remain clear. | Lost negation, wrong operator or imprecise paraphrase. |
| Punctuation and segmentation | A question, a short sentence, a paragraph boundary and two adjacent segments | Natural enough pacing and no lost words or misleading sentence ending. | Awkward stop, unexpected run-on, restart or truncation. |
| Listening over time | A representative non-sensitive instructional segment | Listener can understand content without undue strain. | Fatigue, unclear enunciation and setting/context. |

No quantitative pass threshold, required sample size, fixed rate or specific reviewer availability is established here. A successful test of one term or voice does not guarantee production quality across all content or future versions. Log actual outcome, owner and decision; retest affected phrases if voice, service or text changes.

## 5. Minimum test record

For each observation: test ID; date; operator; website/browser; exact voice label and ID if visible; settings; canonical source term and intended sound; exact pasted sentence and version; context; output filename or secure location if permitted; result and error; reviewer and decision; and retest needed. Store sensitive production lineage with appropriate permissions; do not paste the log into the TTS site. Storage design and the identity of the authorised reviewer remain open.

## 6. Regional languages and automation

The supplied table of Tamil, Hindi, Kannada and Malayalam voices is a starting hypothesis, not a certification or guarantee of availability, accent or suitable quality on the website. English must be agreed first; regional scripts require independent translation and meaning review, voice-specific testing and clear approval. Code-mixing may need transliteration or careful wording, but the best approach is a language-specific listening decision. Telugu and other supported learner languages should not be silently omitted from future planning.

No preprocessor, batch process, audio, source conversion, frontend, new service or deployment is authorised. A later proposal may flag risky tokens for a human to review, but automatic code-to-prose or acronym substitution risks changing meaning and must not silently rewrite approved content.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial source-based research, uncertainty record and unexecuted Neerja voice A/B protocol. |
| v0.1 | 2026-11-23 | Recorded Founder confirmation that the supplied protocol reflects actual legacy listening-test feedback and working rules; voice-specific test details remain unspecified. |
| v0.1 | 2026-11-23 | Founder approved the existing document; unresolved operational and release gates remain separate. |
| v0.1 | 2026-11-23 | Relocated under the shared Academy tutor-script area at Founder direction; existing approved content and scope preserved. |
