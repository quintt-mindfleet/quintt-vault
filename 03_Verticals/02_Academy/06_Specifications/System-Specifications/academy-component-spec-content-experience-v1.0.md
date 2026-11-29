---
title: "Academy — Component specification — content, audio, progress and experience (CMP-09/10/26)"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-component-spec-content-experience-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-content-learning-delivery-detailed-specification-v1.3]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-component-spec-content-experience-v1.0.md"
tags: [academy, developer-requirements, component-specification, locked]
---

# Component specification — content, audio, progress and experience (CMP-09/10/26)

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Operations and obligations

| Operation | Required inputs and independently checked outcome | Failure and unresolved detail |
|---|---|---|
| Manage lineage | Approved English lesson version → approved tutor script → distinct prepared-audio revision and QC/approval facts. Written English is authoritative; preserve prior versions and prevent overwrite. | No provider rights, recording, S3 upload or audio existence is assumed. CD-01/12–19; LD-07. |
| Present learning | Authenticated account, programme/version, requested lesson and content type, current entitlement and applicable prerequisites. Return only permitted written/audio material; metadata is not access. | First two AG/FDE lessons follow verified-email free rules with text/prepared audio and no teaching Tutor. FDE beyond preview requires verified full AG completion and entitlement. CD-03/04; SC-06/07. |
| Save progress | Record authorised account, programme/version, relevant activity and approved correction provenance. Preserve same-account/version preview progress after purchase. | Do not merge accounts or copy history to another organisation; exact save frequency, offline/partial result and correction interface remain open. OE-11/20; LD-08. |
| Present status | Serve learner, organisation, faculty and Founder only independently authorised scope and honest available states; provide accessible next action and route where applicable. | No blanket sponsor access to raw answers, chats or private notes. Delivery/accessibility design and human capacity are open. CMP-26; CD-05/06/10. |

**Outages:** if audio or Tutor is unavailable, explain the limitation and permit independently authorised written reading where technically possible; prepared audio remains required for learner release. Failure of a required permission check blocks affected access; do not claim playback or saving succeeded when unknown.

## Candidate checks — not executed

1. Replace audio with a new revision → preserve old audio and link the distinct script/source version; do not silently overwrite (SC-T08).
2. Learner buys after free lesson → preserve authorised progress in same account/version, not in a different sponsored account (OE-T11).
3. Unauthorised person can see permitted catalogue metadata → protected lesson content remains inaccessible without its own check (CD-T05).


## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
