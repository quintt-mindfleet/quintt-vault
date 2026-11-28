---
title: "Academy — A12 Assessment, Voice and Contract ADR Review"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-a12-decision-and-adr-registry-v1.0]]", "[[academy-system-and-component-architecture-v1.0]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.8]]", "[[academy-content-learning-delivery-detailed-specification-v1.2]]", "[[academy-identity-corpus-amendment-application-readiness-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a12-assessment-voice-and-contract-adr-review-v0.1.md"
tags: [academy, a12, assessment, audio, contracts, adr, draft]
---

# Academy — A12 Assessment, Voice and Contract ADR Review

> **Selected-clause review for Founder consideration; no source amended.** This extends the [[academy-a12-decision-and-adr-registry-v1.0|approved initial A12 registry]] beyond its P001–P004/Data/RLS starting selection. It examines P005–P010 including both available P008 and P009 versions. It does not establish complete authority history, validate commercial/provider claims, choose technology, change approved curriculum or determine build readiness.


> **D-435 correction:** [[academy-fresh-build-legacy-applicability-decision-v1.0|Old Academy legacy is void by default for the fresh build]]. This document is retained as historical authoring evidence; any statement below treating legacy-only constraints or amendments as necessary must be read subject to D-435. Approved fresh-baseline requirements remain applicable.

## 1. Founder summary

Older records contain useful assessment integrity, contract and audio ideas, but also refer to a **capstone/viva**, mandatory recorded names, interactive voice schedules, languages and hardware that do not automatically match the present Academy direction. Prepared lesson audio is **not** the same thing as a live interactive voice tutor. Preserve useful teaching, privacy and independent assessment safeguards without assuming every old detail is a current requirement or automatically cancelled. Recommend resolving the specific clauses in controlled batches and recording the original versions; never silently rewrite the sources.

## 2. Selected inherited source assessment

| ID | Historical evidence | Current boundary and disposition recommended | Next authoring action; no implementation |
|---|---|---|---|
| AV-01 | [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0|P005]] Status says accepted, Founder-ruled; Decision 1–4 specifies 95% MCQ progression, individual governance capstone and recorded viva for certification with AI-use disclosure and published rubric. | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment v1.8]] AF-02–09 retains disclosure, protected evidence, fair treatment and independent human decisions. Current FDE assessment uses an asynchronous AI Professional Review, at least one actual run/test and no mandatory live demo; the Founder rejected legacy capstone/viva. Do not assume the old numerical mastery rule applies to every present programme or silently erase it. | Trace exact AG and FDE assessment authorities and P005 provisions separately, including any numerical gates, then propose specific controlled changes with impact on substantive teaching and learner fairness. No assessment is executed. |
| AV-02 | P005 Decision 5 rejects default proctoring but gives thresholds to reopen it; its named regulatory/market context is historical. | Human review, proportionate evidence, misconduct review and learner opportunity to respond remain required under current assessment requirements. Neither a monitoring exception nor a legal/regulatory conclusion follows from this old statement. | Review each threshold and applicable programme obligations with qualified human/legal review before a conflicting rule is finalised. No proctoring capability is selected. |
| AV-03 | [[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0|P006]] Status says accepted; AP6.1–6.4 mandates an OpenAPI 3.1 single YAML for HTTP shape, generation, UI and CI conformance, tied to P004's five repos. | [[academy-cross-system-service-contracts-v1.1|Logical contracts]] describe permitted actions, not deployed HTTP endpoints. P006 cannot be automatically dismissed because A11 uses logical groups; nor does the ADR itself approve repos, API implementation or build. | Verify provenance and dependencies with P004 and current scope. Preserve contract consistency and no unauthorised API exposure; propose exact controlled changes if a later design conflicts. |
| AV-04 | [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0|P007]] frontmatter locked; Decision names Indic-Speak, self-hosted GPU and asserts model licence, languages and quality. It describes interactive Tutor voice output. | The Founder selected Edge-TTS.com for **prepared lesson audio**, with operator, licence, terms and processing location unverified. That selection does not prove P007's claims, select an interactive-voice provider or authorise audio generation. | Separate interactive voice and prepared-audio scope; confirm source authority and actual independently reviewed terms, location and use case before any incompatible technical decision. Do not present historical model licence or language claims as verified. |
| AV-05 | [[Academy-Platform-ADR-P008-Scheduled-Cohort-Voice-Tutor-v1.0|P008 v1.0]] Decision describes two daily interactive-voice sessions; [[Academy-Platform-ADR-P008-Scheduled-Premium-Mentor-v1.1|P008 v1.1]] describes a two-hour interactive premium mentor and says all students free. | The current first two free AG/FDE lessons exclude teaching Tutor; paid entitled learners have planned unlimited Tutor. Neither old voice schedule establishes an approved first-release interactive voice feature, pricing, or a limit on authorised text Tutor. | Confirm the versions' relationship, source authority and precise feature/entitlement scope. Maintain existing free-preview and Tutor rules; a future voice proposal requires its own approval. |
| AV-06 | P008 v1.1 Decision specifies name confirmation during the interactive voice window, English mandatory and one optional regional language, stored for lessons. | Current [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] and [[academy-ai-teaching-knowledge-detailed-specification-v1.4|Teaching requirements]] limit personalisation and require learner control. This historical mandatory name-audio process is not demonstrated as necessary or authorised for the current product. | Assess purpose, necessity, consent/basis, storage and learner controls before deciding this clause; do not require recording or imply a new personal-data grant. |
| AV-07 | [[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.0|P009 v1.0]] specifies a g5.xlarge pilot and seven-hour schedule; [[Academy-Platform-ADR-P009-GPU-Sizing-and-Scaling-v1.1|P009 v1.1]] states it updates the schedule to two hours and names g5.4xlarge with historical cost estimates. | These are historical interactive-voice sizing claims, not live resource evidence, current pricing, capacity results or a production choice. AWS credits do not justify a selection alone. | Verify version relationship and authority, then reassess only if interactive voice is separately selected. Keep infrastructure, GPU and cost decisions open. No resource inspection or creation occurred. |
| AV-08 | [[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0|P010]] Decision calls for pre-generated teaching-script audio, segmented branches and S3, and also makes recorded learner names mandatory and names three Phase-1 languages. | Approved [[academy-content-learning-delivery-detailed-specification-v1.2|Content requirements]] CD-01–03, CD-09 and CD-12–24 support English authoritative text, separately approved scripts, prepared audio, version/asset controls and release QC. S3 is intended; additional languages, mandatory name capture and interactive voice are not automatically approved. | Preserve approved existing scripts/branch cues, no overwrite and version lineage. Trace P010's clauses to current content/audio source authorities and propose exact changes where necessary; legal/provider terms and audio QC remain separately unverified. |

The two available P008 and P009 files contain v1.0 and v1.1 labels, and v1.1 bodies describe changes from earlier schedules; these observations do **not** on their own establish complete supersession or which clauses retain authority. Record the original source and any later specific rulings; archive location is not itself revocation.

## 3. Coordinated next work

1. Trace the exact P005 assessment clauses and approved AG/FDE programme sources; propose a bounded amendment that preserves substantive teaching and the independent human formal decision without reinstating rejected legacy assessment formats.
2. Trace P007–P010 interactive-voice and prepared-audio clauses separately, including name recording, language commitments, hours, GPU and cost. Do not generate audio, choose a GPU/provider or treat legacy marketing estimates as evidence.
3. Review P006 alongside P004 and the logical contracts; keep API technology and repository decisions open where conflicts need authority resolution. All proposals remain authoring, not development.
4. Add approved dispositions to A12 through its controlled version process once reviewed. Any claimed source amendment needs its own proper approval/co-authoring, exact scope and archived predecessor. No recommendation here changes a locked document.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Reviewed selected P005–P010 assessment, contract, interactive voice and prepared audio clauses, including available P008/P009 versions. |
| v0.1 | 2026-11-23 | Added D-435 applicability correction; historical content retained for trace. |
