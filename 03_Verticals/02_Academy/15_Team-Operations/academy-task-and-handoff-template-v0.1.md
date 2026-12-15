---
title: "Academy Task and Handoff Template"
type: template
status: draft
version: v0.1
last_updated: 2026-12-03
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-voice-and-translation-operations-guide-v0.1]]"
  - "[[academy-regional-pronunciation-test-workflow-v0.1]]"
  - "[[academy-tutor-scripts-index-v0.1]]"
  - "[[academy-audio-filename-dictionary-v0.3]]"
  - "[[academy-audio-source-lineage-checklist-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/15_Team-Operations/academy-task-and-handoff-template-v0.1.md"
tags: [academy, team-operations, template, handoff, voice, translation, draft]
---

# Academy Task and Handoff Template

Copy this template into a separate working record for each task. Do not edit approved source documents in place. Use one record per language and per segment or branch where practical.

## 1. Task header

| Field | Entry |
|---|---|
| Task ID | `<e.g. AG-M01-L01-EN-S03-TA-001>` |
| Date opened | `<YYYY-MM-DD>` |
| Requested by | `<name / role>` |
| Task owner | `<name / role>` |
| Task type | `<learning / payload / voice test / pronunciation test / translation / listening QC / filename check / other>` |
| Current label | `<Not started / Source checked / Draft payload / Ready for review / Changes requested / Approved for next step / Blocked>` |
| Payload status | `<draft only / reviewed / production-approved by Founder; or "not applicable">` |
| Next decision owner | `<Founder / reviewer / team member>` |
| Classification | `<Hybrid IP / other as recorded>` |
| Access restriction | `<as recorded in the source>` |

## 2. Scope

| Field | Entry |
|---|---|
| Programme | `<AG / AG FQP / FDE / FDE FQP / common cue / other>` |
| Module / unit / lesson | `<as in source>` |
| Segment or branch | `<segment ID and heading>` |
| Language and locale | `<en-IN / ta / hi / te / ml / kn / other>` |
| Source language | `<normally English>` |
| Intended output | `<payload / test record / translation draft / QC record / filename check>` |
| In scope | `<what this task will do>` |
| Out of scope | `<what this task will not do>` |

## 3. Source records

| Field | Entry |
|---|---|
| Source title | `<exact title>` |
| Source path | `<exact vault path>` |
| Source version | `<vX.Y>` |
| Source status | `<draft / living / locked / other>` |
| Source approval | `<decision or approval reference, or "none recorded">` |
| Dictionary key | `<planned object key, or "not applicable">` |
| Source manifest | `<link or "not checked">` |
| Known conflict | `<none / describe>` |

Before drafting:

- [ ] The source is the approved English master, not a draft, summary or legacy file.
- [ ] The source version is current for this task.
- [ ] The segment or branch identity matches the source and dictionary.
- [ ] The material is permitted in this handoff.
- [ ] The task is within the current authority.
- [ ] A named reviewer is available where human review is required.

## 4. Boundaries

- [ ] No change to the approved source.
- [ ] No learner personal data, secret, credential or Closed IP in this record.
- [ ] No product development, deployment, infrastructure or database work.
- [ ] No pull request, merge or push to `main`.
- [ ] No audio generation, translation release or upload unless separately authorised.
- [ ] The proposed shared Google Drive handoff is not treated as approved; no folder created and no upload made.
- [ ] No claim that the SPOC's Arena account can select the branch until that is tested.
- [ ] No claim of approval that has not happened.

## 5. Prepared payload or draft

Record the exact text or working notes here. Do not paste a full lesson, internal register, protected assessment material or hidden instruction.

```text
<spoken payload or translation draft>
```

Checks completed:

- [ ] Headings, YAML, labels, notes and stage directions removed.
- [ ] Names, acronyms, numbers, currency, versions, negations and code meaning checked.
- [ ] Spoken form mapped back to the canonical written term.
- [ ] Translation meaning and terms reviewed by a fluent human.
- [ ] Segment boundaries and joins checked.

## 6. Voice test record

Complete only when a controlled test is separately authorised.

| Field | Entry |
|---|---|
| Site / provider | `<name and URL>` |
| Browser / version | `<as displayed>` |
| Date | `<YYYY-MM-DD>` |
| Voice label | `<as displayed>` |
| Voice ID if visible | `<value or "not displayed">` |
| Settings | `<speed and other available settings>` |
| Exact input | `<fictional, non-sensitive test sentence>` |
| Observed result | `<what was heard>` |
| Reviewer | `<name>` |
| Decision | `<accepted for this test / retest / unresolved / rejected>` |

## 6A. Regional pronunciation test record

Use one row per test; add rows as needed. See [[academy-regional-pronunciation-test-workflow-v0.1|the regional pronunciation test workflow]] for the finite seed set and limits.

| Test ID | Source / segment | Language | Canonical item | Regional test text | Code-mixed spans | Voice label / ID | Provider / settings | Context | Result | Human reviewer | Decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `<ID>` | `<source vX.Y, segment>` | `<ta / hi / te / ml / kn>` | `<name / acronym / term / number / sentence>` | `<reviewed wording>` | `<English spans retained>` | `<as displayed>` | `<site / speed>` | `<isolated / carrier / sentence / boundary>` | `<heard>` | `<name / role>` | `<pass for this test / retest / unresolved / rejected>` |

A pass is limited to this test, voice, context, source version and date. It is not language, provider, production or learner-release approval. This test set does not cover every possible word.

## 7. Listening and QC record

| Field | Entry |
|---|---|
| File or preview checked | `<name / secure location>` |
| Source version checked | `<vX.Y>` |
| Duration / format | `<value / format, or "not applicable">` |
| Checksum | `<value, or "not calculated">` |
| Meaning and completeness | `<pass / issue / not checked>` |
| Pronunciation and terms | `<pass / issue / not checked>` |
| Numbers, negation and endings | `<pass / issue / not checked>` |
| Joins and order | `<pass / issue / not checked>` |
| Language review | `<reviewer and result>` |
| Accessibility or comprehension note | `<note>` |
| Corrections needed | `<list or "none">` |

## 8. Decision and handoff

| Field | Entry |
|---|---|
| Current result | `<draft / ready for review / changes requested / blocked>` |
| What is approved | `<exact scope, or "nothing">` |
| What is not approved | `<audio / upload / release / provider / other>` |
| Reviewer | `<name / role>` |
| Review date | `<YYYY-MM-DD>` |
| Founder decision needed | `<yes / no; describe>` |
| Handoff destination | `<proposed shared Google Drive / later S3 / not selected>` |
| Destination authority | `<owner, permissions, access list, retention, naming and upload authority confirmed? or "not confirmed">` |
| Next action | `<one concrete action>` |
| Handoff recipient | `<name / role>` |

## 9. Open issues

| Issue | Impact | Owner | Next action |
|---|---|---|---|
| `<issue>` | `<impact>` | `<owner>` | `<action>` |

## 10. Change log

| Date | Change | Author |
|---|---|---|
| `<YYYY-MM-DD>` | `<created / updated>` | `<name>` |
| 2026-12-03 | Added payload status, regional pronunciation test record, Drive-vs-S3 handoff fields and GitHub access caveat. | Quintuple KB |
