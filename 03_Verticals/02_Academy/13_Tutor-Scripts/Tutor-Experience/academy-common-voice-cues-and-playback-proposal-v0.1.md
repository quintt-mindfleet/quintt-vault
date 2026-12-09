---
title: "Academy Voice Tutor — Common Cues and Playback Strategy"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tutor-scripts-index-v0.1]]"
  - "[[academy-audio-filename-dictionary-v0.4]]"
  - "[[ag-english-voice-script-blueprint-v0.1]]"
  - "[[academy-learning-experience-architecture-v1.2]]"
  - "[[academy-tutor-architecture-v1.2]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/13_Tutor-Scripts/Tutor-Experience/academy-common-voice-cues-and-playback-proposal-v0.1.md"
tags: [academy, voice-tutor, common-cues, playback, founder-review, draft]
---

# Academy Voice Tutor — Common Cues and Playback Strategy

> **Migration pointer (2026-12-09): the audio filename dictionary is now [[academy-audio-filename-dictionary-v0.4]]. This document's original reference to `academy-audio-filename-dictionary-v0.3` is preserved unaltered under the locked-content rule.**

> **Founder-approved cue and playback direction.** The Founder approved these suggestions and authorised cue-script drafting, including text-first return and opt-in playful nicknames. Historical proposal and recommendation wording below records the earlier state. The Founder subsequently approved the authored cue script and register. Operational safeguards, time bands, mapping implementation and audio production remain separate. See [[academy-common-cues-english-master-script-v0.1]] and [[academy-common-cues-register-v0.1]].


**Founder-review proposal, not an implemented interaction or authorised audio-production package.** This identifies reusable cues across AG, FDE and their qualification programmes, and a proposed mapping approach informed by their lessons, core segments, branches and separate activities. Script content approval does not approve these cue words, UX behaviour, time bands, nicknames or playback architecture. Examples are proposed English speech, not final payloads or a new formal assessment rule.

## 1. The central distinction: a warm voice is not a live listener

Prepared recordings can sound natural and relevant without pretending they have heard a learner, recognised an emotion or assessed an answer. Use fixed, situation-appropriate phrases only when the corresponding event is established. The text tutor's interactive support is distinct; an audio cue cannot respond spontaneously. Avoid invented praise such as “I can see you understood,” “great answer,” or “I remember you were stuck,” unless a separately authorised and truthful interaction can establish the fact. Cues should add orientation, not talk over or delay learning.

## 2. Proposed cue families and examples

These examples illustrate direction, not a requirement to record every variant. A cue is a separate asset from the lesson teaching payload; do not stitch internal headings, filenames or private notes into speech.

| Event / cue family | When it helps | Example proposed spoken payload | Boundary |
|---|---|---|---|
| Session greeting | User explicitly starts or resumes a session. | “Good morning. Shall we pick up where you left off?” | Offer time-of-day variants only when a local time is available and use is appropriate; a recording does not hear an answer. |
| Time-neutral greeting | Time is unknown or time-specific greeting is disabled. | “Welcome back. You can continue from where you stopped.” | Do not infer the user's location or identity. If there is no saved location, use a neutral opening instead. |
| Lesson opening | First entry to a lesson, before core teaching. | “Let’s begin with the central idea.” | Avoid repeating this before each segment. The lesson script carries the actual subject. |
| Resume after interruption | A saved resume point is available and user chooses it. | “Welcome back. You can continue from your saved place.” | Do not claim the learner remembers or understood; if the point is unavailable, offer a neutral choice. |
| First visit to a block | A new teaching segment begins. | “Let’s look at the next part.” | Often omit; the core script may already provide its own transition. |
| Return to a previous block | Learner deliberately navigates back to a block. | “You’re back at an earlier part. You can read it or play the explanation again.” | Recommend text first, with replay under learner control; do not automatically replay or suggest the tutor heard a question. |
| Replay requested | User explicitly requests the original audio. | “Let’s listen to that explanation again.” | Optional: immediate playback without a cue may be quicker. Never prepend a cue on every replay by default. |
| Optional explanation | Learner chooses the authored alternative. | “Here’s another way to understand the idea.” | Select a mapped branch, not an invented live response; return to its mapped next core segment. |
| Analogy or additional example | Learner selects an authored branch. | “Let’s look at a different comparison.” / “Here’s another example.” | Choice labels and accessible text alternatives remain available; do not say the learner needed help. |
| Return from branch | The selected branch ends. | “Let’s return to the lesson.” | Play only if the join is otherwise unclear; avoid cue stacking before the next core segment. |
| Move to an activity | A disclosed formative activity is ready. | “Now it’s your turn to explore the idea.” | Do not imply an environment, tool or activity is available unless it actually is. |
| Pause for reflection | An authored question invites thought. | “Take a moment to consider it.” | No mandatory silence or claim the recording waits, listens or grades. |
| Optional interactive help | The learner explicitly opens available text support. | “You can explore this further in the text tutor.” | Use only where the feature is actually available; private support and formal assessment remain distinct. |
| Activity submission acknowledgement | A submission has actually been received. | “Your response has been received.” | Confirm receipt only, not correctness, pass, completion or assessor review. Use a text confirmation too. |
| Feedback available | Authorised feedback is actually available. | “Your feedback is ready to review.” | Do not claim a faculty member reviewed it unless that is established and disclosed. |
| Interruption or audio unavailable | An actual playback failure is detected. | “The audio isn’t available right now. You can continue with the text.” | Always provide the message in accessible text; a spoken cue is possible only if separate audio playback actually works. Do not promise recovery, diagnose a cause or claim detection where no reliable signal exists. Do not trap the learner. |
| Lesson close | Learner reaches an actual end and chooses to continue or leave. | “That brings us to the end of this lesson. You can revisit any part when you need it.” | End of playback is not course completion or proof of understanding. Avoid using this if an authored lesson already says the same thing. |
| Formal assessment boundary | At the start of a disclosed assessment context. | “This is an assessment activity. Please follow the instructions shown.” | No coaching, answers, unapproved feedback or reassuring claims about the result. The separate approved assessment notice and assistance rules govern. |

## 3. Time-of-day and names — proposed safeguards

Candidate greeting variants: “Good morning,” “Good afternoon,” “Good evening,” and “Hello. Welcome back.” A night-specific greeting could be considered, but a person may work different hours; do not suggest that late study is unhealthy or praise them for it. A system-derived local time and its time zone can be wrong, unavailable or change during travel. If time is uncertain, use the neutral greeting. Exact time bands, time-zone source and whether any preference is stored remain open; no system access is implied.

The Founder's “owl” idea could be a playful optional variant, for example, “Hello, night owl. Welcome back.” **Recommendation: opt-in only**, with neutral wording as the default. A person may dislike a nickname, share a device, use a screen reader or not identify as an owl. Never infer a name, gender, age or personal trait, or describe someone as tired from the clock. Other possible opt-in playful styles could be considered after testing, but do not invent a general nickname policy or use account names in reusable audio. Name pronunciation and use of a learner's actual name are separate decisions.

## 4. Mapping: the learner’s intention comes before a cue

| Situation | Proposed default | Optional action / accessibility |
|---|---|---|
| First entry, new segment | Present the content; play the mapped core only under the eventual playback preference. Use a transition only when it adds orientation. | Read the text, pause, skip or choose an authored explanation, analogy or example where provided. |
| Previous block after it was already played | Show the previous block text without automatically replaying its full recording. A short return cue is optional and suppressible. | Explicit **Replay explanation**; optional branch choices where mapped; preserve keyboard and screen-reader access. No assumption of comprehension. |
| Back to a block never played | Show content and the available audio; do not infer playback history if state is unavailable. | Offer play, read or skip under the same user preference. |
| Return after leaving a lesson | Offer resume from a known saved point or choose another block. | If state is missing or uncertain, show a neutral start rather than asserting a saved point. |
| Branch selected | Play the selected prepared explanation, analogy or example, then return to the recorded core join. | Offer text and replay; use a brief return cue only if useful. A branch does not alter the required lesson or act as a gate. |
| Accessibility or audio preference | Text, controls and transcript remain usable regardless of audio. | Muting or reduced cues should be possible; investigate accessible settings and user testing before design approval. |

**Important design question:** “previous block” may refer to a written lesson block, a voice segment or a practice screen. These do not necessarily have the same boundaries. Before mapping, make a source-to-playback register linking each written block or step to its core audio segment(s), optional branches, entry and return point, transcript and approved cue event. A single written block may map to multiple audio segments; do not assume one-to-one. If a learner goes back for a keyword, text-first is likely faster than replay, but test this with actual users rather than treating it as a proven universal preference.

## 5. Prioritisation and controls

**First candidate set for discussion:** neutral and time-specific opening, lesson opening/close, previous-block return, optional replay, branch entry/return, activity invitation, saved-place resume and audio-unavailable fallback. Start with short, varied but limited alternatives; add other cues only when the experience establishes the triggering event and they improve comprehension. A receipt, feedback or assessment cue depends on its respective operational process and should not be included merely because a button exists. An optional cue can be omitted where the adjacent authored lesson already contains a natural transition.

Before any implementation or audio generation: approve wording, user-control defaults and nickname policy; define meaningful events and absence/failure handling; align to locked Academy architectures through authorised work; verify accessibility and transcript parity; review script and cue rights, privacy and provider terms; test actual voices, pronunciations, timing, interruptions and joins. Plan sample-based usability checks across first entry, previous-block navigation, resume, branch, unavailable audio and assessment boundaries. Measure whether cues help or interrupt, and test with muted audio and screen readers. No cue, system-time access, recording, model processing or UX feature is created by this proposal.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed common cue families and intent-based playback mapping for Founder discussion; no implementation or audio generation authorised. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the suggested cue and playback direction; authored wording and operational release remain separate. |
| v0.1 | 2026-11-23 | Recorded subsequent Founder approval of the cue script and register; operational release remains separate. |
