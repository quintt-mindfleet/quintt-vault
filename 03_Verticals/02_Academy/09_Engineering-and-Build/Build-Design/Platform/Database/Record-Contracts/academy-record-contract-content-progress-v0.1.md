---
title: "Academy Logical Record and Operation Contract — Content versions and learning progress facts"
version: "0.1"
status: draft
---

# Content versions and learning progress facts

**Items:** BD-M03, BD-M04, BD-F01, BD-F05. Source: [[academy-logical-record-content-v0.1]], related controlled authorities and later amendments. These are candidate logical data/operation requirements, not physical schema, wire protocol, access grants or development authority. Retention, nullability, field types and exact representations remain open.

## Record families and invariants

| Fact | Minimum logical information | Owner / rule |
|---|---|---|
| Content version | programme/lesson, candidate version, database lesson content, source lineage and classification | Curriculum owns; a revision does not silently mutate published history. |
| Review/publication | version, reviewer/decision evidence, publisher and effective/withdrawn status | Curriculum; review applies to the exact version; withdrawal blocks new inappropriate retrieval. |
| Asset reference | owning version, protected object/version and access classification | File access is independently enforced; a reference is not a grant. |
| Learning activity | account, programme/version, activity/lesson version, attributable event and evidence | Learning; an activity is not automatically formal completion or pass. |
| Completion snapshot | account/programme/version, qualifying units and evidence/version references | Learning supplies a factual snapshot; formal assessment and credit decisions remain separate. |

## Operations and recovery

**Publish and use.** `Publish` checks current authorised publisher and exact version review evidence, then records publication mapping and trace. `Retrieve` resolves trusted actor/account, published version, current entitlement or eligible preview, purpose and file access independently; stale index results or old URLs do not grant access. First two AG/FDE lessons require verified email and no AI teaching; FDE beyond preview requires verified full AG completion. Free progress continuity applies only to the appropriate same account.

**Progress.** Record the source event and version idempotently; qualifying completion criteria remain open rather than trusting an arbitrary client flag. Correct with an attributable linked event; do not rewrite existing assessment or credit history. Unexecuted: simultaneous revision/review, stale retrieval after withdrawal, free-to-paid continuity, cross-account progress and correction after credit determination. Open: version migration, retention, file scanning and proof of completion.
