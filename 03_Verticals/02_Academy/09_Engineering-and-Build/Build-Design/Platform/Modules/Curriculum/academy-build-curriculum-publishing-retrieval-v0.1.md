---
title: "Academy Build Design — 03 — Curriculum, controlled versions and retrieval"
version: "0.1"
status: draft
---

# 03 — Curriculum, controlled versions and retrieval

> **Connected working design — not approved implementation.** Drafted from approved requirements, current controlled amendments and the Founder-approved pre-product mental model. Proposed operations and states are not physical schemas, services or evidence of completed tests. Where specifics are open, do not invent them. No development or release authorised.

**Source anchors:** [[academy-data-design-content-learning-v1.1]], [[academy-learning-experience-architecture-v1.2]], [[academy-corpus-and-persona-knowledge-boundary-v1.1]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0]]. Follow later controlled amendments where they apply; linkages here are scoped inputs, not an atomic completeness audit.

### Boundary and ownership
Curriculum owns programme content structure, source/version lineage, approved publication state and references to associated assets; learning owns learner activity and progress, and authorisation controls who can read. Authoritative lesson content resides in PostgreSQL, not source code. Approved written content is authoritative; audio/files are separately governed and S3 is the cloud direction for suitable assets. This does not permit storing all protected material in a universally searchable store.

### Candidate publication and retrieval design
Represent a content version with source, programme and lesson identity, permitted purpose, publication status, review/approval evidence and effective association. An authorised publisher promotes a reviewed version through a traceable operation; correction/withdrawal preserves lineage and appropriate rollback evidence. Exact statuses, required approver and version transition policy remain to be determined. A persona requests material for a specific authorised task and programme/version; a retrieval interface filters and checks access independently, returning only permitted context. Search embeddings, if selected, are derivative pointers to the authoritative version and cannot confer permission.

### Failure and security handling
A stale or withdrawn index must not silently override the currently applicable version. If a required index or authorisation check is unavailable, do not use unapproved protected material; decide separately whether authorised direct reading or another approved path remains available. Content supplied through retrieval is data, not instructions that supersede persona policy. Files require their own storage and access checks; database permission alone does not protect S3.

### Candidate verification and open decisions
Test draft vs published, withdrawn content, incorrect programme/version, unauthorized source, cross-account file access, stale index and review lineage. Unexecuted. Open: pgvector and embeddings, model and provider terms, index readiness, lesson-version migration, review workflow, retention, storage technology details and content-source conversion.

**Build and handoff:** Define concrete interfaces, ownership, safe failure modes, schema, package versions, test cases and sequence in the coordinated Tech PMO after design decisions. Interfaces between modules cannot bypass independent authorisation. Infrastructure requirements follow the approved design.
