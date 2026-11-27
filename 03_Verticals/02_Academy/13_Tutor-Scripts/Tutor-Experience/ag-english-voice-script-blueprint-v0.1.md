---
title: "AG English Voice Tutor Script Blueprint — Edge-TTS Copy-and-Paste"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-edge-tts-voice-research-and-validation-v0.1]]"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.0]]"
  - "[[academy-tutor-architecture-v1.0]]"
  - "[[ag-tutor-persona-and-modular-script-proposal-v0.1]]"
  - "[[ag-m01-l01-english-master-script-register-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/13_Tutor-Scripts/Tutor-Experience/ag-english-voice-script-blueprint-v0.1.md"
tags: [academy, voice-tutor, english, edge-tts, script-blueprint, locked]
---

# AG English Voice Tutor Script Blueprint — Edge-TTS Copy-and-Paste

**Founder-approved and locked document.** Approval applies to the content and intended scope as written. It does not itself authorise learner release, audio production, infrastructure, real-learner access or resolve explicitly open standards, safeguards, legal checks or operational decisions. Previous draft-status language in historical entries records the earlier state.

## 1. Purpose and status

**Founder-approved blueprint; not a production instruction or an audio-release approval.** Define an English voice-tutor script that can be copied, segment by segment, into the Founder's chosen Edge-TTS website without manual rewriting. Voice preference: **English–India–NeerjaExpressive** first; **English–India–Neerja** second. The Founder has clarified that the supplied normalization protocol comes from actual listening tests of legacy scripts. The specific voice, settings and term-by-term outcomes for those tests have not been supplied, so do not assume every rule was tested on both preferred voices or approved for all future content. See [[ag-edge-tts-voice-research-and-validation-v0.1]] for evidence, limitations and a listening protocol.

The revised [[ag-m01-l01-english-master-script-v0.1]] contains core and branch teaching scripts for Founder review, not production-approved audio. The Founder has authorised this lesson script revision; audio generation, external processing and tooling remain unauthorised.

The source is an approved complete written English lesson. A voice script is a separately reviewed spoken explanation derived from it. English is the authoritative master for later, separately reviewed regional scripts. Prepared audio is reusable and non-interactive; the text tutor remains governed by the full [[academy-tutor-architecture-v1.0]]. No claims of live voice response, new sequence, formal assessment or implemented avatar are implied.

## 2. The copy-and-paste contract

A production-ready **segment payload** should consist solely of the words and ordinary punctuation intended to be spoken. The operator copies **one complete payload**, chooses the reviewed voice and settings, generates one audio file and saves it. The actual site interface and limits must be verified at production time. A modular script contains multiple separately usable payloads and a separately protected internal register:

- **Copy/paste payload:** spoken text only. No Markdown headings, YAML, XML/SSML, labels, directions, URLs, stage notes, tables, code fences, placeholders, bracketed cues or timing marks. No hidden instructions that might be read aloud. A standalone plain-text file per segment is the recommended handoff format, subject to approval.
- **Internal register, not pasted:** source lesson and step/version; script and segment IDs/version; order; text filename; intended voice/settings; pronunciation decisions; owner/reviewer; test outcome; audio lineage; status; joins; change history and open issues. The filename and ID must not be included in the text the learner hears unless intentionally scripted.
- **Minimum production information:** approved payload plus only the operator's needed voice, playback setting and file-naming instructions. Do not provide the full lesson, internal tutor guidance, proprietary source notes, assessment keys or learner data merely to make audio. A script reveals its spoken content; file separation does not itself provide security.
- **Single source of spoken truth:** preserve the approved exact payload and a separate internal mapping back to the authoritative written terms. Phonetic spellings are production text, not replacements for accurate written lesson terms, readable transcripts or accessibility labels. The final published transcript should be meaning-faithful and use the approved canonical spellings, checked against the audio.

No claim is made that a website supports a particular text size, format, predictable pause duration, uninterrupted output or file naming. Test these in the actual interface. If a segment is rejected or truncated, re-segment at a complete thought and re-review both parts and the join rather than silently dropping text.

## 3. Write for hearing, not for a page

1. Give each segment one coherent teaching purpose and a clear link to the preceding and following segment. The first and last words must still make sense when generated separately and played in order. Avoid unexplained “as you saw above” or claims that the tutor has heard an answer.
2. Use natural spoken sentences, concrete examples and varied rhythm. Punctuation can influence delivery but is not a reliable timing command; test commas, full stops, question marks and paragraph breaks. Do not assume an em dash creates a fixed pause.
3. Explain relationships in words rather than relying on tables, diagrams, colour, bullets, links or visual position. Where a visual remains important, describe enough for a listener and retain an accessible written alternative.
4. Invite a learner to think or pause without implying the recording waits, listens, grades, sees progress or responds. Any optional text-tutor handoff must accurately distinguish interactive text from prepared audio and depend on actual availability. Avoid universal time locks and mandatory listening.
5. Preserve the written lesson's meaning, facts, uncertainty and capability. Verify all examples and legal statements; fictional cases remain identified as fictional. Do not add invented biographical details, unsupported deployment claims, statistics, legal conclusions or false conversational praise. The persona's name remains unapproved.
6. Avoid dense acronym runs, excessive lists and unexplained abbreviations. When an initialism matters, introduce the full approved term and then its intended spoken form. Do not force an invented phonetic rendering when a natural expansion is clearer.

The Human-Voice standard is a useful editorial lens for natural, accurate language; its corporate communications scope does not automatically make it a tutor-script specification. No statistical style target or AI detector is a substitute for listening and comprehension review.

## 4. Acoustic normalization: Founder-tested legacy working baseline

The Founder confirmed that the supplied acoustic-normalization protocol records actual listening-test feedback and rules developed for the legacy scripts. Use it as the **practical starting baseline** when drafting the new English scripts, not merely a hypothetical test list: expand or space intended initialisms, use established pronunciation workarounds where needed, express symbols and code as meaning-preserving speech, and write amounts in words. In particular, the Founder observed IRDAI being spoken as a word, JSON needing a different form, code blocks being skipped, and symbols omitted; the supplied protocol identifies `J SON` as a useful workaround. The exact voice, input, settings and individual test outcomes were not supplied. Do not infer that each suggested spelling was independently verified on both chosen voices. Pronunciation can change with sentence, voice and service; retain the canonical written form and listen to actual production segments. The blueprint is Founder-approved; production listening and approval remain separate.

| Written source | Intended meaning in speech | Founder’s legacy baseline or alternative | Usage / remaining review |
|---|---|---|---|
| AI | letters A and I | `A I`; `artificial intelligence` | Test both voices in a sentence; spaced letters might be joined or misread. |
| IRDAI | named Indian insurance regulator, often spoken as individual letters | `I R D A I`; full official name | Confirm intended pronunciation and meaning with content owner; test in context. |
| DPDPA | initialism for the Act | `D P D P A`; full official Act name | Confirm intended spoken form and legal accuracy; do not guess commencement. |
| RBI | initialism | `R B I`; `Reserve Bank of India` | Different expansions can change what is literally spoken; review first use. |
| SEBI | acronym commonly spoken as a word | `SEBI`; `Sebi`; full official name | Do not force spelling out; decide intended sound and test. |
| API / LLM / LLMs | letter names; plural of LLM | `A P I`; `L L M`; `large language models` | `L L Ms` may be misread; use an explicit plural and listen. |
| JSON | established term commonly spoken “jay-son” | `JSON`; `J SON`; `J-Son` | The Founder identified `J SON` as a listening-test workaround in the legacy workflow. Retain this working default where suitable and listen in the new context; do not change the technical meaning. |
| SQL | intended pronunciation must be specified | `S Q L`; `sequel` | Both pronunciations are used; choose a curriculum convention and test. `Sequel` may be confused with an ordinary word. |
| OAuth / JWT / YAML | named technical terms | `OAuth` / `O Auth`; `J W T`; `YAML` / `Yammel` | Candidate phonetics may sound wrong or create ambiguity; review in full context before adoption. |
| ₹8 lakh / ₹480 crore | currency and amount | `eight lakh rupees`; `four hundred and eighty crore rupees` | Confirm intended amount and units against source; never guess grouping. |
| version 1 / 1.2 | version identity | `version one`; `version one point two` | Verify that the phrasing preserves the exact version. |
| `!=`, `==`, `&&`, `||`, `->`, `=>` | comparison, Boolean or mapping/arrow operation as defined by the source | `is not equal to`, `equals`, `and`, `or`, `yields` or `maps to` | The correct wording depends on language and context; `==` is a comparison, not an assignment. Preserve meaning and verify each use. |
| `{}`, `[]`, code | syntax, an empty collection or structure depending on context | explain the code's function in full sentences; spell specific delimiters only when needed | A summary can lose exact syntax. If the lesson teaches exact code, retain the written code and explicitly teach the needed syntax; never claim a paraphrase is an executable substitute. |

Use the full supplied legacy convention as an initial authoring reference: `M L`, `H T T P`, `N B F C`, `B C A`, `B Sc C S`, `B Com`, `C L I`, and `S D K`, with `Rest` for REST where intended; OAuth, JWT and YAML as recorded above. These are baseline conventions, not proof that each string behaves identically in both selected voices. For any new or changed term, record **canonical written form → intended meaning and pronunciation → candidate spoken input → voice and settings → sentence context → observed sound → decision, reviewer and date**. Capture failures as well as successful candidates. A tested term is not automatically approved in every sentence, voice, language or future service version.

## 5. Modular assembly and immersive teaching

Segment by complete meaning and useful learner activity, not a fixed universal number, size or duration. The older M1 L1 pilot's ten segments are illustrative, not a standard. Draft the whole learning arc first; then prepare payloads with a natural opening and exit. A short reprise or bridge may be needed after splitting, but must be reviewed for repetition and factual accuracy. Generate and listen to segments individually **and** in the proposed playback order before release. No UI, automated assembly, 10-step rule, fixed silence or audio-concatenation method is approved.

Immersion should come from clear stakes, an identifiable scenario, a question worth considering, a measured explanation and a transition back to the learner's work. Use expressive delivery only where it helps comprehension; “Expressive” in a label does not prove control of emotion or a better learning outcome. The text tutor's adaptive questioning and approved multi-pattern activity feedback are separate from prerecorded segments. Audio cannot spontaneously adapt to industry, listen to a learner, respond to speech or change the programme path.

### Mandatory script components; optional learner branches

Each lesson's complete voice-script package must contain:

1. **Core lesson scripts:** the ordered mandatory authored teaching path derived from the approved written lesson. “Mandatory” means the content must be authored and included in the package; it does not establish compulsory listening or a progression gate.
2. **At least one alternative explanation:** explain a selected concept in a different, clearer way without altering the approved meaning.
3. **At least one different analogy:** illustrate a selected concept using a different comparison, with its limits explained where needed.
4. **At least one additional example:** demonstrate a selected concept in a meaningful, accurate fictional or separately approved context.
5. **Content branch map:** link each branch to its source concept, core entry point and return point. The learner may select a prepared branch or continue the core path; this is not a formal assessment or time gate. Common cue identification, writing and mapping are deferred until the full AG and FDE scripts are complete.

The three additional types are a **minimum per lesson**, not a requirement to write three alternatives for every segment. They may be placed at one or more pedagogically appropriate branch points—especially where an idea is complex. Authors may propose further forms when useful. Each branch must be a distinct spoken payload with an identified concept, source, entry point and return to the core sequence. Additional examples are not a substitute for the full written lesson. Keep reviewed context facts consistent and do not assume that an unapproved teaching case is ready for use.

### Branch mapping and playback logic

The internal content map records lesson and script version; core segment and source step; branch type and payload ID; supported concept and source; entry assumptions; return to the next core segment; and review status. The map for the current lesson is in [[ag-m01-l01-english-master-script-register-v0.1]]. Do not identify, draft, insert or map common cues at this stage. Once all AG and FDE scripts are complete, review them together to consolidate the common cues needed and map those separately. Time-specific greetings are a possible later customisation, not an implemented capability.

Conceptually, a learner may continue from a core segment or choose an available prepared branch and then return to the mapped core segment. Each branch must make sense at its mapped entry; review both branch and core-only joins. Branch payloads contain only spoken teaching words; the register and identifiers are never pasted into Edge-TTS. Choice presentation, accessibility, playback controls, storage, timing and implementation remain later decisions. Prepared audio does not hear a learner or generate a personalised response. Review core and branch paths before release; no audio generation is authorised here.

## 6. Required review and Founder listening tests

**Gate A — content:** map every segment to the approved lesson, check completeness and meaning, and record script and source versions. Separate internal notes from spoken text.

**Gate B — editorial:** read aloud; remove markup and unsupported claims; check clarity, accessible language, proper nouns, numbers, acronyms and context-specific symbols. Compare each phonetic spelling to canonical written meaning.

**Gate C — controlled acoustic test:** when separately authorised, run the exact same short, fictional test phrases on both selected voices, with the same browser/site and baseline speed. Vary one input factor at a time; compare pronunciation, omissions, sentence endings, pacing and transitions. Record voice label, actual identifier if displayed, date, settings, input text, observed result and reviewer. The Founder’s earlier listening tests inform this baseline; this agent has not generated or independently listened to new audio.

**Gate D — comprehension and assembly:** listen to each full segment and the complete sequence; compare against the payload and written lesson; review acronyms, numbers, negations, pauses, segment joins and end-of-segment truncation. Have representative listeners check meaning and accessibility. An error requires correction, versioning and re-listening to affected segments and joins. Human sign-off and release authority must be defined.

**Gate E — production authorisation:** independently review operator, service and content terms, rights to use output commercially, text handling, data retention, subcontractors and processing geography; confirm the India-only processing target where applicable. The website's free/commercial claims are not proof of all underlying rights or location. Do not submit protected or real learner data. No implementation or audio generation is authorised by this blueprint.

## 7. Future language work — deliberately not decided

Tamil, Hindi, Kannada, Malayalam, Telugu and other regional variants require separate language-specific scripts, native-speaker review, voice availability and pronunciation testing. The supplied claim that Latin words cause a voice-engine switch is unverified; code-mixing and transliteration are hypotheses to test, not universal rules. Do not invent a list of certified voices or promise accent quality. No automatic preprocessor, bulk conversion, deployment or external processing is authorised; a later tool, if approved, must flag ambiguity and preserve canonical source rather than silently alter it.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial copy-and-paste English voice-script blueprint for Founder review. |
| v0.1 | 2026-11-23 | Corrected evidence status: the supplied normalization protocol is Founder listening-test feedback and a legacy working baseline; exact voice-specific results remain unspecified. |
| v0.1 | 2026-11-23 | Added Founder-directed mandatory per-lesson explanation, analogy and example scripts, reusable choice cue and mapped optional branch-and-return model. |
| v0.1 | 2026-11-23 | Founder clarified: author core and branch scripts and their content map now; defer all common cue identification, drafting and mapping until AG and FDE scripts are complete. |
| v0.1 | 2026-11-23 | Founder approved the existing document; unresolved operational and release gates remain separate. |
| v0.1 | 2026-11-23 | Relocated under the shared Academy tutor-script area at Founder direction; existing approved content and scope preserved. |
