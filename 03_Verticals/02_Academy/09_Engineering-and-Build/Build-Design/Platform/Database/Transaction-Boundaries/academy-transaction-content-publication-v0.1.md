---
title: "Academy Logical Transaction Boundary — Content publication and withdrawal propagation"
version: "0.1"
status: draft
---

# Content publication and withdrawal propagation

**Scope:** selected logical design for DT-09, DT-10, DT-12; sources [[academy-walkthrough-withdrawn-source-v0.1]]; [[academy-build-data-content-learning-integrity-v0.1]] and [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]]. Controlled requirements prevail. This is not a physical schema, approved isolation strategy or executable instruction.

**Operation and authority:** approved humans review and publish or correct the relevant content version. Learner and persona access requires current programme/task authority; the vault itself is not automatically the production knowledge base.

**Logical invariant:** an unapproved draft or withdrawn source is not treated as current published material. Source, approval, version and asset lineage remain attributable. A semantic index match or protected file link is not authority.

**Proposed local commit boundary:** a publication or withdrawal decision should coherently record source/version, authorised decision, effective state and an intent to update dependent representations. Database state and remote file/index effects are separate; do not claim an atomic cross-service withdrawal. Retrieval must verify current applicable source/version and authority independently while propagation is incomplete.

**Race/recovery:** if a withdrawal occurs while an index update is delayed or fails, stale matches must not be served as current approved source. Preserve propagation status and retry safely under later-approved rules; investigate asset/script/audio impact and learner version continuity. Authorised human correction keeps prior lineage rather than silently overwriting it.

**Candidate checks / open:** retrieval during propagation, stale object URL, failed index update and correction after learner enrolment. Decide effective-time semantics, cache invalidation, storage, version continuity and notifications; cases unexecuted.

## Common design boundary

No cross-repository, provider or file system effect is presumed atomic with PostgreSQL. Exact ownership, approved authority, schema, isolation/ordering, recovery, test criteria and ADR decisions must be finalised in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. Candidate checks have not run. No development, services or release is authorised.
