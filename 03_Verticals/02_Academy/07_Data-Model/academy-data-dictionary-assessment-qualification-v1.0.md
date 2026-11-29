---
title: "Academy — Data dictionary — Assessment, qualification and certificate"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-data-dictionary-assessment-qualification-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-assessment-faculty-certificate-detailed-specification-v1.8]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-dictionary-assessment-qualification-v1.0.md"
tags: [academy, developer-requirements, data-dictionary, locked]
---

# Data dictionary — Assessment, qualification and certificate

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Logical record dictionary

R means a logically necessary fact for the named record or transition; C means conditional when applicable. These are functional needs, not physical column choices, a legal basis, or permission to collect data.

| Logical record and relationships | Facts and conditionality | Invariants, lifecycle and access |
|---|---|---|
| Learner submission | R: account, programme/version, assessment/standard, evidence version/reference and submission time; C: authorised interruption/accommodation information. | Protect evidence; eligible pre-expiry submission can be assessed later. Interruption is not automatic failure. LD-09; SC-08. |
| Human assignment and decision | R: authorised assigned human, standard, evidence reference, decision and reasoning; C: conflict/challenge/correction. | AI observations and scores are advisory; human makes formal outcome. AF-05/08/10. |
| Completion verification | R: programme, learner, verified completion fact and authorised verification; C: supporting evidence. | Formal requirements included; completion and certificate issuance are distinct. AF-27/28. |
| FQP route and role stage | R: candidate, pathway/version, requested role and applicable eligibility/selection; C: role-specific evidence/readiness when submitted or achieved. | AG FQP requires AG completion; experienced FDE route has distinct pre-check. One role does not qualify another. AF-30; LD-15. |
| Candidate evidence and demonstration | R: task/standard version and authorised submission/review references; C: bounded real case, supervisor and safeguard confirmations before demonstration. | Fictional claims, submitted evidence, AI interpretation and actual observations distinct; defer without needed supervisor/safeguards. AF-31–33. |
| Certificate and challenge | R: subject/programme and human decision reference; C: issuance, correction/challenge when applicable. | Learner outcome, qualification, certificate and assignment are separate; earned certificate retainable after sponsorship. AF-34; OE-17. |

## Relationships, lifecycle and safeguards

One assessment may have multiple evidence versions and human reviews. Candidate records remain role-scoped and separate from learners' formal outcomes. Disclosure, accessibility, lawful basis, retention and challenge authority need qualified review; no fixed fee, attempt count or deadline is invented.

**Unexecuted scenarios:** verified completion with pending certificate remains eligible subject to other rules (LD-T10); absent supervisor defers demonstration (SC-T17); faculty qualification does not grant assessor qualification (LD-T15).

## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
