---
title: "Academy Common Voice Cues — Trigger and Mapping Register"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-common-cues-english-master-script-v0.1]]"
  - "[[academy-common-voice-cues-and-playback-proposal-v0.1]]"
  - "[[academy-audio-filename-dictionary-v0.4]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/13_Tutor-Scripts/Tutor-Experience/academy-common-cues-register-v0.1.md"
tags: [academy, voice-tutor, common-cues, english, register, locked]
---

# Academy Common Voice Cues — Trigger and Mapping Register

> **Migration pointer (2026-12-09): the audio filename dictionary is now [[academy-audio-filename-dictionary-v0.4]]. This document's original reference to `academy-audio-filename-dictionary-v0.3` is preserved unaltered under the locked-content rule.**

**Founder-approved cue register; not a system design, access grant or implementation.** The Founder approved the cue and playback suggestions, including text-first previous-block navigation and opt-in playful nicknames, and authorised drafting. Exact cue wording is Founder-approved; cue selection and rotation, time bands, settings and implementation remain subject to separate design and approval. The cue source is [[academy-common-cues-english-master-script-v0.1]]. Copy only a cue's spoken paragraph, never the identifier or table. Voice, speed, pronunciation, tested output and human sign-off remain to be recorded before production.

## Cue triggers and selection

Select at most one applicable cue per event; an entry in a group is an alternative, not a sequence. Omit a cue when it duplicates the adjacent lesson, when its event cannot be established, or when the learner has disabled it. This list is a proposed design reference, not proof of an implemented event or access to time or progress. Never insert a cue that reveals answers or creates unapproved help in a formal assessment.

| Cue | Family and event | Selection and safety condition | Alternatives group |
|---|---|---|---|
| G01 | Greeting: First or neutral start | Default first start; no time or prior session assumed. | G-start |
| G02 | Greeting: Morning start | Known local time and eventual morning band; no prior progress claim. | G-morning |
| G03 | Greeting: Morning start | Known local time and eventual morning band. | G-morning |
| G04 | Greeting: Afternoon start | Known local time and eventual afternoon band. | G-afternoon |
| G05 | Greeting: Afternoon start | Known local time and eventual afternoon band. | G-afternoon |
| G06 | Greeting: Evening start | Known local time and eventual evening band. | G-evening |
| G07 | Greeting: Evening start | Known local time and eventual evening band. | G-evening |
| G08 | Greeting: Night start | Reliable local night time; neutral if unknown. | G-night |
| G09 | Greeting: Night start | Neutral night alternative; no inference about tiredness. | G-night |
| G10 | Greeting: Night start with playful nickname | Only opt-in playful nickname plus reliable local night; do not infer preference. | G-night-playful |
| G11 | Greeting: Night start with playful nickname | Only opt-in playful nickname plus reliable local night; test preference and accessibility. | G-night-playful |
| G12 | Greeting: Known return | A return is established; no saved point assumed. | G-return |
| G13 | Greeting: Unknown time and state | No prior visit or saved state assumed. | G-neutral |
| R01 | Resume: Saved place offered | Only when a saved place is available. | R-resume |
| R02 | Resume: Saved place offered | Only when a saved place and choice are available. | R-resume |
| R03 | Resume: Saved place unavailable | When location is unknown; never claim that a saved point exists. | R-unknown |
| L01 | Lesson opening: First lesson entry | Optional before core; omit if it repeats the lesson opening. | L-open |
| L02 | Lesson opening: First lesson entry | Optional before core; no compulsory listening implied. | L-open |
| L03 | Transition: New block | Only on actual forward movement; omit if adjacent content already transitions. | L-next |
| L04 | Transition: New block | Optional; no claim about learner progress. | L-next |
| L05 | Previous block: Return to earlier block | Text first; no automatic full replay; brief cue optional and suppressible. | L-back |
| L06 | Previous block: Return to earlier block | Same as L05; no claim the learner heard or understood it. | L-back |
| L07 | Replay: User requested replay | Optional only after explicit replay request; immediate playback may be preferable. | L-replay |
| L08 | Replay: User requested replay | Optional only after explicit replay request; avoid cue on every replay. | L-replay |
| B01 | Alternative explanation: User chose explanation branch | Only when a mapped alternative explanation is selected. | B-explain |
| B02 | Alternative explanation: User chose explanation branch | Same selection condition as B01. | B-explain |
| B03 | Analogy: User chose analogy branch | Only when a mapped analogy is selected. | B-analogy |
| B04 | Analogy: User chose analogy branch | Same selection condition as B03. | B-analogy |
| B05 | Additional example: User chose example branch | Only when a mapped extra example is selected. | B-example |
| B06 | Additional example: User chose example branch | Same selection condition as B05. | B-example |
| B07 | Branch return: Selected branch ends | Only if a mapped return exists and the join needs orientation. | B-return |
| B08 | Branch return: Selected branch ends | Only if mapped next part exists; no competence claim. | B-return |
| A01 | Activity: Formative activity is available | Only for available formative activity; no assumption of a running tool. | A-start |
| A02 | Activity: Formative activity is available | Only for an available formative activity; no fabricated environment. | A-start |
| A03 | Reflection: Authored reflection prompt | No mandatory wait and no claim that audio can hear a response. | A-reflect |
| A04 | Reflection: Authored reflection prompt | Learner controls pause; audio does not listen or grade. | A-reflect |
| A05 | Submission: Submission received | Actual receipt must be established; do not imply correctness or review. | A-received |
| A06 | Submission: Submission received | Only when recorded receipt is confirmed and continuation is available. | A-received |
| A07 | Feedback: Authorised feedback available | Only after actual feedback is available; no implied faculty review. | A-feedback |
| A08 | Feedback: Authorised feedback available | Same condition as A07; no outcome or correctness claim. | A-feedback |
| H01 | Text support: Interactive text support available | Only when available and permitted; assessment restrictions apply. | H-support |
| H02 | Text support: Interactive text support available | Only where support is available and permitted. | H-support |
| X01 | Audio fallback: Actual playback failure | Always show accessible text; play audio cue only if separate playback works. | X-unavailable |
| X02 | Audio fallback: Actual playback failure | Only when failure and written content are actually established; text fallback required. | X-unavailable |
| C01 | Lesson close: Actual end of lesson | Only at lesson end; not proof of mastery, completion or certification. | C-close |
| C02 | Lesson close: Actual end of lesson | Only at lesson end; omit if core already supplies equivalent closing. | C-close |
| E01 | Formal assessment: Disclosed assessment begins | Neutral boundary cue only; approved assessment notice and assistance rules govern. | E-assessment |
| E02 | Formal assessment: Disclosed assessment begins | Only when the approved instructions are present; no coaching or result. | E-assessment |

## Conceptual playback mapping

1. **Start:** choose a time-appropriate cue only if the eventual time-zone source and time band are known; otherwise choose G01 or G13. G10 and G11 are optional playful night variants requiring explicit opt-in. Do not combine several greetings. A saved-place cue is used only if the relevant state exists; do not claim a prior visit or saved place when it does not.
2. **First lesson/block:** optionally use L01 or L02 before the first core segment. L03 or L04 may orient a forward move but are normally omitted where the core already bridges naturally. The separate lesson register defines the core sequence.
3. **Back to a block:** show the earlier written block first, with no automatic full replay. L05 or L06 is optional and suppressible. Present an explicit replay choice. L07 or L08 may be used after replay is requested, but immediate replay without a cue is a valid and likely faster alternative. Do not assert the learner previously listened if the state is unavailable.
4. **Optional teaching:** on explicit branch choice, B01 or B02 precedes the mapped alternative explanation, B03 or B04 the analogy, and B05 or B06 the additional example. The lesson's own register supplies the specific entry and return; B07 or B08 may orient the return if needed. Use one cue, not all alternatives, and avoid duplicate transitions.
5. **Activity and feedback:** A01 or A02 may introduce a real available formative activity; A03 or A04 can accompany a reflection prompt without forced waiting. A05 or A06 requires confirmed receipt; A07 or A08 requires actually available authorised feedback. Do not treat receipt as correctness or assessment outcome. H01 or H02 applies only to available and permitted interactive text support.
6. **End, error and assessment:** C01 or C02 may close an actual lesson, without claiming mastery. X01 or X02 needs a known failure and an accessible text message; spoken playback of an error cue is possible only if a separate audio path works. E01 or E02 is a neutral formal-assessment boundary, never an instruction to use unapproved assistance or a substitute for the full notice.

The source-to-playback registers already map lesson steps and optional branches, but **do not establish a complete mapping from every future UX block to every audio segment and event**. A written block can map to multiple segments or a practice screen. The full inventory, state and accessible controls must be designed and tested with actual UX before release. No one-to-one mapping, event detection, system clock, cue rotation, availability or recording is implemented here.

## Unresolved operational gates

Before use, confirm voice and operator, local-time bands and source, nickname preference controls, accessibility, text equivalents, fallback, legal and privacy rules, asset/version handling and playback sequencing. Common cues use generic, non-identifying text; do not insert learner names or sensitive data into reusable recordings. Test core-only and branch joins, back-navigation, resume, muted mode, screen readers and false-event cases. Audio production and provider terms need separate authorisation and verification.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted event-to-cue register and safety conditions under Founder-approved direction; implementation and exact wording remain separate. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the cue register as authored; implementation and operational gates remain separate. |
