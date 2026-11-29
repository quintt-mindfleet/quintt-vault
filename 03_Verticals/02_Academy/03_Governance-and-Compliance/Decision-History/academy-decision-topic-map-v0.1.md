---
title: "Academy PMO — Decision and Trace Topic Map"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-pmo-decision-register-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/03_Governance-and-Compliance/Decision-History/academy-decision-topic-map-v0.1.md"
tags: [academy, pmo, decision-navigation, draft]
---

# Decisions and traces — find by subject

**Founder approved the subject-navigation organisation (D-426).** The generated keyword matches remain provisional and must be checked against their sources.

**Start here if you know the subject, not the decision number.** The links below browse candidate matches from the current decision wording. A decision can concern several subjects, so it can appear on multiple pages. The previews are shortened and can omit a later clarification or change: **always open the [[academy-pmo-master-index-v0.1|master index]] and search the D-number for the complete decision and its context.** The [[academy-pmo-decision-register-v0.1|decision register]] mirrors those rows; it is not a competing authority.

| Subject | Open this category |
|---|---|
| Sign-in, identity, accounts, permissions | [[academy-decision-topic-01-identity-and-access-v0.1|Identity and access]] |
| Organisations, seats, entitlement and payments | [[academy-decision-topic-02-organisations-seats-and-payments-v0.1|Organisations, seats and payments]] |
| Programmes, lessons, Tutor, audio and content | [[academy-decision-topic-03-programmes-learning-and-content-v0.1|Programmes, learning and content]] |
| Assessment, faculty qualification and certificates | [[academy-decision-topic-04-assessment-faculty-and-certificates-v0.1|Assessment, faculty and certificates]] |
| Personas, tools, handoffs and coordination | [[academy-decision-topic-05-personas-tools-and-coordination-v0.1|Personas, tools and coordination]] |
| Privacy, governance, incidents and safety | [[academy-decision-topic-06-privacy-governance-and-safety-v0.1|Privacy, governance and safety]] |
| Support, user experience and accessibility | [[academy-decision-topic-07-support-experience-and-accessibility-v0.1|Support, experience and accessibility]] |
| Architecture, data, providers and infrastructure | [[academy-decision-topic-08-architecture-data-and-infrastructure-v0.1|Architecture, data and infrastructure]] |
| PMO, authoring approvals and readiness | [[academy-decision-topic-09-pmo-authoring-approval-and-readiness-v0.1|PMO, authoring, approvals and readiness]] |
| Decisions not matched by the topic keywords | [[academy-decision-topic-10-unclassified-v0.1|Unclassified — review manually]] |

## What this does and does not do

- Category pages are **keyword-assisted navigation**, not a human-reviewed, exhaustive semantic classification. They can include incidental matches and miss relevant decisions. Even a decision with a match may also belong in another category that keywords missed. Use search and the source records when completeness matters.
- Each page groups candidate IDs and short previews under the relevant numbered trace batch. A heading for an ID without a located batch does not prove no other trace exists. Batches D-001–423 cover principal direction only, not a full clause audit. Candidate checks are unexecuted.
- The authoritative master index and decision-register mirror remain at this folder’s root. The 11 approved trace batches are in `02_Trace-Batches/`, moved byte-for-byte. Their embedded `vault_path` values remain historical; see the [[academy-pmo-relocation-path-register-v0.1|path register]]. Trace batches contain multiple subjects and are **not split or rewritten**. `01_Topic-Categories/` organises subject maps, not duplicate approved decisions or locked traces.
- No decision, approval, permission or source status changes as a result of classification. Access restrictions still apply. The category pages are draft tools, not a recommendation for a decision.

## Keeping the maps current

After editing decision rows in the master index or adding a trace batch, run from the vault root:

```bash
python3 03_Verticals/02_Academy/03_Governance-and-Compliance/Decision-History/update-decision-categories.py
python3 03_Verticals/02_Academy/03_Governance-and-Compliance/Decision-History/update-decision-categories.py --check
```

This refreshes generated sections only and checks sequential IDs. It is not a background watcher, does not update the master/mirror, and does not assess category quality. Maintain the mirror under the PMO rules and review the generated matches. If it fails or isn't run, report that the maps may be stale. Add or change categories only with impact review and update this map and the script together.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Added subject routes for decisions and traces while keeping authoritative and locked files intact. |
| v0.1 | 2026-11-23 | Grouped byte-preserved trace batches in their own folder and linked the path register. |
| v0.1 | 2026-11-23 | Recorded Founder approval of navigation organisation; individual keyword matches remain provisional. |
