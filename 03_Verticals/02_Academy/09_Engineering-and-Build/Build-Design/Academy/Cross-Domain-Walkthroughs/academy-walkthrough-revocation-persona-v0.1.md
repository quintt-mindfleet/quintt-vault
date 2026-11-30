---
title: "Academy Cross-Domain Walkthrough — Revoked membership, retrieval and persona denial"
version: "0.1"
status: draft
---

# Revoked membership, retrieval and persona denial

**Illustrative design walkthrough, not an executed test.** Names, dates and events are synthetic assumptions, not real users or transactions. Sources: [[academy-persona-source-identity-organisation-v0.1]]; [[academy-lifecycle-persona-denial-v0.1]]; [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]] approves source-family drafts at working scope only. Existing controlled decisions prevail.

**Fictional setup:** A person was a member of Organisation A, then their membership is revoked. A queued persona task later attempts to retrieve A’s protected record for them. The original task was created before revocation.

| Step | Expected result under existing rules | Evidence / boundary |
|---|---|---|
| Delayed execution | Re-evaluate current identity, purpose, relationship, scope and permission before retrieval. | A cached profile, prompt instruction or prior membership is not a current grant. |
| Actual denial | The protected request stays denied and each actual denied persona request is recorded and routed via Nex to Founder. | Group related retries only while retaining individual events; minimise case data. |
| Human review | Founder may decide the specific request within applicable authority, not automatically grant broader access. | Privacy, learner approvals and organisation controls still apply; recheck current authority before any permitted action. |
| Alternate path | A direct database, object or tool route must independently enforce the applicable access restriction. | UI hiding or a model instruction alone is not sufficient protection. |

**Design questions:** review queue, revocation propagation, urgency and scoped evidence retention remain open. **Affected tasks:** DT-03, DT-04, DT-05, DT-12, DT-15.

## Boundary

This selected example does not establish full-scope or atomic-clause coverage, approve open decisions, choose technology or authorise data ingestion, development, test execution or release. Actual test fixtures, expected outcomes, ownership and evidence must be separately completed and approved.
