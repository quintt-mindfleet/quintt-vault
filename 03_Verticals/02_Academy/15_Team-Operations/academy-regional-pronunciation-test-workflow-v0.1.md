---
title: "Academy Regional Pronunciation Test Workflow"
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
  - "[[academy-voice-and-translation-operations-guide-v0.1]]"
  - "[[academy-task-and-handoff-template-v0.1]]"
  - "[[ag-m01-l01-english-master-script-v0.1]]"
  - "[[fde-m01-u01-l01-english-master-script-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/15_Team-Operations/academy-regional-pronunciation-test-workflow-v0.1.md"
tags: [academy, team-operations, voice, pronunciation, regional-languages, qc, draft]
---

# Academy Regional Pronunciation Test Workflow

> **Draft workflow for the Academy team workspace.** It defines how to build and record a finite pronunciation test for Tamil, Hindi, Telugu, Malayalam and Kannada from actual Academy scripts. It does not authorise translation release, provider use, audio generation, upload or learner release. A human language reviewer remains required.

## 1. Purpose

The team needs a repeatable way to check how names, acronyms, technical terms, numbers and code-mixed speech sound in a regional voice without treating a successful sample as approval of a whole language, voice or lesson.

This workflow:

- starts from actual approved English master scripts;
- extracts a finite seed set from those scripts;
- requires a fluent human reviewer to create and check the regional script;
- records each test, voice, context, result and reviewer;
- states plainly what the test does not cover.

## 2. Scope and limits

**In scope:** pronunciation testing for Tamil (`ta`), Hindi (`hi`), Telugu (`te`), Malayalam (`ml`) and Kannada (`kn`) using the seed set below and the approved source segment.

**Not in scope or not claimed:**

- coverage of every possible word, name, acronym or sentence;
- every accent, dialect, register or speaker in a language;
- every voice, provider or settings combination;
- translation approval, provider approval, audio generation, upload or learner release;
- proof that a regional script is approved because an AI produced it.

No approved regional scripts were found in the reviewed Academy sources. The English masters supply the terms and source sentences; the regional wording and code-mixed carrier sentences must be drafted and reviewed separately. Do not present an unreviewed regional sentence as Academy-approved copy.

## 3. Seed set extracted from actual scripts

The seed set is deliberately small and source-linked. Use the exact source segment when testing.

### 3.1 Term inventory

| Category | Extracted from the actual English master | Source |
|---|---|---|
| Names | `Harbour Dairy`; `Route A`; `Route B`; `Mira Stores` | [[ag-m01-l01-english-master-script-v0.1|AG M1 L1]] v0.1, Segment 01; [[fde-m01-u01-l01-english-master-script-v0.1|FDE M01 U01 L01]] v0.1, Segment 02 |
| Acronyms | `A I`; `A P I` | AG M1 L1 v0.1, Segments 01–02; FDE M01 U01 L01 v0.1, Segment 08A |
| Technical terms | `Python`; `TypeScript`; `Git`; `dictionary`; `tuple`; `set`; `string`; `function`; `module`; `exception`; `type hint`; `validation`; `readme` | FDE M01 U01 L01 v0.1, Segments 02–08B |
| Numbers | `one to five`; `six`; `version zero point one, 2026-11-23` | FDE M01 U01 L01 v0.1, Branch 03 and closing version line |
| Code-mixed speech | Not present in the English masters. Create only in the separately reviewed regional script, preserving the English name, acronym and technical term where the term map says so. | Workflow requirement, not an extracted English quote |

### 3.2 Representative source sentences

Use these exact English sentences as the meaning anchor. The regional reviewer decides the target-language wording; the test records both forms.

1. “It’s called Harbour Dairy, and it’s fictional. Early one morning, an assistant shows a dispatcher a suggestion: send the vehicle to Route B before Route A.” — [[ag-m01-l01-english-master-script-v0.1|AG M1 L1]], Segment 01.
2. “The A I has decided the route.” — [[ag-m01-l01-english-master-script-v0.1|AG M1 L1]], Segment 01.
3. “The customer name arrives as Mira Stores, with extra spaces before and after it.” — [[fde-m01-u01-l01-english-master-script-v0.1|FDE M01 U01 L01]], Segment 02.
4. “A Python dictionary groups named fields and their values into a record.” — [[fde-m01-u01-l01-english-master-script-v0.1|FDE M01 U01 L01]], Segment 03.
5. “A tuple can hold a fixed sequence, such as a rejected record's position and reason.” — [[fde-m01-u01-l01-english-master-script-v0.1|FDE M01 U01 L01]], Segment 05.
6. “A type hint describes the expected kind of value and can help an editor or a checking tool identify some mistakes.” — [[fde-m01-u01-l01-english-master-script-v0.1|FDE M01 U01 L01]], Segment 07.
7. “Never commit a password, an A P I key, a connection string or a configuration file containing secrets.” — [[fde-m01-u01-l01-english-master-script-v0.1|FDE M01 U01 L01]], Segment 08A.
8. “The contract says priority must be a number from one to five.” — [[fde-m01-u01-l01-english-master-script-v0.1|FDE M01 U01 L01]], Branch 03.

This is a finite sample. It does not contain every word in the scripts, and it does not become exhaustive by adding one more pass.

### 3.3 Code-mixed speech

Code-mixed speech means a regional-language carrier sentence that keeps selected English names, acronyms or technical terms. It is a real test case because a voice may pronounce `Harbour Dairy`, `A I`, `Python` or `2026-11-23` differently when they sit inside a regional sentence.

The fluent reviewer must:

- write the actual regional sentence;
- mark which spans stay in English and why;
- keep canonical names and terms unless the Founder-approved term map says otherwise;
- record the sentence and the reviewer's decision.

An English-only pattern illustrates the requirement; it is not target-language copy:

```text
[regional carrier] + Harbour Dairy + Route B + A I + [regional carrier]
```

Do not invent a regional sentence, run it through a translator and call it reviewed. If no fluent reviewer is available, mark the language `Blocked`.

## 4. Language matrix

| Language | Locale tag | Required human reviewer | Required seed coverage |
|---|---|---|---|
| Tamil | `ta` | Named fluent Tamil reviewer | All term categories; at least one full source sentence; at least one code-mixed sentence; opening and closing segment boundaries. |
| Hindi | `hi` | Named fluent Hindi reviewer | Same. |
| Telugu | `te` | Named fluent Telugu reviewer | Same. |
| Malayalam | `ml` | Named fluent Malayalam reviewer | Same. |
| Kannada | `kn` | Named fluent Kannada reviewer | Same. |

A language row is not started until the reviewer is named and the voice/provider step is separately authorised. Do not assume that a voice exists for a language, that a candidate voice is approved, or that one reviewer can approve another language.

## 5. Test-set composition

For each language, build a test set with these contexts:

1. **Isolated term** — the name, acronym, technical term or number alone.
2. **Carrier sentence** — the term inside a short regional sentence.
3. **Representative source sentence** — a reviewed regional rendering of one of the source sentences in section 3.2.
4. **Code-mixed sentence** — the regional carrier with the English term retained.
5. **Segment boundary** — the opening and closing lines of the selected source segment, to catch truncation and joins.
6. **Number and version stress** — `one to five`, `six`, `version zero point one, 2026-11-23`.

Test every seed item in section 3.1 at least once. Do not claim that this covers every possible word or every pronunciation in the lesson.

## 6. Procedure

1. Select the approved English master, segment or branch, version and source path from [[academy-tutor-scripts-index-v0.1|the script index]]. Record them.
2. Extract the term inventory from that source. Do not substitute terms from memory, a different lesson or a legacy batch.
3. Ask the fluent reviewer to prepare the regional script, term map and code-mixed spans. Mark machine-generated text as unreviewed until the reviewer checks it.
4. Build the test set in section 5 and record the exact input text.
5. Use only a voice and provider that are separately authorised for a controlled test. If that authority is absent, stop after the test plan.
6. Run each test and record the voice label, visible voice ID, settings, provider/site, date, context and exact input.
7. Listen first in isolation and then in the carrier sentence or paragraph. A term that works alone may fail in context.
8. Have the named human reviewer check meaning, pronunciation, terminology, register and cultural suitability.
9. Record the result as `pass for this test`, `retest`, `unresolved` or `rejected`. Do not record `approved language` from a sample test.
10. Preserve failed variants and the reviewer's correction. Retest after a change.
11. Leave unresolved terms open and hand them to the Founder; do not silently choose a pronunciation.

Audio generation, external-provider use, Google Drive creation or upload, S3 upload and learner release remain separately gated under [[academy-voice-and-translation-operations-guide-v0.1|the operations guide]].

## 7. Test record

Use one row per test. A copy belongs in the task handoff.

| Field | Entry |
|---|---|
| Test ID | `<e.g. TA-AG-M01-L01-S01-TERM-001>` |
| Date | `<YYYY-MM-DD>` |
| Source title / version | `<exact title and version>` |
| Source segment | `<segment or branch>` |
| Language / locale | `<ta / hi / te / ml / kn>` |
| Canonical source item | `<exact English name, acronym, term, number or sentence>` |
| Regional test text | `<reviewed regional wording; mark code-mixed spans>` |
| Code-mixed? | `<yes / no; which spans remain English>` |
| Provider / site | `<name and URL, or "not used">` |
| Voice label / ID | `<as displayed, or "not displayed">` |
| Settings | `<speed and other visible settings>` |
| Context | `<isolated / carrier / full sentence / boundary / paragraph>` |
| Observed result | `<what was heard, including truncation or wrong term>` |
| Human reviewer | `<name / role>` |
| Reviewer decision | `<pass for this test / retest / unresolved / rejected>` |
| Retest or follow-up | `<test ID or action>` |

## 8. What a pass means

A pass means: for this source version, language, regional script, voice, setting, context and date, the named reviewer heard the intended term or sentence and accepted it for this test.

A pass does **not** mean:

- the whole language is approved;
- the voice or provider is approved;
- the regional script is approved for release;
- the audio exists, is uploaded or may be released to learners;
- every word in the lesson has been tested.

## 9. Stop conditions

Stop and ask the Founder when:

- no fluent reviewer is named for the language;
- the source, version or segment cannot be confirmed;
- the voice, provider or test is not authorised;
- the regional script or code-mixed sentence has no human review;
- a term changes meaning, a name changes, or a number/version becomes ambiguous;
- the test requires an external provider, credentials, Drive/S3 access or learner data;
- the result is being presented as production or learner approval.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-12-03 | Created a finite, source-linked regional pronunciation test workflow for Tamil, Hindi, Telugu, Malayalam and Kannada. Extracted names, acronyms, technical terms, numbers and representative sentences from AG M1 L1 and FDE M01 U01 L01; added code-mixed test requirements and a per-test record. No provider, generation, upload or release authority is granted. |
