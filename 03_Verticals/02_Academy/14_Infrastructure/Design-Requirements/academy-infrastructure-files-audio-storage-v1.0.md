---
title: "Academy — Files and prepared-audio storage"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-infrastructure-files-audio-storage-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-files-audio-storage-v1.0.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Files and prepared-audio storage

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-component-spec-content-experience-v1.0]]; [[academy-infrastructure-operations-detailed-specification-v1.1]] IO-03/05; [[academy-audio-source-manifest-batch-v1.0]].

## Data and action boundaries

S3 is intended for files/audio; no bucket, region, access mechanism or service account is selected. Classify written material, prepared audio, private assessments and evidence separately. Store object references and source/script/audio revision lineage without treating an object key or metadata as permission. For each download or delegated access, validate current actor, account, programme/version, lesson/entitlement, purpose and any independent assessment restrictions at the file boundary. Protect unpublished plans/prices and protected assessment material separately.

Audio generation/QC precedes Founder upload of approved `Audio/` assets. Use approved short names, avoid overwrite and preserve versions; storage design must prevent accidental replacement and track actual approval/QC separately. During audio or Tutor outage, allow independently authorised written reading where technically possible; audio is required for learner release. Object expiry/revocation, signed access lifetime, caching, encryption, versioning and retrieval routing remain to be designed and reviewed.

**Candidate checks:** authorised metadata but denied object, cross-account URL reuse, expired entitlement, old link after revocation, duplicate audio key, orphaned file and restored older version. No audio generated or upload performed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
