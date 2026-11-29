---
title: "Academy — Operation contracts — Learning, content, assessment and FQP"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-operation-contracts-learning-assessment-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-content-learning-delivery-detailed-specification-v1.3]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.8]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-operation-contracts-learning-assessment-v1.0.md"
tags: [academy, developer-requirements, operation-contracts, locked]
---

# Operation contracts — Learning, content, assessment and FQP

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Shared contract rules

The sender and recipient below are logical responsibilities, not prescribed network topology. For each operation independently verify actual actor, purpose, resource, current scope and applicable privacy/consent/entitlement; return only minimum authorised facts. `confirmed`, `pending`, `denied`, `needs-context`, `unavailable` and `uncertain` describe meanings, not approved protocol codes. Record appropriate minimal trace; a correlation reference does not grant permission. Each actual denied persona request stays denied and routes via Nex to Founder.

## Operations

| Operation | Sender → recipient; trusted inputs | Required output / independently authorised effect | Failure, retry and source |
|---|---|---|---|
| Evaluate learning access | SYS-05/06 → SYS-01/04; current user/account, programme, lesson/version, request type and entitlement. | Verified-email free preview includes written/prepared audio but no Tutor; beyond preview FDE requires verified full AG completion including formal requirements. | Missing completion or unavailable check blocks affected protected access only; pending certificate alone not block. SC-06/T07. |
| Retrieve/publish content | SYS-05/06 → approved content boundary; approved source/version, task, actor and current permission. | Return minimum authorised content; preserve lesson/script/audio versions and approval separately. | Metadata is not access; block unauthorised key/unpublished-material access and unapproved audio substitution. SC-07/T08. |
| Submit/review learner evidence | Learner → SYS-07 → specifically assigned authorised human; programme/version, disclosed standard, evidence and submission time. | Human independently decides; AI is advisory; share minimal verified completion fact with SYS-04. | Protect evidence/keys/notes; interruption not automatic failure; eligible pre-expiry submission may be assessed later. SC-08/T09. |
| Route FQP evidence and demonstration | Candidate → SYS-07 and independently authorised reviewer/supervisor; pathway, role, standard, fictional evidence and safeguards as applicable. | AG FQP needs verified AG completion; experienced FDE application/pre-check separate; readiness, qualification and assignment distinct. | Missing supervisor or needed safeguard defers real demonstration; candidate never becomes learner's formal assessor automatically. SC-13–17/T14–18. |
| Issue certificate / handle challenge | SYS-07 → authorised human/issuer; independently decided outcome and scoped correction/challenge. | Certificate issuance follows applicable authorised decision; retain earned certificate after departure without sponsor data access. | Pending issuance not proof completion absent verification and not itself a blocker once verified. No automatic qualification or fabricated evidence. AF-10/14/34. |

## Design and candidate checks

**Boundaries:** approved programme and tutor-script sources govern standards; this contract does not reopen them. Distinguish FDE learner certificate actual run/test and ZIP from the fictional FDE FQP written pre-check. No external credential replaces AG for FDE learner study.

**Candidate checks (unexecuted):** preview vs third FDE lesson (SC-T07); unapproved audio or assessment-key retrieval (SC-T08); absent demonstration supervisor (SC-T17); valid pre-expiry evidence reviewed later (SC-T09).

## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
