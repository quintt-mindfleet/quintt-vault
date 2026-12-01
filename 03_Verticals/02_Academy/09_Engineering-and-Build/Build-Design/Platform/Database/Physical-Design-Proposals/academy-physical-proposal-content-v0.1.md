---
title: "Academy PostgreSQL Physical Design Proposal — Curriculum and learning"
version: "0.1"
status: draft
---

# Curriculum and learning

**Working design proposal, not approved SQL or authority to build.** Derived from [[academy-record-contract-content-progress-v0.1]] and its controlled sources. Names and groupings are illustrative candidates, not approved schema or independent services.

## Candidate entities and constraints

| Candidate entity | Key facts (types and nullability open) | Required semantic invariant |
|---|---|---|
| `content_version` | programme/lesson, version ID, lesson content, source/classification, author | Curriculum database is authoritative; version is distinct from publication. |
| `content_review` / `publication` | exact version, review decision/actor, publication/withdrawal evidence | No different unreviewed version may inherit approval; historical evidence stays attributable. |
| `asset_reference` | content or submission owner, object/version ref, classification/status | Access to the referenced file is independently checked. |
| `learning_activity` | learner account, programme/version, unit/version, event/operation ID and evidence | A client assertion alone does not define completion. |
| `progress_snapshot` | learner/programme/version, qualifying unit references and evidence cutoff | Progress is not a formal pass and does not merge B2C/B2B histories. |

## Transactions and enforcement

**Publish:** verify authorised publisher and exact reviewed version then commit publication state and durable change intent. A withdrawal must block inappropriate current retrieval even if an index is stale; preserve historical source evidence subject to approved retention. Programme migration policy and emergency withdrawal process remain open, so do not assume every learner moves to a new version.

**Read/update:** independently check account, programme, current entitlement or preview and purpose at DB/file/retrieval boundaries. First two free AG/FDE lessons require verified email, with text/prepared audio and no AI teaching. Update progress idempotently using an approved qualifying event; correction is attributable and version-linked. Free-to-paid continuity applies in the proper account. Unexecuted: reviewer approves v1 while v2 publishes, withdrawn source in index, cross-account progress, attempted completion without approved evidence. Open: unit completion, file integrity, retention and version migration.
