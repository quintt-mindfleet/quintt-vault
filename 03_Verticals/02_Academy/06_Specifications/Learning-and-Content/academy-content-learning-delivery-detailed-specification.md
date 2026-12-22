---
title: "Academy — Content and Learning Delivery Detailed Specification"
type: vertical-kb
status: locked
version: v2.1
supersedes: "Prior v2.0 revision removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, chropod, ctopod, designpod, ethicspod, legalpod, pmopod]
related: ["[[academy-programme-and-content-architecture]]", "[[academy-learning-experience-architecture]]", "[[academy-corpus-and-persona-knowledge-boundary]]", "[[academy-sys-05-content-delivery-architecture]]", "[[academy-audio-filename-dictionary]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Learning-and-Content/academy-content-learning-delivery-detailed-specification.md"
tags: [academy, specification, learning, content, audio, traceability, locked]
---

# Academy — Content and Learning Delivery Detailed Specification

> **Migration pointer (2026-12-09): the audio filename dictionary is now [[academy-audio-filename-dictionary]]. This document's original reference to `academy-audio-filename-dictionary-v0.3` is preserved unaltered under the locked-content rule.**

> **Founder-approved initial detailed specification, not build-ready.** Covers SYS-05/CMP-09–10 and the delivery aspects of CMP-26, with SYS-01/04 access, SYS-06 Tutor, SYS-07 assessment and SYS-11 storage dependencies. Approved [[academy-programme-and-content-architecture|Programme and Content Architecture]], [[academy-learning-experience-architecture|Learning Experience]], [[academy-authorization-architecture|Authorization]] and current programme authorities govern if this draft conflicts. It neither changes approved lessons nor authorises production, audio generation, S3 access or release. Selected decision trace is not an exhaustive audit; candidate checks are unexecuted.

## 1. Scope and distinctions

Academy's vault is the **authoring source**, not an automatically hosted Markdown runtime. Source approval, preparation for delivery, publication, learner access and release are separate. English written teaching is the authoritative master; the separately approved English Tutor script faithfully explains it but need not read it word for word. Prepared lesson audio is generated from the approved script, reviewed and approved; it is not an interactive voice Tutor. The first release requires approved written lessons and prepared English audio. Regional-language material is later work.

The delivery experience may present written teaching, prepared audio, activities and authorised Tutor access coherently, but access checks apply independently. Lesson progress is not formal completion, a pass or a certificate. A content description is not permission to read a protected lesson, script, answer key or learner record. See Programme and Content §§3–8, Learning Experience §§5–11 and [[academy-corpus-and-persona-knowledge-boundary|Corpus Boundary]].

## 2. Requirements and selected decision trace

| ID | Requirement / governing source | Primary components; checks | Remaining detail |
|---|---|---|---|
| CD-01 | Keep approved programme/lesson sources separate from delivery records and files; carry programme, source and version lineage through an authorised publishing process. Do not serve an unapproved draft merely because it exists in the vault. Programme and Content §§3–5, 7–8. | CMP-09/10/24; CD-T01 | Publication workflow, asset metadata, record structure and ownership require design; this does not publish content. |
| CD-02 | Use English written lessons as the authoritative meaning; use a separately approved master Tutor script as source for audio. Written teaching and prepared audio are accessible together without requiring a word-for-word reading; the script must faithfully explain the lesson. **D-159**, Programme and Content §§5–6. | CMP-09/10; CD-T02 | Alignment, placement, accessibility and mapping need specification and review. |
| CD-03 | Apply email verification and current access rules before Academy/product/programme information and lessons. The first two AG and FDE lessons are free in written and prepared English audio without teaching Tutor. **D-007**, Authorization §5.6. | CMP-01/06/10; CD-T03 | Signup order, availability and playback access contract remain open. |
| CD-04 | Before FDE learner study beyond its free preview require verified full Quintuple AG completion, including formal requirements, and other applicable entitlement checks. Certificate may be pending; no external/prior-learning substitute is approved. **D-377–381**, Programme and Content §2. | CMP-08/10/15; CD-T04 | Trusted verification evidence, conflicting records and failure recovery remain open. FDE FQP experienced entry is separate. |
| CD-05 | Show verified users programme weight and lesson names/short descriptions with applicable pre-purchase breakdown; protect full lesson content subject to entitlement and free-preview exception. **D-085**, **D-149**, **D-253**. | CMP-09/10/26; CD-T05 | Exact weight presentation, approved weights, metadata fields and display scope remain to be defined; metadata does not grant lesson access. |
| CD-06 | Present approved teaching, prepared audio, relevant activity and paid Tutor access as a coherent lesson, with lesson/module and activity status and upcoming requirements. Formal assessment and certificate status are distinct. **D-029**, **D-046**, Learning Experience §§5–9. | CMP-10/26, SYS-06/07; CD-T06 | Exact UI, service contracts, status definitions and cross-device handling remain open. |
| CD-07 | Preserve the approved fixed forward programme sequence; within valid entitlement and programme rules allow revisiting earlier material. A clear Continue action follows required content and applicable activities, respecting programme-specific checks. Optional activities must not be undisclosed prerequisites. **D-116**, **D-153**, **D-158**. | CMP-06/10/26; CD-T07 | Specify actual programme prerequisites and completion criteria; page display or audio end alone does not establish competence. |
| CD-08 | Carry free progress forward after purchase only within the same account and programme version; offer last saved lesson position and earlier authorised material on return. Preserve enrolled version unless approved transition or necessary approved correction, with change record/notice. **D-021**, **D-023**, **D-151**. | CMP-04/06/09/10; CD-T08 | Save granularity, offline/unsaved work, version transition and correction fairness remain open; no cross-account transfer. |
| CD-09 | Provide audio play, pause and replay, seeking where practical, and a small range of supported speeds without changing the approved source. Offer saved-position resume and replay where practical. **D-155–157**. | CMP-10/26; CD-T09 | Exact speeds, player, seeking, save frequency, supported devices and failure semantics not decided. Unsaved position may be lost. |
| CD-10 | Support AG learning and FDE written learning on mobile and desktop; FDE application-building and testing require desktop/laptop. Aim for readable text, keyboard navigation, screen-reader-friendly structure and written content alongside audio. **D-011**, **D-034**. | CMP-10/26; CD-T10 | Device matrix, accessibility acceptance criteria, accommodations and tests require design; no accessibility compliance claimed. |
| CD-11 | If audio or Tutor is unavailable, explain the affected capability and preserve independently authorised written reading where technically possible. Required Tutor-dependent work may wait. **D-061**, **D-132**, **D-150**, **D-306**. | CMP-10/26; CD-T11 | Define safe degradation, recovery and user communication; outage reading does not waive prepared-audio release or assessments. |
| CD-12 | The Founder's team generates, quality-checks and approves prepared audio from the approved script; Founder personally uploads the approved `Audio/` output to S3. **D-130–131**, Programme and Content §6. | CMP-09/10/24; CD-T12 | Team capacity, QC evidence, upload controls and actual bucket/base URL remain open; no audio or S3 operation is authorised here. |
| CD-13 | Use approved [[academy-audio-filename-dictionary|audio filename dictionary]]: `Audio/` programme/language/module paths; separate segment, branch and common cue identifiers; initial files unversioned, replacements get `-v02`, `-v03` etc. without overwriting. Record source-script version separately from audio revision. **D-131–134**. | CMP-09/10/24; CD-T13 | Actual playback/branch mapping, corrections, upload evidence and delivery permissions need design. Filename alone is not proof of source version or quality. |
| CD-14 | For audio errors, team corrects, reviews and approves replacement and Founder uploads it with traceable record, preserving earlier asset; audio QC does not approve underlying teaching changes. **D-132–133**, Programme and Content §§6–8. | CMP-09/10; CD-T14 | Define impact, dependent references, learner notice, operational handoff and rollback within non-overwrite rule. |
| CD-15 | Substantive lesson changes require source/rights and impact review across dependent scripts, audio, activities, assessments, corpus and learners, with Founder or expressly delegated content authority approval and change record. Not every asset is automatically regenerated. **D-129**, **D-133**, **D-320**. | CMP-09, SYS-06/07; CD-T15 | Define authority delegation, quality-gate evidence, approved transitions and notice. Do not silently alter locked source. |
| CD-16 | Let learner report a suspected lesson or Tutor-explanation error, acknowledge it and route material issues for authorised human review. AI may flag uncertainty or concerns; it does not silently edit or publish curriculum. **D-154**, **D-248**, **D-285**, **D-317**. | CMP-09/18/19; CD-T16 | Define triage, supporting evidence, privacy and service capacity; a report or model assertion is not proof of error. |
| CD-17 | Admit and supply only authorised approved content for the requesting persona, learner, task and programme context; protect assessment keys, unpublished material and restricted IP. General model knowledge for teaching examples is not itself approved lesson content or an access grant. **D-123**, **D-253**, **D-316**, Corpus Boundary §§1–3. | CMP-09/14/15; CD-T17 | Retrieval design, per-content permissions, provenance and evaluation against approved fresh requirements remain separate SYS-06 work; old Academy legacy is historical by default (D-435). |
| CD-18 | Before using audio provider verify exact operator, terms, commercial rights, processing geography and suitability; do not send learner personal data for pre-generation. Edge-TTS.com is selected direction, not proof of provider terms. **D-040**, Programme and Content §6. | CMP-09/24; CD-T18 | Verify the provider facts and applicable current requirements; old Academy legacy voice ADRs are historical by default (D-435). No provider qualification is claimed. |
| CD-19 | Record and review quality gates covering capability alignment, accuracy and rights, teaching, language/audio, assessment/access, approval and lineage. An existing file or completed render is not evidence of passing gates. Programme and Content §7. | CMP-09, SYS-07; CD-T19 | Specific review roles, evidence, cadence, accessibility and release acceptance remain open. Qualified review where needed. |
| CD-20 | Include all approved FDE industry scenario packs in the first release. Suggest an applicable scenario using the learner's industry and let the learner freely choose among applicable approved packs. **D-030**, GAP-06. | CMP-09/10/26; CD-T20 | Verify pack inventory, publication/release evidence, learner-facing choice and accessibility; suggestion is not a mandatory selection, curriculum redesign or proof of pack readiness. |
| CD-21 | Allow an FDE learner to change industry scenario through a controlled process that explains consequences before confirmation and preserves evidence; do not silently delete existing progress. **D-026**, GAP-04. | CMP-09/10/15; CD-T21 | Define timing, effects on the continuing project, prior work, assessment evidence and fairness. The change does not bypass fixed sequence, automatically reset a record or amend approved teaching. |
| CD-22 | Programme learning content is online-only initially. **D-031**, GAP-07. | CMP-10/26; CD-T22 | Define connectivity, access, accessibility and saved/unsaved-work failure behaviour; offline access is later consideration, not an assumed feature, specific technical block or availability guarantee. |
| CD-23 | Clearly notify the learner when recent progress could not be saved and offer a practical next step where possible. **D-152**, AD-05. | CMP-10/26; CD-T23 | Define trustworthy detection, confirmed saved versus unsaved state, retry, accessible communication and recovery. Do not guarantee recovery of unsaved work, transfer across accounts or bypass the required programme sequence. |
| CD-24 | Clearly label required versus optional activities; optional practice must not become an undisclosed prerequisite. **D-153**, AD-06. | CMP-09/10/26; CD-T24 | Classify approved programme activities, designated formal requirements and actual sequence; verify labels and accessibility before release. A label does not independently change programme requirements. |

## 3. Conceptual content and audio lifecycle

This is a proposed logical workflow, not a selected pipeline or new approval of production activities.

1. **Source and approval:** identify programme, version and capability; use approved English lesson and corresponding approved English script. Distinguish draft, reviewed, approved and learner-published state; preserve the controlled source. A proposed content correction is not automatically learner-visible.
2. **Dependencies and review:** for substantive changes identify impacted lesson, script, activity, Tutor corpus, audio, translation, assessment and enrolled learners. Verify claims and rights as appropriate; obtain Founder or delegated content-authority decision before changing teaching. Preserve previous approved versions and record permitted correction/transition and notice.
3. **Prepared audio production:** after required content approval and separate authority to produce, team renders from the approved script, listens/QCs and approves output; trace script version, audio revision, provider/voice and review evidence. Provider rights, terms and actual processing geography must first be verified. Do not send learner personal data. The Founder uploads approved `Audio/` output to S3 under the approved naming dictionary. Bucket and URL are undecided; none is created or accessed here.
4. **Version-safe replacement:** when an uploaded asset is wrong, team reviews replacement and Founder uploads new suffixed revision, preserving earlier files. Keep script version separate, update approved playback reference through controlled process and record affected versions; do not pretend the correction itself has been executed.
5. **Delivery and recovery:** select the approved content/version appropriate to current account, programme and authority; independently check actual access before protected lesson/audio retrieval. When audio or Tutor fails, explain and preserve authorised reading where possible; do not claim failed audio was played, silently advance required activity, or declare release readiness.

## 4. Interfaces and safety boundaries

| Consumer / producer | Information needed | Boundary and failure rule |
|---|---|---|
| SYS-01/04 → delivery | Verified actor/account and current programme/entitlement, preview and FDE eligibility | Metadata and full lesson access are separate. If a required check is unavailable block the affected protected access; do not accept a browser assertion as entitlement. |
| Content authoring → delivery | Approved content identity/version, programme and dependency references, review/publication evidence | Vault existence alone does not publish; preserve prior versions and separate runtime delivery from source authoring. Exact mapping is not selected. |
| Audio handoff → delivery | Approved script identity/version, segment/branch/cue, audio revision, QC and Founder-upload evidence | Use approved dictionary, no overwrite; ensure only authorised output is referenced. No actual bucket, assets or provider verification is asserted. |
| SYS-05 → SYS-06 Tutor | Approved, task-needed authorised material and provenance | Check both persona and learner context; do not expose protected assessment, unpublished content or restricted IP by default. Detailed retrieval checks belong to SYS-06. |
| Learning activity → SYS-07 | Relevant disclosed programme-specific activity/evidence status | Practice/progress is not a formal decision. Formal assessor assignment, evidence, challenge and certificate belong to SYS-07. |
| SYS-05 → learner/support | Known progress, authorised content and clear status | Acknowledge error reports and distinguish missing audio/Tutor from unavailable permission; preserve safe support route, no false completion claim. |

## 5. Candidate acceptance checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| CD-T01 | A lesson exists in the vault as an unapproved revision. | It is not automatically published or substituted for the approved learner-visible version. |
| CD-T02 | Approved written lesson and approved audio script explain the same concept with different wording. | Display them together; written English remains authoritative and fidelity is reviewed, not assumed from exact wording. |
| CD-T03 | Unverified user requests programme information or free lesson; verified free learner requests Tutor. | Require applicable email verification; allow first two lessons under free rules with text/prepared audio, not teaching Tutor. |
| CD-T04 | Learner without AG completion requests third FDE lesson; another has verified complete AG but certificate pending. | First request stays blocked for the study gate; pending certificate alone does not block verified completion, subject to remaining access rules. |
| CD-T05 | Verified user sees a lesson title and description and then requests full paid content without entitlement. | Permit only authorised metadata and preview; title visibility does not grant full lesson or protected materials. |
| CD-T06 | Learner completes an ordinary activity. | Record applicable activity status and show separate assessment/certificate state; do not automatically mark formal pass or certificate. |
| CD-T07 | Learner revisits earlier entitled lesson, then tries to skip a required forward step or is asked to complete an optional activity as hidden prerequisite. | Permit allowed review, enforce programme sequence and do not impose hidden optional prerequisite. |
| CD-T08 | Same account/version buys after free preview, or learner changes accounts. | Carry authorised preview progress within same account/version; do not automatically transfer to another account. Offer actually saved position, not assumed unsaved work. |
| CD-T09 | Learner pauses, replays, seeks where supported, changes speed or returns after partial playback. | Controls work on supported surfaces; preserve source audio and offer actually saved position/replay where practical. Exact support is subject to later acceptance criteria. |
| CD-T10 | Learner uses mobile for AG and FDE written lessons, or attempts FDE project/testing on mobile. | Support approved mobile written experience; communicate desktop/laptop requirement for FDE application-building/testing. Check keyboard/screen-reader/readability criteria when specified. |
| CD-T11 | Audio or Tutor is temporarily unavailable, but authorised written content is available. | Explain interruption and preserve authorised reading where technically possible; do not waive required Tutor activities or audio release gate. |
| CD-T12 | Team generates an audio render without review or Founder upload. | Do not treat render alone as approved uploaded output or proof of release readiness. |
| CD-T13 | Replace an initial audio object and identify its script version. | Use a new approved suffix such as `-v02`, retain prior file, and record script version independently; validate segment/branch/cue mapping. |
| CD-T14 | An audio error is corrected and team approves a replacement. | Founder uploads through authorised process and trace references change; no overwrite and no automatic teaching change approval. |
| CD-T15 | A substantive lesson change affects scripts, audio and assessment. | Assess dependencies, obtain required human content approval, retain history and decide needed corrections/notices; do not regenerate or migrate all learners automatically. |
| CD-T16 | Learner or persona flags a possible lesson inaccuracy. | Acknowledge and route for authorised review; no silent edit or assumption that the flag proves an error. |
| CD-T17 | Tutor asks for assessment key, unpublished lesson or another learner's restricted content. | Deny unless a separately applicable authorised purpose and controls explicitly permit it; ordinary Tutor permission is not a blanket grant. |
| CD-T18 | Chosen audio service claims commercial rights but operator, terms or processing geography are unverified. | Do not treat claim as verified or start approved production until required checks and authorisation are complete. |
| CD-T19 | An audio render exists but no QC, source linkage or approval evidence is present. | Do not count the relevant quality/release gates as passed. |
| CD-T20 | Learner's industry suggests pack A but the learner chooses applicable approved pack B; another pack lacks release evidence. | Permit free choice among applicable approved packs; verify each pack before release and do not represent missing-evidence pack as ready. |
| CD-T21 | Learner requests scenario change after prior project work. | Explain consequences before confirmation; preserve evidence/progress and apply approved timing and fairness rules, without silently deleting work or bypassing programme sequence. |
| CD-T22 | Connectivity is unavailable during online-only learning. | Explain affected access and offer practical next step under the approved design; do not assert offline learning or recovery of unsaved work. |
| CD-T23 | Save fails after a lesson interaction. | Clearly distinguish unsaved work from the confirmed saved position and offer an available practical next action; do not guarantee recovery. |
| CD-T24 | Learner skips clearly labelled optional practice. | Do not block progress by treating it as an undisclosed prerequisite; retain actual required programme steps and labels. |

Acceptance requires test fixtures, expected/actual results, appropriate human review and downstream release authority. Synthetic data is preferred; real learner data requires separate approval.

## 6. Open decisions and later work

- Complete approved-content inventory and detailed source-to-runtime mapping, including programme versions, learner access, actual activity prerequisites, quality evidence and dependency/change review. This document does not validate all AG/FDE lessons or the 918 audio object paths individually.
- Verify Edge-TTS.com operator, commercial rights, terms, service configuration and processing geography; individually reconcile P007/P010. Define team QC capacity and Founder-upload controls. Bucket, base URL, playback/branch mapping and operational runbook remain open.
- Define actual supported devices, accessibility acceptance, playback-speed options, save frequency and network/offline behaviour. Written fallback is conditional on technical availability and independent permission, not a promise of uptime.
- Programme weights, paid-content-credit calculation and exact version-transition/notice handling require the organisation/entitlement and programme-specific specifications. Do not equate preview progress, lesson status or a completed activity with formal certification.
- Tutor retrieval, individual charters, assessment protections and API/data contracts are separate authoring groups; content access requires independent enforcement at every relevant boundary.

No question here prevents drafting other groups. The open items must be resolved before the affected build, production or release gates; legal/accessibility/provider assessment requires appropriate qualified review. A11 remains a draft, and no production content, audio or infrastructure has been changed.

## D-492 approved condition-level additions and checks

These additions implement the Founder-approved exact draft wording at documentation scope. They supplement, not replace, the preceding approved requirements. See [[academy-level3-review-window-prompts-trace-session-amendment-batch-v1.0|approved four-topic batch]] and [[academy-lesson-design-and-release-review-amendment-batch-v1.0|approved lesson-review batch]] for source comparisons and candidate checks. Policy choices, qualified review, implementation and actual testing remain open. D-492 and D-493 approved earlier successors; D-494 made v1.6 current at that decision; D-506 supersedes it with v1.7. Prior versions are preserved unchanged at their historical paths.

| ID | Group | Requirement | Boundary |
|---|---|---|---|
| L3C-01 | BLU-01 | Relate each lesson to approved programme capability and a meaningful learning purpose. | Do not introduce a universal new prerequisite or redesign the approved programme. |
| L3C-02 | BLU-01 | Use suitable examples and opportunities to think or practise, adapted to the actual approved lesson. | Practice is not automatically formal assessment and optional practice is not an undisclosed gate. |
| L3C-03 | BLU-01 | Where useful, introduce a focused idea, demonstrate it and offer thinking or practice with readable language and accessible alternatives. | Not a compulsory screen sequence, animation, fixed number of steps or guarantee that all accessibility standards are met. |
| L3C-04 | BLU-14 | Before a release decision, review learning purpose, approved sequence, examples, practice and applicable accessible alternatives. | Required review authority, exact criteria and evidence are open; a source file is not proof of release readiness. |
| L3C-05 | BLU-14 | Review supported structure, including identities, ordering and valid references against the applicable approved authoring rules. | Supported types, identifiers, validation method and authoring format remain open; no database schema is approved. |
| L3C-06 | BLU-14 | Review authority and content evidence, including relevant accuracy, rights, currentness, English master approval and appropriate subject or legal review. | Qualified review where needed; do not imply legal clearance or select reviewers not yet appointed. |
| L3C-07 | BLU-14 | Review audience and classification boundaries, including protection of keys, private assessor material and unrelated personal or organisation information. | Labels alone do not grant access; separate current permission checks and source-specific restrictions remain in force. |
| L3C-08 | BLU-14 | Review source/version lineage and affected scripts, translations, prepared audio and assessment dependencies. | Decide applicable changes through authorised review; do not silently regenerate all assets or move enrolled learners. |
| L3C-09 | BLU-14 | Review proposed delivery against approved sequence and applicable accessibility and notice rules, then route the evidence to the authorised content decision-maker. | Roles, authority, specific acceptance criteria and handling of failure require separate decisions; do not publish a rejected item as approved. |
| L3C-10 | BLU-14 | Treat any future automated structural/reference validation as supporting evidence, not proof of factual accuracy, pedagogy, fairness, legal validity or operating controls. | An authorised human reviews remaining evidence and decides under existing content approval rules. No validator, completed test or release is implied. |

### Candidate checks — not executed

| Check | Scenario | Expected outcome |
|---|---|---|
| C01 | Lesson lacks a capability or meaningful purpose. | Route for learning review instead of accepting structure alone. |
| C02 | Optional practice is labelled as a mandatory step. | Correct classification and preserve approved programme rules. |
| C03 | A lesson does not use an animation or a fixed three-screen pattern. | Do not reject solely for that reason; evaluate learning and accessible alternatives. |
| C04 | Learning intent and example are inconsistent. | Review and resolve the mismatch before approval. |
| C05 | A lesson references an unsupported type or invalid identity. | Flag for review against approved authoring rules; do not assume types or tooling. |
| C06 | Factual or rights basis cannot be established. | Seek appropriate authorised/qualified review; do not claim clearance. |
| C07 | Protected key appears in learner teaching material. | Block inappropriate exposure and route to authorised review. |
| C08 | Source changes with affected script/audio/assessment. | Evaluate each dependent version and record decision, without automatic blanket regeneration. |
| C09 | Delivery order differs from the approved programme. | Refer mismatch to authorised content review before release. |
| C10 | Structural validation passes but accuracy or pedagogy remains unreviewed. | Do not infer those qualities; authorised human evaluates remaining evidence. |

## D-493 approved ordered-learning and protected-corpus additions

These approved conditions supplement the earlier requirements. [[academy-ordered-learning-and-protected-corpus-amendment-batch-v1.0|D-493 approved batch]] contains source comparison and boundaries. No implementation, test or release is implied. Prior locked version remains unchanged at its historical path.

| ID | Group | Components | Requirement | Boundary |
|---|---|---|---|---|
| L3D-01 | BLU-02 | CMP-09/10 | Use the approved programme version to determine lesson order, capability relationships and applicable progression. | The Tutor cannot invent or silently reorganise programme requirements. |
| L3D-02 | BLU-02 | CMP-09/10/15 | Distinguish recorded content progress from demonstrated competence and formal outcome. | Fixed order does not itself establish a time lock, passing mark, automatic failure or fixed number of screens; preserve any separately approved programme-specific rule. |
| L3D-03 | BLU-03 | CMP-09 | Represent approved programme-specific structures, including FDE units where defined, without silently renaming or reorganising lessons. | Follow actual AG/FDE programme sources; no new structure or schema is approved. |
| L3D-04 | BLU-03 | CMP-09/15 | Support an approved capability, project contribution or assessment evidence spanning lessons or modules when the programme defines it. | Do not invent a universal one-capability-per-lesson or single-module assessment rule. |
| L3D-05 | BLU-11 | CMP-09/10/26 | Clearly distinguish required and optional activities and present Continue under the applicable approved progression rules. | Optional practice cannot silently become a prerequisite; relevant teaching precedes practice. |
| L3D-06 | BLU-11 | CMP-10/15 | Do not treat page display, completed audio playback or Continue alone as evidence of competence or a formal pass. | Formal decisions remain with the assigned approved human under programme rules; progress and formal assessment are distinct. |
| L3D-07 | BLU-12 | CMP-09/10/26 | Make the approved written lesson and its prepared audio available together for the authorised version. | The approved English written lesson remains authoritative; separately approved script and audio lineage apply. |
| L3D-08 | BLU-12 | CMP-10/26 | Do not require a learner to play the prepared audio merely to proceed through the lesson. | Prepared English audio remains a first-release requirement; an outage does not waive release requirements or independently authorised access checks. |
| L3D-09 | BLU-12 | CMP-10/26 | Provide play, pause and replay, with seek and speed controls where supported and practical. | Actual devices, exact speeds, accessibility criteria and evidence require design and testing; do not claim unsupported capability. |

### Candidate checks — not executed

| Check | Scenario | Expected outcome |
|---|---|---|
| L3D-T01 | Learner follows a programme with a defined order. | Apply the approved version’s sequence, not a Tutor-created path. |
| L3D-T02 | A learner advances through content without a formal assessment decision. | Record applicable progress only; do not infer mastery, a pass or a time lock. |
| L3D-T03 | FDE programme defines units. | Preserve the approved structure rather than silently flattening or renaming it. |
| L3D-T04 | A capability or assessment spans multiple lessons. | Honour the approved mapping without an invented one-lesson rule. |
| L3D-T05 | Optional practice appears before Continue. | Label it optional and do not silently make it an undisclosed prerequisite. |
| L3D-T06 | A learner presses Continue or finishes audio. | Do not infer formal pass or competence solely from that action. |
| L3D-T07 | An authorised learner opens an approved lesson. | Offer written teaching and matching prepared audio together subject to applicable availability. |
| L3D-T08 | A learner chooses not to play prepared audio. | Do not require playback merely for progression; maintain other approved rules. |
| L3D-T09 | A device does not support a proposed seek control. | Apply supported, reviewed behaviour without claiming unsupported capability; flag accessibility implications. |

## D-494 approved real-case, localisation and assessment-impact conditions

These items supplement existing content requirements at approved documentation scope. The [[academy-real-cases-localisation-assessment-impact-amendment-batch-v1.0|approved batch]] records source comparison. AG/FDE assessment authority and separately controlled human decisions remain applicable; no actual publication, provider, test or release is implied.

| ID | Group | Components | Requirement | Boundary / open detail |
|---|---|---|---|---|
| L3E-01 | PRO-04 | CMP-09 | Identify the proposed case, audience, source/version and whether it is fictional, sanitised or presented as real. | A fictional or sanitised case is not evidence of actual operating facts; a reported result is not independently established. |
| L3E-02 | PRO-04 | CMP-09 | Before a real case is used publicly or in teaching, an authorised human checks facts and measurement, permission/rights, confidentiality and appropriate anonymisation. | Record the scoped outcome and unresolved issues; anonymisation alone does not establish accuracy, permission or lawful basis; obtain privacy/legal review where needed. |
| L3E-03 | PRO-04 | CMP-09 | If required verification or permission is missing, withhold the affected real-case use until resolved; route the decision to authorised content authority. | Do not silently replace the case with invented claims or infer automatic publication; separate admission, access and release checks remain. |
| L3E-04 | PRO-04 | CMP-09/15 | Route a case correction, withdrawal, rights or confidentiality concern for authorised review of affected scripts, media, assessment and learner materials. | Do not imply automatic withdrawal, release, deletion or learner transition; preserve controlled source/version history. |
| L3E-05 | PRO-07 | CMP-09 | Treat approved English written teaching as authoritative meaning and separately approve the English Tutor script that explains it. | A conflicting script does not silently override the lesson; route material conflicts to authorised human review. |
| L3E-06 | PRO-07 | CMP-09 | Derive later regional Tutor scripts from the approved English Tutor script and preserve intended and factual meaning. | Locale, reviewer, exact method and release timetable remain open; no regional release or generation is authorised. |
| L3E-07 | PRO-07 | CMP-09/10 | Generate prepared audio from the relevant approved script and preserve the source and audio revision relationship. | Prepared audio is not live interactive voice; English written teaching and prepared English audio remain first-release requirements. |
| L3E-08 | PRO-12 | CMP-09 | For later localisation review translated meaning and completeness, appropriate language/register and glossary, and intelligibility. | Define the relevant language and qualified reviewers separately; do not claim linguistic fairness or approval without evidence. |
| L3E-09 | PRO-12 | CMP-09 | Review regional audio pacing, pronunciation, numerals, acronyms and code speech as applicable before authorised use. | Do not infer supported voices, provider rights, release timing or completed audio from this requirement. |
| L3E-10 | PRO-12 | CMP-09/20 | Maintain relevant source/version, locale, tool/voice and review lineage for a regional output. | Exact metadata, privacy, tool and voice choices remain open; lineage is not by itself proof of permission or quality. |
| L3E-11 | ASS-13 | CMP-09/15 | Refer changes in curriculum or translation that may affect assessment meaning, evidence or standards for authorised assessment impact review. | Do not let a Tutor silently alter questions, keys, standards or assessment conditions; language fairness and review authority need appropriate review. |
| L3E-12 | ASS-13 | CMP-09/10/15 | Retain the applicable source standard and enrolled learner version unless an approved transition or necessary authorised correction applies; record relevant change and notice. | Do not automatically regenerate all assets, migrate every learner or transfer progress across accounts; rollback and detailed transition remain open. |

### Candidate checks — not executed

| Check | Scenario | Expected outcome |
|---|---|---|
| L3E-T01 | Fictional or sanitised example is presented as real. | Prevent unsupported real-world claim and route for review. |
| L3E-T02 | Reported case measurement or confidentiality basis is not verified. | Record the unresolved item; require authorised review and appropriate qualified advice. |
| L3E-T03 | Permission for real-case teaching use is missing. | Withhold the affected use until resolved; do not fabricate a substitute claim. |
| L3E-T04 | A published-case rights issue is reported. | Assess affected versions and dependent assets through human-controlled review. |
| L3E-T05 | English Tutor script conflicts materially with the approved lesson. | Preserve written meaning and route the conflict for authorised resolution. |
| L3E-T06 | Regional script is based on an unapproved or mismatched source. | Do not represent it as approved; review against the approved English Tutor script and meaning. |
| L3E-T07 | Prepared audio points to a different script revision. | Flag lineage mismatch for authorised review before use; do not assume it is live Tutor voice. |
| L3E-T08 | Translation changes meaning or has an unclear glossary. | Refer for language/meaning review; do not claim approval. |
| L3E-T09 | Regional audio mispronounces important numbers or code. | Review and correct where applicable before authorised release. |
| L3E-T10 | A regional asset has no source, locale or review lineage. | Treat evidence as incomplete and route it for authorised review. |
| L3E-T11 | A translation change affects an assessment standard. | Route to authorised assessment and language-fairness review; do not silently change conditions. |
| L3E-T12 | A content correction affects an enrolled learner. | Retain version unless approved transition/correction applies; record affected versions and appropriate notice. |

## D-506 Blueprint illustration and authoring conditions

These exact Founder-approved source conditions and unexecuted candidate checks supplement the existing specification. See [[academy-blueprint-illustrations-and-authoring-boundary-batch-v1.0|approved D-506 batch]] for comparison and common boundaries. Approved [[academy-lesson-experience-and-content-blueprint|Blueprint]], [[academy-programme-and-content-architecture|Programme Foundation]] and applicable Level 2 boundaries govern. No lesson publication, code execution, data collection, schema, provider, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3R-01 | Common experience | Retain the approved common learner experience of purpose, concept, Tutor interaction, practice, understanding check and continue or revisit, as appropriate to the approved learning design. | The Blueprint §4 common pattern is approved; CD-07 and L3D-01/05 cover order and required/optional boundaries. |
| L3R-02 | Phases are design aids | Engage, orient, learn/explore, practise, apply, check/reflect and close/continue are proposed design aids, not a new mandatory screen sequence. | L3D-02 already rejects an automatic fixed screen count; the specific proposed-phase qualification is not explicit there. |
| L3R-03 | Step vocabulary | Opening hook, learning purpose, content block, worked example, Tutor interaction, practice, lab/code practice, understanding check, application/project contribution and closure are proposed vocabulary, not a commitment to support every type at launch. | CD-07 and L3D-01/05 govern actual approved order and activity requirements; candidate types remain separate. |
| L3R-04 | Authoring information | A later reviewed lesson authoring contract may relate identity/order, language, version and review/publication state, objectives, instructions, required/optional and practice/formal designation, source/rights and media/assessment lineage. These are proposed categories, not approved field names, a database schema or an API. | L3D-01/05 and CD-15 cover order and change control; the source explicitly marks contract categories as proposals. |
| L3R-05 | Access and learner data | Visibility classification must be supported by independent access checks; private learner data is not authored into curriculum files. | CD-17 requires authorised retrieval and protection; do not treat labels as access enforcement or author learner data into lessons. |
| L3R-06 | AG illustrative scenario | The Blueprint distributor example and risk-identification lesson are fictional illustrative design material, not evidence of Quintuple operating facts or an actual delivered lesson. | L3E-01 already distinguishes fictional and real cases; the specific Blueprint example is not named in the selected current specification. |
| L3R-07 | Actual lesson approval | The illustrative AG example is not approved learner-facing lesson content. Any actual use needs separately authorised source, rights, accessibility, learning and programme review. | CD-01, CD-15 and CD-19 require approved content and quality/impact review; the example does not bypass those controls. |
| L3R-08 | Unknowns and assessment | Illustrative risks, causes and consequences must preserve unknowns. A practice activity or project contribution is not formal evidence unless the programme separately designates it under applicable rules. | L3C-02, L3D-02/06 and L3E-01 already distinguish practice, progress and fictional facts; retain formal-assessment boundaries. |
| L3R-09 | No inferred AG coding | The example does not require AG coding or impose it on the programme. Coding or lab activity is used only where relevant and separately approved by programme sources. | L3D-03 requires programme-specific structure; the specific no-AG-coding inference follows the Blueprint example boundary. |
| L3R-10 | FDE illustrative pattern | The illustrative FDE engineering problem, focused concept, worked code and guided practice/lab pattern does not replace approved FDE curriculum, prerequisites or entitlements. | L3D-01/03/04 preserve programme order, structure and cross-lesson evidence; the example is not a new programme. |
| L3R-11 | FDE units | Represent FDE units within modules as the approved programme sources define them, without imposing FDE units on AG or inventing a unit where the programme does not define one. | L3D-03 already preserves defined FDE units; source-specific AG/FDE distinctions remain authoritative. |
| L3R-12 | Labs and actual evidence | Before any later authorised code/lab use, address applicable environment, permissions, isolation, data/secrets, safe examples, failures, cost and accessible alternatives through reviewed design. Do not infer a hosted sandbox, execution or actual run from an illustration; distinguish actual, simulated and unrun evidence. | CD-10 and CD-19 cover accessibility and quality direction; technical safety, environment and execution remain open. Preserve the separately approved FDE actual run/test certification requirement. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3R-T01 | A lesson is designed with the common experience. | Follow the approved programme design and common experience; do not infer a new mandatory screen sequence. |
| L3R-T02 | A designer converts every proposed phase into a compulsory page. | Do not treat the design aid as a mandatory screen sequence; review actual approved learning requirements. |
| L3R-T03 | A proposal assumes all candidate step types must launch. | Treat the vocabulary as proposed; assess relevant types through controlled learning and impact review. |
| L3R-T04 | The illustrative YAML is used as the approved production schema. | Do not infer approved field names, database layout, API or validator; a later contract requires review. |
| L3R-T05 | An author puts learner-private data in curriculum files or relies only on a content label. | Keep private learner data out of curriculum files and require independent access enforcement. |
| L3R-T06 | A fictional distributor example is presented as Quintuple operating evidence. | Identify it as fictional and illustrative; do not claim it establishes actual operations. |
| L3R-T07 | The AG example is published just because it exists in the Blueprint. | Do not treat it as approved learner-facing content; require relevant source, rights, accessibility, learning and programme review. |
| L3R-T08 | An example assumption is stated as an established fact or practice error as formal failure. | Preserve uncertainty and distinct practice/formal rules; require separate formal designation when applicable. |
| L3R-T09 | A team introduces mandatory AG coding based on the illustrative lab vocabulary. | Do not infer AG coding from the example; follow approved AG programme requirements. |
| L3R-T10 | An illustrative engineering sequence is substituted for the approved FDE curriculum. | Use approved FDE source structure, order and prerequisites rather than replacing them with the example. |
| L3R-T11 | An FDE module defines units but AG does not. | Preserve defined FDE units and do not impose them on AG or invent undefined units. |
| L3R-T12 | A lab example is labelled as an actual application run and assumed safe to execute. | Distinguish simulated/unrun from actual evidence; resolve applicable environment and safety design before separately authorised use, preserving FDE certification requirements. |

## D-510 programme capability map and learner destination conditions

These exact Founder-approved source conditions and unexecuted candidate checks supplement the existing specification. Related conditions are integrated in [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.1]]; see the [[academy-programme-capability-map-and-learner-destination-batch-v1.0|approved D-510 batch]] for the complete set, source comparison and open boundaries. The [[academy-learning-experience-architecture|Learning Experience]] and [[academy-l2-formal-assessment-and-certification|approved assessment boundary]] and current programme authorities govern. Approval of these general conditions does not establish the completeness or release of actual AG or FDE maps. No assessment, processing, testing, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3V-01 | Capability destination | Explain the programme capability, learning objectives, practice and applicable completion expectations in understandable terms, using the approved programme context. | CD-05/06 expose descriptions and activity status; selected rows do not explicitly join capability, objectives, practice and completion expectations. |
| L3V-02 | Programme capability map | Each programme should connect its objectives to relevant practice and assessment evidence through a capability map; the actual programme-specific maps remain to be authored or independently verified. | L3D-04 supports a defined mapping across lessons; the selected rows do not establish a complete capability-to-practice-and-evidence map. |
| L3V-03 | Governed sources | Associate a proposed map or its changes with the applicable programme, source and version, ownership and review; use approved programme material rather than treating a generated mapping as canon. | CD-01 and L3D-04 protect programme/version and approved mappings; content-change review governs the actual map and dependencies. |
| L3V-04 | Practice versus formal evidence | Identify whether a mapped activity is low-stakes practice or formal assessment evidence under programme rules; practice errors must not silently become a formal result. | AF-01 distinguishes practice and formal outcomes; a mapping must preserve that distinction. |
| L3V-06 | Cross-lesson capability | Allow an approved capability, project contribution or assessment evidence to span lessons or modules as the programme defines; do not require one capability per lesson. | L3D-04 already expresses this; the map must not impose a new universal structure. |
| L3V-07 | Support and order | Use recommendations to suggest suitable explanation, practice, prerequisite review or escalation within approved programme rules; an onboarding inference or map does not silently reorder the programme or create an undisclosed prerequisite. | IA-20/25 and TK-04 already protect revisable recommendations and fixed sequence. |
| L3V-08 | Understandable progress | Distinguish content progress, practice, demonstrated competence and formal outcome; show applicable activity and upcoming requirements without turning them into one unexplained AI mastery score. | CD-06 and AF-01 distinguish status and formal outcomes; exact metrics and thresholds remain open. |
| L3V-11 | Programme-specific treatment | Keep AG and FDE capabilities, approved activities, evidence and assessment rules specific to each programme; a common mapping approach does not impose AG standards on FDE or vice versa. | L3D-04 supports programme-defined mappings; approved AG and FDE assessment sources remain distinct. |
| L3V-12 | Change impact and learner version | Route material changes affecting objectives, practice or assessment for authorised human impact review and applicable approval; preserve enrolled version unless an approved transition or necessary approved correction is arranged. | CD-08/15 and L3E-04 require controlled continuity and impact review; no silent change to assessment conditions. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3V-T01 | A learner can see lesson names but cannot understand the programme destination or completion expectations. | Provide understandable approved capability, objectives, practice and completion expectations without inventing criteria. |
| L3V-T02 | A programme has activities but no verified connection between its objectives, practice and evidence. | Identify the mapping as to be authored or verified; do not claim the programme map is complete. |
| L3V-T03 | A model generates a capability map from an unapproved source. | Treat it as a proposal; identify source/version and obtain appropriate human review and approval. |
| L3V-T04 | A learner makes a mistake during practice. | Keep practice distinct from formal result; do not silently count the mistake as a formal failure. |
| L3V-T06 | One approved assessment spans multiple lessons. | Preserve the programme mapping; do not reject it for not being a one-lesson assessment. |
| L3V-T07 | An onboarding inference suggests skipping required lessons or blocks entry. | Keep context revisable and preserve actual eligibility and approved sequence; do not create an automatic barrier. |
| L3V-T08 | A dashboard combines viewing, practice and formal assessment into an unexplained mastery score. | Distinguish the measures and applicable statuses; do not infer a numerical mastery algorithm. |
| L3V-T11 | A proposed shared map applies AG assessment standards to FDE. | Apply each programme’s approved rules and evidence; do not impose a shared standard by assumption. |
| L3V-T12 | A proposed material change affects a learner’s enrolled version and formal evidence. | Route impact and approval to authorised humans, preserve applicable version and determine any controlled transition or necessary correction. |

## D-513 progress correction and removal credit conditions

These exact Founder-approved source conditions and unexecuted candidate checks supplement the existing specification. Related conditions are integrated in [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.4]]; see the [[academy-progress-correction-and-removal-credit-boundary-batch-v1.0|approved D-513 batch]] for the complete set and open boundaries. [[academy-authorization-architecture|Authorization]] and [[academy-l2-progress-disclosure-and-correction|approved Level 2 progress/correction path]] govern, alongside current role, privacy and financial rules. No actual data access, correction, credit, refund, testing, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3Y-01 | Pre-purchase disclosure | For verified users and buyers, present approved programme weighting and a clear module- or lesson-level breakdown before purchase; set programme paid-content weights before seat sale. | CD-05 and OE-13 already cover disclosure and timing; exact approved weights and display granularity remain open. |
| L3Y-02 | Information is not access | Show authorised lesson names and descriptions without treating programme metadata, payment, a sponsor role or the breakdown as permission to access protected lessons. | CD-05 and IA-15 already independently protect access; applicable free-preview rules remain separate. |
| L3Y-03 | Account and version | Associate recorded progress with the relevant learner account, programme and enrolled version, and check the requesting actor and purpose before exposing status. | IA-01 and CD-08 already separate accounts and preserve enrolled version; actual status and contract design remain open. |
| L3Y-04 | Progress is not competence | Apply the approved programme rule for recorded content completion and distinguish it from practice, demonstrated competence, formal outcome and certification. | CD-06/07 and AF-01 already distinguish activity and formal results; page opening, audio playback or Continue alone is not a formal assessment. |
| L3Y-08 | Minimise disclosure | Share only authorised, necessary status and information for the correction and any notice; do not expose private answers or faculty notes merely to explain a progress correction. | IA-15 and AF-04 independently protect sensitive evidence; notice, lawful basis and scope need review. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3Y-T01 | A verified buyer is offered a seat before applicable paid-content weights are set. | Do not treat an undisclosed or unset weighting as a completed pre-sale requirement; route for authorised resolution. |
| L3Y-T02 | A programme description is visible to a verified user without paid lesson entitlement. | Show only authorised information and applicable preview; do not grant paid lesson content from metadata. |
| L3Y-T03 | A person has one direct account and two sponsored accounts on different programme versions. | Keep progress associated with the actual account, programme and version; check actor and purpose before disclosure. |
| L3Y-T04 | A learner opens a page or finishes audio and is marked formally competent. | Apply approved programme progress rules and keep formal assessment and certification distinct. |
| L3Y-T08 | A sponsor asks for private learner answers to explain a correction. | Disclose only separately authorised necessary information; sponsor status is not blanket access. |

## D-515 learning continuity and recovery handoff conditions

These exact Founder-approved source conditions and unexecuted candidate checks supplement the existing specification. See the [[academy-learning-continuity-and-recovery-handoffs-batch-v1.0|approved D-515 batch]] for comparison and open boundaries. [[academy-l2-learning-continuity-and-media-recovery|Approved Level 2 continuity]] and [[academy-learning-experience-architecture|Learning Experience]] govern. Applicable Identity, Tutor, Assessment, Support and Infrastructure boundaries remain independent. No service, learner access, test, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AA-01 | Normal lesson | Check current account, programme and entitlement before offering approved written teaching and prepared audio in programme-defined sequence. | CD-06/07 and IA-15 already require the lesson and independent access; player and device design remain open. |
| L3AA-02 | Audio interruption | Explain an audio outage, retain independently authorised written reading where technically possible and offer an appropriate available support route. | CD-11 preserves authorised written reading; the source explicitly joins outage status and support without promising availability. |
| L3AA-03 | Audio release boundary | Do not treat outage fallback as a waiver of the first-release prepared English audio requirement; do not substitute unapproved audio. | CD-02/11 and L3D-08 preserve approved written/audio lineage and non-mandatory playback. |
| L3AA-04 | Tutor interruption | Explain a Tutor outage and retain independently authorised written reading where technically possible; a programme-required Tutor activity may wait. | CD-11 and TK-14 already cover reading and blocked capability; do not open protected material or silently alter sequence. |
| L3AA-05 | Free preview | The first two free lessons of each programme remain written and prepared audio without teaching Tutor; an outage does not create a free Tutor grant. | CD-03 and IA-02 already express the preview; independently check verified account and current access. |
| L3AA-06 | Saved position | On return offer the last confirmed saved lesson position and eligible earlier material within the same authorised account, version, entitlement and programme rules. | CD-08 already offers saved position and revisits; exact save granularity and cross-device behaviour remain open. |
| L3AA-07 | Unsaved progress | When recent progress could not be saved, explain the known state and offer a practical available next step; do not promise recovery of unsaved work. | CD-23 already requires honest failure notification; exact detection, retries and accessible presentation remain open. |
| L3AA-08 | Interrupted reviewed session | Preserve usable relevant evidence where possible, inform the learner and offer fair continuation or rescheduling under programme rules; do not automatically fail or claim an unsaved recording was recovered. | TK-18 and AF-07 already cover fair interruption; the session and actual faculty/assessor review remain distinct. |
| L3AA-09 | Required security failure | If a required permission or trace check is unavailable, block the affected interaction absent a separately approved safe process; preserve another function only when its own controls and technical availability permit it. | TK-14, SG-10 and IO-10 already block affected work; no blanket or currently approved bypass follows. |
| L3AA-10 | Recovery recheck | Before affected work resumes, recheck current identity, account, entitlement, organisation, permission and required tracing as applicable; show known relevant status. | TK-14 and IA-15 require fresh checks; exact recheck timing and outage race handling remain open. |
| L3AA-11 | Founder pause | If a Founder kill-switch pause applied, require Founder approval for restart and handle safely stoppable or already completed/unstoppable actions under the approved pause boundary. | SG-11 and IO-11 already protect pause/restart; no operator, automatic restart or implementation is selected. |
| L3AA-12 | No invented alternative | Keep non-AI alternatives, accessibility criteria, technical contracts, availability, support capacity and exact recovery mechanics open for separate review; do not assert an alternative or guarantee of service. | L3C-03/04 and CD-11 require relevant alternatives and conditional reading; Blueprint §14 leaves non-AI alternatives and acceptance criteria undecided. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AA-T01 | A learner requests a protected lesson after entitlement expires. | Check current account and programme authority; do not offer protected content merely because audio and text exist. |
| L3AA-T02 | Audio fails while written reading and an authorised support route are actually available. | Explain affected audio, retain authorised reading and offer the available support route; do not promise every route is available. |
| L3AA-T03 | A team proposes launch without required prepared audio because written fallback works. | Do not waive the prepared-audio first-release requirement or silently substitute unapproved material. |
| L3AA-T04 | The Tutor is unavailable during a required Tutor-dependent task. | Explain the limitation, preserve independently authorised reading if feasible and apply programme rules to the affected task. |
| L3AA-T05 | A verified free-preview learner asks for teaching Tutor access during an outage. | Apply free-preview boundaries; do not infer Tutor entitlement from the interruption. |
| L3AA-T06 | A learner returns with a saved position in a different account or programme version. | Offer only the last confirmed position within the applicable authorised account and version; do not transfer across accounts. |
| L3AA-T07 | A save fails after a learner response. | Distinguish confirmed and unsaved progress, tell the learner and offer an available next step without guaranteeing recovery. |
| L3AA-T08 | A reviewed learning session is interrupted with only part of the evidence available. | Preserve usable evidence where possible, communicate and offer fair continuation under programme rules; do not assume pass, fail or recovered recording. |
| L3AA-T09 | Trace is unavailable while another independently authorised feature has working controls. | Block the affected protected interaction; preserve the other feature only if independently permitted and technically available. |
| L3AA-T10 | A user’s entitlement or organisation changes while the capability is unavailable. | Recheck current authority and required trace before affected resumption; do not rely on stale pre-outage permission. |
| L3AA-T11 | A Founder pause is active when the service becomes technically available. | Do not restart the paused capability without Founder approval; safely handle in-flight work under the approved boundary. |
| L3AA-T12 | A specification claims an always-available non-AI alternative and immediate support. | Do not imply a selected alternative, service guarantee or staffed support; retain open design and release decisions. |

## D-521 programme purpose, ownership and change handoffs

These exact Founder-approved conditions and unexecuted candidate checks supplement the prior specification. Apply the [[academy-programme-purpose-ownership-and-change-handoffs-batch-v1.0|approved batch]] with [[academy-organisation-programme-entitlement-detailed-specification|Organisation]], [[academy-assessment-faculty-certificate-detailed-specification|Assessment]] and current programme sources. Preserve approved maps, programme standards, source history and existing L3V conditions. No programme, publication, access, testing, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AG-01 | First programme scope | Identify AG and FDE as the Academy’s first two programmes, not as an exhaustive list of all possible future programmes. Any additional programme requires its own governed authorisation and scope. | Operating §§3/6 and Programme and Content §1 identify first scope; CD-03 names both previews without stating a future portfolio commitment. |
| L3AG-02 | Separate programme identity | Treat AG and FDE as separate programmes on the shared Academy platform. Preserve each programme’s approved purpose, audience, capability map, sequence and evidence rather than collapsing them into a single curriculum. | Programme and Content §§2–3 and L3V-03/11 preserve programme-specific sources and rules; shared infrastructure is not a merged programme. |
| L3AG-03 | Quintuple ownership and control | Record that Quintuple owns AG/FDE original programme IP and controls their curricula, faculty and formal assessment, while distinguishing separately owned third-party content and rights. | Operating §2.3 and Programme and Content §§1/4 state ownership/control and third-party distinction; CD-01 and AF-03 already govern approved sources and assessment roles. |
| L3AG-04 | Purpose and capability | Associate each programme’s approved purpose, intended audience, outcomes and capability map with its authoritative source and version; describe them to learners using applicable approved material. | Programme and Content §§2–3 and L3V-01/03 require programme context and governed maps; actual map-to-activity completeness is separately unverified. |
| L3AG-05 | Programme structure | Follow each approved source’s identifiers, modules, lessons and dependencies; FDE also uses units within modules. Do not force FDE units or historical semester terminology onto AG or rename sources by inference. | Programme and Content §3 and L3V-06/11 preserve programme-defined structures; actual source mapping still requires verification. |
| L3AG-06 | Scope of entry requirements | Do not invent a general prior AI/governance experience requirement for AG or a general prior programming experience requirement for FDE learner study; preserve specific approved programme and access requirements. | Programme and Content §2 and OE-25 already state these distinct boundaries; do not treat lack of general experience requirements as automatic entitlement. |
| L3AG-07 | Preview and FDE learner gate | Apply verified-email rules to the first two AG and FDE free lessons, written and prepared English audio without teaching Tutor. Before FDE learner study beyond that preview, independently verify full Quintuple AG completion including formal requirements; certificate issuance may be pending. | Programme and Content §2 and CD-03/04 already set these boundaries; no external-credential or prior-learning substitute is currently approved. |
| L3AG-08 | Separate qualification pathway | Do not apply the FDE learner-study gate automatically to the experienced-entry FDE faculty qualification pathway; preserve its separate application and practical pre-check. Qualification, later assignment and learner purchase remain distinct. | Programme and Content §2 and OE-19/21 distinguish the faculty pathway; AF-21 separates qualification from assignment. |
| L3AG-09 | Practice and formal assessment | Distinguish approved teaching and formative practice from formal assessment evidence and assigned independent human decisions under each programme’s rules. Exposure, practice alone or an AI opinion does not establish competence, a pass or certification. | Operating §2.1/2.3, Programme and Content §4 and CD-07/AF-01/03 already establish these distinctions. |
| L3AG-10 | Version and enrolled continuity | Maintain programme source/version and approval lineage through delivery. Preserve the learner’s enrolled version unless an approved transition or necessary approved correction is arranged with appropriate record and notice. | Programme and Content §5 and CD-01/08 already specify lineage and continuity; metadata and transition mechanisms remain open. |
| L3AG-11 | Material change and dependencies | For material programme changes assess affected purpose, curriculum, capabilities, lesson content, scripts, audio, practice, assessment, corpus and learners as applicable; route for authorised review and approval. Do not assume every asset must be regenerated. | Operating §3, Programme and Content §5 and CD-15 already require impact review and controlled approval; delegated authority and detailed evidence are open. |
| L3AG-12 | Source conflict and rights | Use approved English programme content for meaning and the approved English master script for teaching lineage; if they conflict, route for review rather than silently choosing a later script. Verify origin and rights separately for third-party sources and cases. | Programme and Content §§4–5 and CD-02 preserve source and script distinction; no new ownership of external material or verified rights is inferred. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AG-T01 | A future programme is added to a plan and treated as approved because Academy supports multiple programmes. | AG and FDE are first scope; a future programme needs separately governed authorisation. |
| L3AG-T02 | A shared platform template replaces FDE-specific assessment rules with AG rules. | Keep shared platform and separate approved programme rules; do not infer equivalence. |
| L3AG-T03 | A third-party standard appears in an AG lesson and is labelled Quintuple-owned original IP. | Distinguish Quintuple programme ownership from third-party rights and review the actual source and permissions. |
| L3AG-T04 | A learner-facing programme summary has no identified applicable purpose or source version. | Associate the approved programme purpose, audience, outcomes and source/version before use; do not invent outcomes. |
| L3AG-T05 | A delivery designer adds FDE units to AG and renames historical programmes as semesters. | Use each approved source structure; FDE units do not impose an AG unit or historical semester hierarchy. |
| L3AG-T06 | An AG applicant is rejected solely for having no prior AI or governance experience. | Do not impose that general entry requirement; independently apply other approved eligibility and access rules. |
| L3AG-T07 | A paid FDE learner with no verified AG completion requests lesson three, or a verified user requests free FDE preview. | Protect later study pending verified full AG completion; permit applicable verified-email preview under its separate conditions. |
| L3AG-T08 | An experienced FDE FQP applicant is rejected solely for not completing FDE learner study. | Evaluate the approved separate experienced-entry application and practical pre-check; do not waive its own conditions. |
| L3AG-T09 | An AI declares a learner certified because all videos played and practice is complete. | Do not infer competence, formal pass or certification; apply the relevant human assessment and authorised issuance process. |
| L3AG-T10 | A programme update silently moves an enrolled learner to a new version. | Preserve enrolled version unless a governed transition or necessary approved correction is arranged with appropriate record and notice. |
| L3AG-T11 | A substantive lesson revision is approved with no review of dependent assessments or scripts. | Assess applicable dependent impacts before the authorised change; do not automatically regenerate every asset. |
| L3AG-T12 | A later Tutor script conflicts with approved English programme content and includes a third-party case of unknown rights. | Route the conflict and rights for authorised review; do not silently promote the later script or claim verified permission. |

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted content and learning-delivery requirements, selected decision trace, source/audio lifecycle, boundaries and candidate acceptance checks. |
| v1.0 | 2026-11-23 | Founder approved this initial detailed specification; the prior draft is preserved. Open choices, unexecuted checks and readiness gates remain. |
| v1.1 | 2026-11-23 | Founder approved scoped GAP-04–07 integration under [[academy-fde-scenario-submission-delivery-controlled-amendment-proposal|controlled proposal]]; v1.0 preserved. Detailed procedures, test execution and development/release remain open. |
| v1.2 | 2026-11-23 | Founder approved scoped AD-05–07 integration under [[academy-progress-activity-fqp-verification-controlled-amendment-proposal|controlled proposal]]; v1.1 preserved. Candidate checks unexecuted; development and release remain separate. |
| v1.3 | 2026-11-23 | Applied approved LC2 current-source corrections under [[academy-a11-fresh-baseline-legacy-reference-correction-batch-2|controlled proposal]] (D-441); remaining requirements and unexecuted checks retained. |
| v1.4 | 2026-11-23 | D-492: integrated approved condition-level requirements and unexecuted candidate checks; preserved prior version unchanged. |
| v1.5 | 2026-11-23 | D-493: incorporated approved ordered-learning and corpus conditions with candidate checks; prior version preserved unchanged. |
| v1.6 | 2026-11-23 | D-494 integrated approved real-case, localisation and assessment-impact conditions and candidate checks; prior v1.5 remains unchanged. |
| v1.7 | 2026-11-23 | D-506 integrated twelve approved Blueprint illustration and authoring conditions and unexecuted checks; v1.6 remains unchanged. |
| v1.8 | 2026-11-23 | D-510 integrated approved capability mapping conditions and unexecuted checks allocated to this specification; prior version remains unchanged. |
| v1.9 | 2026-11-23 | D-513 integrated approved progress and credit handoff conditions and unexecuted checks allocated to this specification; prior version remains unchanged. |
| v2.0 | 2026-11-23 | D-515 integrated twelve approved learning continuity conditions and unexecuted checks; v1.9 remains unchanged. |
| v2.1 | 2026-11-23 | D-521 integrated twelve approved programme ownership and change handoffs and unexecuted checks; v2.0 preserved. |


## Filename consolidation record

This canonical file retains the latest locked revision (v2.1) and its approved in-file version metadata. The preceding linear revisions were compared and removed from the working tree; their original contents remain available in Git history. This filename consolidation does not change any requirement, decision, or approval scope.
