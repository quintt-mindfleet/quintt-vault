---
title: "Academy Voice and Translation Operations Guide"
type: protocol
status: draft
version: v0.1
last_updated: 2026-12-03
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tutor-scripts-index-v0.1]]"
  - "[[ag-english-voice-script-blueprint-v0.1]]"
  - "[[ag-edge-tts-voice-research-and-validation-v0.1]]"
  - "[[academy-audio-filename-dictionary-v0.3]]"
  - "[[academy-audio-source-lineage-checklist-v1.0]]"
  - "[[academy-audio-source-manifest-batch-v1.0]]"
  - "[[academy-regional-pronunciation-test-workflow-v0.1]]"
  - "[[academy-task-and-handoff-template-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/15_Team-Operations/academy-voice-and-translation-operations-guide-v0.1.md"
tags: [academy, team-operations, voice, translation, qc, protocol, draft]
---

# Academy Voice and Translation Operations Guide

> **Draft operating guide for the Academy team workspace.** It explains how to prepare and check work without changing approved teaching. It does **not** authorise audio generation, provider use, translation release, upload, learner release, product development or infrastructure work. The linked locked sources control where they apply.

## 1. Purpose and scope

This guide gives the Academy team one repeatable path from an approved English master to a reviewed handoff. It covers:

- source and version checking;
- spoken-payload preparation;
- candidate voice testing;
- regional-language drafting and human review;
- listening and quality checks;
- filename, lineage and handoff records.

It does not replace [[ag-english-voice-script-blueprint-v0.1|the voice-script blueprint]], [[ag-edge-tts-voice-research-and-validation-v0.1|the Edge-TTS validation plan]], [[academy-audio-filename-dictionary-v0.3|the filename dictionary]] or the applicable source/lineage rules. Read the source before relying on this summary.

## 2. Who decides what

| Role | Can do | Cannot do |
|---|---|---|
| Founder | Set direction; approve provider, production, upload, release, brand, commercial terms and changes to locked content. | Delegate final authority by a link or folder alone. |
| Academy team member | Find sources; prepare a draft payload or translation; run permitted checks; record evidence and hand off. | Approve a provider, voice, translation, audio asset or learner release. |
| Fluent language reviewer | Check meaning, pronunciation, terminology and cultural suitability in the target language. | Approve the English master or commercial/provider terms. |
| Arena | Explain, locate, compare, draft and check within these instructions. | Act as an approver, autonomous author, deployment operator or access-control system. |

Authority is specific. A person may review a Tamil translation without being authorised to approve the provider or upload the file.

## 3. Task intake and pre-flight

Before drafting, record the following in [[academy-task-and-handoff-template-v0.1|the task and handoff template]]:

- programme, module, lesson and segment or branch;
- exact source script title, path, version and status;
- language and locale, for example `en-IN`, `ta`, `hi`, `te`, `ml` or `kn`;
- whether the task is English payload preparation, voice testing, translation, listening QC or a filename check;
- the intended output and who will review it;
- the classification and any access restriction;
- the approval or instruction that permits this step;
- the known open decisions.

Then check:

1. The source is an approved English master, not a draft, summary, old legacy file or unrelated note.
2. The source version is current for the task. Do not assume that existing audio, if any, came from the current script.
3. The segment or branch identity appears in the script and, where relevant, in the dictionary or manifest.
4. The material is allowed in the handoff. Do not include full lessons, internal registers, context packs, assessment keys or learner data merely to make audio.
5. The task is within the current authority. If audio generation or upload is not authorised, stop after the prepared draft or test plan.

If any check fails, mark the task `Blocked` and ask the Founder. Do not fill the gap with an invented source, version, voice or filename.

## 4. English master and spoken payload

The English written master is authoritative. Never edit or overwrite it to make a voice task easier. Work in a separate working record or payload file.

The team may prepare a **source-linked draft spoken payload** from an approved English master. Record the source title, path, version, segment and payload version, and label it `Draft payload`. This is preparation for review only; it is not production approval, provider approval, audio generation, upload or learner release. Actual external-provider use, audio generation, Google Drive or S3 upload and learner release remain separately gated.

A copy-and-paste payload contains only the words and ordinary punctuation intended to be spoken. Remove:

- Markdown headings, YAML, tables, code fences and links;
- segment labels, IDs, stage directions, timing notes and bracketed cues;
- internal notes, answer keys, reviewer comments and hidden instructions;
- any content the learner should not hear.

Keep:

- the approved meaning, facts, uncertainty and examples;
- canonical names and technical terms in the written record;
- the intended spoken form in the payload record;
- a clear mapping back to the source segment.

Check acronyms, initialisms, numbers, currency, versions, code and symbols deliberately. Use the Founder-tested baseline in [[ag-english-voice-script-blueprint-v0.1|the blueprint]] as a starting point, not as proof that a spelling works in every voice or sentence. A phonetic respelling may change sound, not meaning.

If a segment is too long or is rejected by a tool, re-segment at a complete thought and review both parts and the join. Do not silently drop text.

## 5. Source, editorial and production gates

Use the five gates in the blueprint as the common language for a task:

| Gate | What it checks | Evidence to record |
|---|---|---|
| A — content | The payload maps to the approved lesson and correct version; meaning and completeness are preserved. | Source title, version, segment, reviewer. |
| B — editorial | The text reads naturally aloud; markup and unsupported claims are removed; names, numbers and terms are clear. | Payload version, changes, pronunciation decisions. |
| C — acoustic test | When separately authorised, the same short fictional test is run on the candidate voices and settings. | Site, browser, voice label, settings, exact input, observed result. |
| D — comprehension and assembly | A listener checks each segment and the sequence against the source; joins, endings and negations are intact. | Reviewer, date, findings, corrections, re-listen. |
| E — production authorisation | Provider, rights, terms, data handling, processing location and release are separately cleared. | Approval reference and scope; not a website claim. |

No gate is passed because a task was completed quickly, a file was downloaded or an AI tool produced output. Human review and the applicable authority are required.

## 6. Candidate voice testing

Current candidate direction: the Edge-TTS.com website, preferring **English – India – NeerjaExpressive** and then **English – India – Neerja**. This is not a provider approval.

When a controlled test is separately authorised:

1. Use only fictional, non-sensitive text.
2. Record the date, site URL, browser/version, voice label and any visible voice ID, settings and exact input.
3. Test the same sentence and settings on both candidate voices.
4. Change one factor at a time: canonical form, spaced letters, full expansion or a candidate phonetic spelling.
5. Listen for intended words, acronym letters, negation, numbers, sentence endings, omissions and truncation.
6. Listen to each full segment and the proposed order; test segment joins.
7. Record failures as well as successes. A term that works alone may fail in context.
8. Prefer an accurate plain-English rewrite over an unstable phonetic trick.
9. Do not paste the test log, learner data or internal register into the voice site.

A successful test is evidence for that voice, setting, sentence and date. It is not a blanket approval.

## 7. Regional-language workflow

English remains the master. A regional script is a separate reviewed derivative, not an automatic conversion.

1. Confirm the target language, locale and expected script.
2. Start from the approved English master and the intended spoken payload.
3. Prepare a draft that preserves meaning, terminology, examples, uncertainty and safety wording.
4. Keep a term map: canonical English term, intended meaning, approved target-language term or transliteration, and reviewer decision.
5. Have a fluent human reviewer check meaning, pronunciation, grammar, register, cultural suitability and technical terms.
6. Do not let an automatic translator or code-mixing heuristic silently rewrite approved content.
7. Test voice availability and pronunciation only after the language script and provider are authorised.
8. Record the language reviewer, date, decisions and unresolved terms.
9. Do not present a machine translation or AI voice sample as approved learner content.

Tamil, Hindi, Telugu, Malayalam and Kannada are in scope for the team's planning. Other languages are not silently omitted or promised; ask the Founder.

Use [[academy-regional-pronunciation-test-workflow-v0.1|the regional pronunciation test workflow]] to build a finite, source-linked test set for names, acronyms, technical terms, numbers and code-mixed speech. It records each test, voice, context, result and human reviewer. It does not claim coverage of every possible word and does not approve a language, voice or provider.

## 8. Listening and quality check

At minimum, check:

- the payload matches the approved source and version;
- no heading, note, label or protected material was spoken;
- names, acronyms, numbers, currency, versions, negations and code meaning are correct;
- the beginning and end of each file are complete;
- the segment makes sense when played in order;
- joins do not repeat, drop or contradict content;
- the voice is intelligible for a serious learning topic;
- the language reviewer has checked meaning and pronunciation;
- the filename and source lineage are correct;
- the record says what was checked, by whom, when and with what result.

Technical checks may include file format, duration, byte length, checksum and playback. Record the actual values; do not claim a tool ran if it did not.

## 9. Filenames, revisions and lineage

Use [[academy-audio-filename-dictionary-v0.3|dictionary v0.3]] for planned object keys. A key is a path, not proof of existence.

- Preserve the source script identity in the filename.
- Use the approved folder mapping and case-sensitive relative key.
- The first approved audio uses the base name without a version suffix.
- A revised approved audio uses `-v02`, `-v03` and so on; never overwrite an earlier approved file.
- Audio revision is not the same as the source-script version. Record both.
- Record the exact source script version, segment identity, language, voice/settings, reviewer, QC result and approval.
- Do not invent a bucket, Drive folder ID, public URL or upload destination.

No upload is performed by this workspace. The Founder uploads approved `Audio/` separately under the applicable process.

## 10. Operational task labels

Use these labels only for team tasks. They are not vault document statuses.

| Label | Meaning |
|---|---|
| `Not started` | Task recorded; no source work yet. |
| `Source checked` | Source, version and scope verified; drafting may start. |
| `Draft payload` | Source-linked spoken payload or translation draft prepared; not reviewed and not production-approved. |
| `Ready for review` | Named reviewer can check it. |
| `Changes requested` | Reviewer found issues; correct and re-check. |
| `Approved for next step` | The named approver permits the next defined step only. |
| `Blocked` | A source, authority, provider, language or access issue prevents progress. |

"Approved for next step" does not mean audio, upload or learner release is approved. State the next step explicitly.

## 11. Stop conditions

Stop and hand back to the Founder when:

- the source is missing, draft-only, contradictory or not the approved master;
- the segment or branch cannot be matched to the source;
- the task needs a provider, account, credential, upload or release decision;
- the target language has no fluent reviewer;
- a voice test is unstable and a rewrite would change meaning;
- the filename or revision is ambiguous;
- the work would expose Closed IP, learner data or unrelated vault content;
- the request would change `main`, a pull request, infrastructure, a database or a live system.

A clean stop with a recorded reason is better than an invented answer.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-12-03 | Created the draft team workflow for source checking, English payload preparation, candidate voice testing, regional-language review, listening QC, filenames and handoff. Explicitly preserves the current no-generation, no-upload and no-release boundaries. |
| v0.1 | 2026-12-03 | Clarified that the team may prepare a source-linked draft payload without production approval; added the finite regional pronunciation test workflow; separated the proposed Google Drive reviewed-audio handoff from any later production/S3 upload. |
