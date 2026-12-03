---
title: "Academy Team Operations — Start Here"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-12-03
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[quintuple-company-vision-statement-v1.0]]"
  - "[[quintuple-brand-hierarchy-and-product-relationships-v0.1]]"
  - "[[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0]]"
  - "[[academy-product-definition-and-vision-v0.2]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.8]]"
  - "[[academy-tutor-scripts-index-v0.1]]"
  - "[[ag-english-voice-script-blueprint-v0.1]]"
  - "[[ag-edge-tts-voice-research-and-validation-v0.1]]"
  - "[[academy-audio-filename-dictionary-v0.3]]"
  - "[[academy-audio-source-lineage-checklist-v1.0]]"
  - "[[academy-audio-source-manifest-batch-v1.0]]"
  - "[[academy-voice-and-translation-operations-guide-v0.1]]"
  - "[[academy-regional-pronunciation-test-workflow-v0.1]]"
  - "[[academy-task-and-handoff-template-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/15_Team-Operations/START-HERE.md"
tags: [academy, team-operations, onboarding, voice, translation, draft]
---

# Academy Team Operations — Start Here

This is the entry point for the Academy team workspace on the `team/academy-operations` branch. It helps an authorised team member use Arena as a guided assistant for learning and for Academy voice, translation and quality-check work.

It is **not** a product-development workspace, a deployment console, a learner-release authority or a grant of access. The linked sources remain authoritative within their stated scopes.

## 1. What this workspace is for

Use it to:

- understand how Quintuple, QUINT, MindFleet and Quintuple Academy relate;
- find the current Academy product, brand and script sources;
- prepare a source-linked draft spoken payload from an approved English master, without treating it as production approval;
- prepare a regional-language script for fluent human review;
- run and record a listening or quality check;
- prepare a task handoff without changing approved source material.

Do not use it to build or deploy the platform, change infrastructure or databases, generate or upload production audio, release learner content or make commercial commitments.

## 2. First reading path

Read these in order. Stop when you have enough for the task; you do not need the whole vault.

1. [[quintuple-company-vision-statement-v1.0|Quintuple company vision]] — the company's purpose and ambition. Locked.
2. [[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|QUINT and MindFleet hierarchy decision]] — the controlled D-554 decision on the technology name and product relationships. Locked.
3. [[quintuple-brand-hierarchy-and-product-relationships-v0.1|Brand hierarchy and product relationships]] — a draft working view. Use it for context, not as a later authority than D-554.
4. [[academy-product-definition-and-vision-v0.2|Academy product definition and vision]] — what Academy is and is not. Locked.
5. [[academy-product-scope-and-first-release-boundary-v0.8|Academy scope and first-release boundary]] — what is in scope for the first release. Locked.
6. [[academy-tutor-scripts-index-v0.1|Academy tutor scripts index]] — the approved English script inventory and the current audio restrictions. Locked.
7. [[ag-english-voice-script-blueprint-v0.1|AG English voice script blueprint]] and [[ag-edge-tts-voice-research-and-validation-v0.1|Edge-TTS research and validation plan]] — the copy-and-paste contract, candidate voices and unresolved provider gates. Both locked.
8. [[academy-audio-filename-dictionary-v0.3|Audio filename dictionary]] — planned object paths and revision rules, not proof of audio. Locked.
9. [[academy-audio-source-lineage-checklist-v1.0|Audio source and lineage checklist]] and [[academy-audio-source-manifest-batch-v1.0|Audio source manifest batch]] — source/version traceability and the 918 planned keys. Both locked.
10. [[academy-voice-and-translation-operations-guide-v0.1|Voice and translation operations guide]] — the working procedure.
11. [[academy-regional-pronunciation-test-workflow-v0.1|Regional pronunciation test workflow]] — the finite test set and record for Tamil, Hindi, Telugu, Malayalam and Kannada.
12. [[academy-task-and-handoff-template-v0.1|Task and handoff template]] — use this for every real task.

## 3. How to work with Arena

Open this folder in Arena and start a session with an explicit instruction:

> Read `AGENTS.md` and `START-HERE.md` in `03_Verticals/02_Academy/15_Team-Operations/`. Confirm the current Git branch is `team/academy-operations`. Then help me with the task below. Use the Academy sources named in `START-HERE.md` and follow relevant links within `03_Verticals/02_Academy/`, including individual approved English master scripts. Do not use unrelated vault material. Do not open or merge a pull request, do not push to `main`, and do not generate or upload audio.

Then state the task, the programme and lesson, the language, the source version if known, and what decision you need.

Ask for explanations such as:

- "Explain the difference between Quintuple, QUINT, MindFleet and Academy, using the approved sources."
- "Find the current English master for AG Module 1 Lesson 1 and tell me its status and version."
- "Help me extract only the spoken payload for Segment 03, without headings or internal notes."
- "Check this proposed audio filename against the dictionary."
- "Prepare a Tamil translation draft for human review, preserving the approved terms."
- "Turn my listening notes into a QC record using the handoff template."
- "Tell me what is still unapproved before this can go to the Founder."

Arena should answer from the named sources, show the source link, distinguish approved from draft, and stop when a decision belongs to the Founder.

## 4. What Arena must not do

- Do not open, merge or close a pull request; do not push to `main`; do not change branch protections or repository settings.
- Do not commit or push unless the Founder explicitly asks for that exact action.
- Do not write product code, choose architecture, deploy, provision infrastructure, change a database or use credentials.
- Do not generate audio, run a batch voice job, translate a full lesson, upload to Google Drive or S3, or create cloud folders without separate written authority. The proposed shared Google Drive handoff is not yet approved; do not create it or upload to it.
- Do not ask for or expose secrets, credentials, learner personal data or Closed IP.
- Do not edit a locked English master or silently "fix" approved wording.
- Do not claim that a voice, translation, file or provider is approved when it is not.

## 5. Current status and gates

| Area | Current position |
|---|---|
| English master scripts | 25 AG, eight AG FQP, 36 FDE and eight FDE FQP scripts are Founder-approved as text. The index treats them as approved written masters, not audio. |
| Audio generation | Not authorised by the locked voice sources. Do not generate production audio from this workspace. |
| Voice provider | Edge-TTS.com is the Founder's candidate. Its operator, commercial rights, terms, retention, security and processing location remain unverified. |
| Voice choice | `English – India – NeerjaExpressive` is first preference and `English – India – Neerja` second. This is a candidate direction pending controlled listening and approval. |
| Draft payload | The team may prepare a source-linked draft spoken payload from an approved English master. It is preparation for review, not production approval, provider use, audio generation, upload or learner release. |
| Translations | English is the master. Each regional language needs a separate script and fluent human review of meaning and pronunciation. Use the finite [[academy-regional-pronunciation-test-workflow-v0.1|regional pronunciation test workflow]] for names, acronyms, technical terms, numbers and code-mixed speech. |
| Filenames and paths | Dictionary v0.3 defines planned object keys. A key is not evidence that audio exists, was uploaded or was approved. |
| Learner release | Separate decision. No learner release follows from script, filename or workspace access. |
| Drive handoff | A shared Google Drive location for reviewed audio is the team's proposal only. No folder has been created and no upload may occur. The Founder must confirm owner, destination, permissions, access list, retention, naming and upload authority before use. |
| S3 / production upload | Separate from any Drive handoff. No bucket access or upload authority is recorded here. A Drive handoff is not an S3 upload and authorises neither. |

## 6. Watch-outs and unresolved conflicts

These are recorded so the team does not repeat an older claim as current fact:

1. **Legacy batch package conflict.** `quintuple_academy_tts_batch/README.md` and `quintuple_academy_tts_batch/manifests/MASTER-AUDIO-NAMING-DICTIONARY.md` describe an older "approved batch" lane with different named voices, an S3 bucket/ARN, a Supabase table and production claims. Current locked Academy sources say provider, rights, processing location, audio generation and learner release remain unverified or unauthorised; dictionary v0.3 says the eventual bucket and URL are still to be determined. Treat the legacy package as historical engineering notes, not current authority.
2. **Brand hierarchy.** D-554 is locked. The broader brand hierarchy document is draft. Do not present the draft as a later decision than D-554.
3. **Academy positioning.** "AI-native learning infrastructure" and similar phrases are candidate descriptions, not a final category or marketing claim.
4. **Provider claims.** A website's "free commercial use" statement is not a full rights, terms, data-processing or security clearance.
5. **File existence.** Planned audio keys, manifest counts and filenames do not prove generated or approved audio.

If a task depends on one of these, record the conflict in the handoff and ask the Founder.

## 7. Approval and escalation

- **Founder:** final decision on brand, product, provider, production, upload, release, access and any change to locked content.
- **Academy team member:** prepares sources, drafts, payloads, listening notes and handoffs within this workspace.
- **Fluent language reviewer:** reviews meaning, pronunciation and cultural suitability for a regional language.
- **Arena:** explains, finds, drafts and checks within the boundaries above. It does not approve.

Escalate rather than guess when the source, version, language reviewer, filename, voice, provider or approval is unclear.

## 8. GitHub access and Arena branch selection

Viewing and saving are different permissions.

| Action | What is needed | What it does not mean |
|---|---|---|
| View / read | A GitHub account with read access to the private repository, and an Arena GitHub connection that can resolve the repository and branch. | It does not grant write, commit, push, pull request, merge, repository settings or external upload. |
| Save / push | Write access to the repository or the relevant branch, an Arena connection permitted to commit and push, and branch rules that allow the update. | It does not grant `main`, pull request or merge rights, provider approval, Google Drive/S3 upload or learner release. |

Repository-side facts:

- Repository: `quintt-mindfleet/quintt-vault`
- Branch: `team/academy-operations`
- Workspace entry: `03_Verticals/02_Academy/15_Team-Operations/START-HERE.md`

The SPOC's Arena account may need both repository access and an authorised Arena GitHub connection. **Do not promise that the SPOC's Arena account can select this existing branch until that has been tested.** Arena's account and workspace labels may differ. In Arena, connect the account, select the repository and branch, open the workspace entry file, and verify the selected repository and branch before starting work.

If the branch is not visible, the account lacks access or the repository connection is not authorised. If read-only access is available but save/push is not, the team can view and draft in the session but cannot save changes to the branch; use the task template and ask the Founder or an authorised committer to handle the save. Do not request a personal access token in chat, share credentials, create a new repository or change GitHub settings.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-12-03 | Created the Academy team-operations entry point and reading path; recorded current voice, translation, provider, filename and approval gates; flagged the legacy batch README conflict and related source uncertainties. |
| v0.1 | 2026-12-03 | Clarified Academy link scope and draft-payload status; added the regional pronunciation workflow; separated the proposed Google Drive handoff from later S3 production upload; distinguished view/read from save/push GitHub access and recorded that Arena branch selection remains untested. |
