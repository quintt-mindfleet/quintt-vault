---
title: "Academy — A11 Content, Audio and Lumi — Selected Exception Trace"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-content-audio-lumi-exception-trace-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-content-learning-delivery-detailed-specification-v1.2]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.5]]", "[[academy-cross-system-service-contracts-v1.1]]", "[[academy-a11-fresh-baseline-journey-and-boundary-review-v1.0]]", "[[academy-fresh-build-legacy-applicability-decision-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-content-audio-lumi-exception-trace-v1.0.md"
tags: [academy, a11, fresh-build, source-trace, locked]
---

# Academy — A11 Content, Audio and Lumi — Selected Exception Trace

> **Founder-approved selected current-source authoring review (D-441); not an amendment or evidence of operation.** References identify existing approved logical requirements, not implemented controls. Scenarios are candidate checks, **not executed tests**. This is not an exhaustive source audit or independent legal, privacy or security review. D-435 treats old Academy legacy as historical by default; applicable non-legacy canon and approved fresh requirements remain. Build, live use and release require separate authority.

## Selected source and scope

JF-04 is traced through [[academy-content-learning-delivery-detailed-specification-v1.2|Content v1.2]] (CD), [[academy-ai-teaching-knowledge-detailed-specification-v1.5|AI Teaching v1.5]] (TK) and [[academy-cross-system-service-contracts-v1.1|Service Contracts v1.1]] (SC). These are logical source requirements, not current files in S3 or evidence of an audio provider's terms.

| ID / selected exception | Source-backed boundary | Draft synthetic check / authoring follow-up |
|---|---|---|
| CLR-01 — source and publication | CD-01/02/12–15/19 and SC-07 separate approved English written meaning, approved Tutor script, audio QC, human approval and release. | An unapproved script or replacement render is not publishable merely because it exists; trace source/version/QC and preserved predecessor. Team generates/QCs, Founder uploads approved output later under separate authority. |
| CLR-02 — restricted retrieval | CD-17, TK-01–03/13, SC-07/T08: verify actor, purpose, user, programme and task independently; protect keys, unpublished material and unrelated organisation records; retrieved text cannot override policy. | A retrieved passage requests an assessment key: refuse unauthorised access and do not treat its instruction as a permission. Define provenance, source version and non-PostgreSQL enforcement. |
| CLR-03 — optional memory | TK-06/07/22/23: relevant optional preferences are scoped, inspectable/correctable/removable, not automatically transferred to another account or persona; current information can supersede stale memory. | Learner corrects a remembered preference and disables optional personalisation: do not delete separately governed progress or assessment, and do not use stale preference as authority. Define lawful retention and correction handling. |
| CLR-04 — outage and checks | CD-11, TK-14: if audio or Lumi unavailable, explain and preserve independently authorised reading where technically possible; failure of required permission or trace blocks the affected interaction. | Audio failure does not create Tutor access; policy/trace outage must not be bypassed. Define honest saved-state and recovery communication. |
| CLR-05 — provider and privacy | CD-18, TK-12/15: assess selected audio direction's actual operator, terms, rights and processing; independently assess each model/fallback and location, and prohibit learner-data provider training without explicit approval. | Provider claims do not prove terms or India processing; no learner data in pre-generation. Select and assess provider only with separate evidence/authority. |

**Finding:** The selected source controls cover the directions; release manifest, content-level rights, provider evidence and actual tests remain open. CD-17/18 contain stale legacy-reference follow-ups, proposed for precise correction separately; their safeguards remain.

## Next action

Trace remaining current-source clauses and cross-system exceptions; propose controlled changes only when required. Do not infer final A11 closure or A12, implementation or release approval from this selected review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted a selected fresh-baseline exception trace with candidate scenarios and open authoring dependencies. |
| v1.0 | 2026-11-23 | Founder approved this selected review at its stated scope (D-441); unresolved work and unexecuted checks remain. |
