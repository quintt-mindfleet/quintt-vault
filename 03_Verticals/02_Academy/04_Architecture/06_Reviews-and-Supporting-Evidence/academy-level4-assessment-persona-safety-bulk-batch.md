---
title: "Academy — Level 4 assessment, qualification, persona and safety bulk batch"
version: "1.0"
status: locked
supersedes: "[[academy-level4-assessment-persona-safety-bulk-batch]]"
---

# Level 4 bulk batch: assessment, qualification, persona and safety

## Status and sources

Founder-approved working extraction at stated scope (D-528), not new source authority, a physical schema, executable contract or approval to build. The Founder approved the first two working batches at their stated scope (D-527); their [[academy-level4-foundation-and-first-bulk-design-batch|identity/organisation]] and [[academy-level4-entitlement-payment-learning-content-bulk-batch|entitlement/payment/learning/content]] successors preserve earlier drafts and open decisions. Onboarding remains deferred to the frontend/product discussion.

Read with [[academy-data-design-assessment-qualification|assessment data proposal]], [[academy-data-dictionary-assessment-qualification|assessment dictionary]], [[academy-contract-design-learning-assessment|learning and assessment contracts]], [[academy-assessment-faculty-certificate-detailed-specification|current assessment specification]], [[academy-programme-capability-formal-evidence-comparison|programme capability and evidence comparison]], [[fde-independent-human-decision-standards|approved FDE standard]], [[academy-data-design-persona-safety|persona/safety data proposal]], [[academy-data-dictionary-persona-safety|persona/safety dictionary]], [[academy-contract-design-persona-safety|persona/safety contracts]], [[academy-persona-workforce-coordination-detailed-specification|current persona coordination]], [[academy-support-governance-trace-safety-detailed-specification|current support and safety]], [[academy-postgresql-enforcement-policy-design|enforcement design]] and [[academy-developer-design-shared-conventions|shared conventions]]. Existing candidate structures and operation payloads are approved only at their stated scope; current programme standards and source authorities govern. Neither a link nor a role title grants access.

## 1. Candidate records and relationships

The following are existing proposed data structures, not final table definitions. Each reference requires independent action, identity, account, role, assignment, purpose and applicable file/data checks.

| Candidate | Key relationships and fact | Boundary and unresolved detail |
|---|---|---|
| `assessment_case` | One account and programme version, a standard reference and state. | Map actual programme/version to the applicable standard and permitted activities. Practice, faculty learning, formal evidence and faculty qualification are distinct. |
| `submission` | Case, revision, evidence reference and actual submission time. | Preserve pre-expiry submission facts for later authorised review; interrupted work is not automatic fail. Referencing a file does not grant download. Storage, receipt and evidence revision semantics need design. |
| `review_assignment` | Case, assessor actor, scope, status, assignment time and optional conflict reference. | Faculty title is not an assessor assignment. Check current authority and conflicts at affected action; self-assessment prohibited. Assignment and replacement mechanics remain open. |
| `assessment_decision` | Case, assignment, human decision actor, outcome/reason and optional prior decision reference. | Authorised assigned human decision is distinct from AI observations and a certificate. Correction uses separately controlled authority and preserves original evidence. |
| `fqp_candidate_path` and `fqp_evidence` | Candidate account, pathway, programme/version, role/stage and evidence linked to path/task version. | AG FQP requires verified full AG completion; experienced FDE entry has a separate application/pre-check. Evidence categories and qualified roles are not interchangeable; stage or qualification does not automatically assign work. |
| `supervised_demo` | Candidate path, relevant learner case, role, supervisor and safeguards. | Actual case access needs independent role/case, purpose, supervision and safeguard checks. Defer if required protections are absent; learner decision is separate. |
| `certificate` and `challenge` | Certificate relates to account, programme/version, human decision, authorised issuer and version; challenge references its subject and human review/resolution. | Issuance differs from verified completion. Earned certificate may be retained independently after sponsorship ends. Correction/revocation and challenge require controlled human processes; exact issuer, grounds and retention remain open. |
| `persona_charter` and `task_request` | Named persona/version and reviewer; task ties persona, service actor, purpose and conditional account/organisation context. | Persona, model, human and technical credential are distinct; approved charter alone is not a grant. Missing necessary context blocks affected work. |
| `handoff` | Task, sender, recipient, purpose, minimum authorised context and outcome. | Receiver independently rechecks authority; no full chat, password or sender privileges by default. Disclosure and consent apply where required. |
| `trace_event`, `denial_event`, `denial_review` | Minimised actor/purpose/outcome trace; each actual persona denial has its own event and may link to a related request-specific Founder review. | Preserve individual events even when related retries are grouped; unrelated requests cannot be merged. A check outage or missing context is not automatically a denial. Failed trace cannot be claimed durable. |
| `support_request` and `safety_pause` | Scoped request/status and optional handoff; pause records scope, authorised actor and required restart approval. | No assumed human staffing, deadline or completed action. Founder approves restart; no automatic replay of withdrawn or denied work. |

## 2. Assessment and qualification operation trace

| Action / existing contract | Checks and proposed effect | Failure, authority and dependencies |
|---|---|---|
| Formal preparation | Identify applicable programme/version, formal evidence and published standard; identify eligibility and required advance disclosure where a session is designated formal. | Routine learning, practice or faculty feedback is not retroactively a formal pass. Missing standard, evidence or designation goes to authorised human review. |
| `assessment.submit` | Eligible learner submits own evidence to the scoped case; candidate contract records revision and server-observed time. | Upload uncertainty is reconciled rather than claimed successful. Pre-expiry authorised submissions may be reviewed later. Protect account/evidence and separately authorise object storage. |
| `assessment.decide` | Current assigned authorised human independently assesses the correct programme standard and relevant required evidence; check conflicts and no self-assessment. | AI observations and advisory scores do not decide. Faculty needs separate assessor authority and assignment; role changes and assignment withdrawal are checked before affected action. Controlled corrections preserve the original evidence and use separate authority. |
| AG programme decision | Apply the approved AG standard: Applied Project and Professional Review considered together by authorised human across the applicable nonnumeric dimensions. | Missing component cannot be compensated and no unresolved material gap. Required learning and practice do not create an undisclosed automatic score; do not import FDE rules into AG. |
| FDE programme decision | Apply approved D-526 §1 decision principle and §3 FC1–FC8 indicators: assigned independent human considers project ZIP and recorded Professional Review together. | Both components and relevant actual run/test remain required; 0–4 ratings are advisory, not an automatic average, and no mandatory live demonstration is inferred. Examples illustrative; accessibility, privacy, assistance, calibration and release conditions remain. |
| `fqp.route_demonstration` | Authorised reviewer confirms candidate role, bounded learner case, supervisor and independently required protections. | Missing or withdrawn supervision/safeguards blocks affected real-evidence access. Fictional pre-check evidence is not the actual FDE learner-certificate run/test. Candidate qualification is not a learner outcome or automatic appointment. |
| `certificate.issue_or_challenge` | Separately authorised issue process after human decision and all programme requirements; eligible subject may initiate controlled challenge. | Assessor assignment or sponsor status does not itself authorise issuance. A flag does not automatically revoke. Review, correction, revocation, reasons and appropriate notice require authorised human process; challenge and issuer detail remain open. |
| Reporting and support | Apply independently authorised status/outcome fields, scope and current roles. Learner may access own governed information; assigned assessor accesses required evidence within assignment. | Sponsor status access does not grant raw answers, private Tutor chats or faculty notes. Human support is separately scoped. Access to a certificate status does not grant issue or revoke authority. |

## 3. Persona, support and safety operation trace

| Action / existing contract | Checks and proposed effect | Failure and human-governance boundary |
|---|---|---|
| `persona.task` | Establish actual human/persona/service identity, charter, purpose, applicable account/organisation and current task/data authority. Routine authorised responses need no individual prior approval, subject to independent controls, sampling and escalation. | Charter or ability to advise is not permission to change records or make reserved human decisions. Missing required context or unavailable control blocks affected protected work. |
| `persona.handoff` | Independently identify and authorise recipient, data, purpose and action; disclose handoff and share only necessary permitted context, obtaining learner approval where required. | Sender authority and full conversation do not transfer. Failed handoff is communicated factually; do not claim completion or bypass an actual denial. |
| `tool.execute` | Separate tool, actor, action, purpose and data checks; use platform-managed credentials and approved task scope. | Invalid input refused safely; timeout after possible external effect is uncertain and must be reconciled before retry, not blindly replayed. Actual tool inventory and protocol remain open. |
| `denial.capture` | Each actual denied persona request remains denied and is routed via Nex/Masterpod for Founder decision, with individual event and minimised context. | Related retries may group for review but every event remains; unrelated requests do not merge. Failed queue/trace cannot be assumed durable; required failure blocks affected work and recovery must be designed. |
| `denial.decide` | Authenticated Founder makes request-specific approve/reject/more-information decision. Nex may prepare evidence but cannot decide. | More-information grants nothing. Even after approval, separately authorised execution rechecks current privacy, consent, organisation, purpose and authority. Withdrawal stops underlying work without erasing required review or trace; no automatic replay. |
| `support.request` | Learner may reach an appropriate human route without exhausting AI options; authorised sharing is limited to necessary context. | State accurately whether request or human handling is confirmed. No guaranteed response time, unrestricted chat export or support override is inferred. |
| `safety.pause` / `safety.restart` | Founder may pause capability/persona/all; other pause operators require separate authority. Founder approves restart; fresh safeguards and checks apply. | Stop stoppable work; flag completed or unstoppable effects and inform appropriately. An unconfirmed pause is not proof all effects stopped; no automatic replay of withdrawn/denied work. Actual kill switch and recovery are not implemented. |
| Incident and source conflict | Record and assess suspected privacy/security/safety issues and route to accountable human; apply source/charter conflict and controlled-decision routing. | Do not silently amend sources or invent notification deadlines; qualified review determines obligations. Preserve applicable independent services where feasible. |

## 4. Cross-domain candidate checks — unexecuted

| ID | Scenario | Expected design boundary |
|---|---|---|
| C01 | Assigned assessor loses assignment between opening evidence and outcome. | Recheck at decision; block affected action, protect evidence and route resolution. |
| C02 | Faculty member without assessor grant or an assessor reviews their own submission. | No formal decision; require separate assignment and independent conflict-managed reviewer. |
| C03 | AG project and review present; FDE case missing ZIP, review or actual test. | Apply each programme's own standard; required FDE component is not replaced by an AI rating or fictional pre-check. |
| C04 | Evidence submitted before expiry is reviewed after expiry. | Preserve actual submission time and allow authorised review under applicable rules; do not infer automatic pass or failure. |
| C05 | Sponsor asks for status plus raw answers and an assessor tries to issue a certificate. | Apply independent status reporting, protected evidence and issuing actions; no permission follows merely from sponsorship or assessor status. |
| C06 | FQP demonstration loses supervisor or case permission. | Stop affected protected evidence access; candidate role or qualification does not override learner safeguards. |
| C07 | Persona hands task to another persona and requests a tool action. | Receiver and tool independently check identity, scope and purpose; no inherited privilege or default full-chat transfer. |
| C08 | Two related denials and one unrelated denial arrive; queue is unavailable. | Preserve obligation for every actual denial; group only related retries, don't claim unavailable storage succeeded, stop affected protected work and design recovery. |
| C09 | Founder approves a request after user withdrawal or context revocation. | Do not execute withdrawn action; retain required review. Any other separately authorised execution requires fresh conditions. |
| C10 | Pause occurs during a tool timeout with possible external effect. | Stop what can be stopped, flag unconfirmed/completed effects, reconcile before retry and require approved restart and fresh checks. |
| C11 | Learner raises a challenge and has lost sponsorship. | Provide appropriately authorised human review and certificate retention route; neither sponsor-record access nor automatic revocation follows. |
| C12 | Required privacy, trace or authorisation check is unavailable. | Stop affected protected work absent separately approved safe process; distinguish actual denial from outage and preserve independently authorised functions where feasible. |

## 5. Design dependencies and next step

- Specify resource-by-resource evidence and reviewer access, current assignment/revocation, case/standard version, file storage, correction and challenge contracts. Assess programme evidence needs without imposing a single AG/FDE rubric.
- Determine actor/service identity, recipient/tool policies, queue durability and denial recovery, individual event correlation, action uncertainty and in-flight pause behaviour. Do not claim a queue or kill switch exists.
- Determine minimum data, legal basis, retention, lawful correction/disposal, incident notification and qualified privacy/security reviews; no blanket retention or default transcript collection is selected.
- Resolve human capacity, accessible support/challenge pathways, escalation and assessment operations; no response-time commitment is selected. Preserve separate human standards, calibration and release gates.
- Reconcile candidate fields, operation coverage and relationship/version mapping across all batches; communications functional specifications remain draft. Design candidate positive, negative, concurrency and outage tests before implementation, but none here were run.

Next: a cross-domain reconciliation of the three connected batches, recording concrete missing decisions and ownership without re-auditing the 184 grouped requirements. This draft does not establish Level 4 completion, implemented controls, executed tests, development or release authority.


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
