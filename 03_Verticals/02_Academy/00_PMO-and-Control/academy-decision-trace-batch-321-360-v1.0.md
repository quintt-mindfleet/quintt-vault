---
title: "Academy — Decision Trace Batch D-321–360"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-decision-trace-batch-321-360-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-decision-trace-batch-281-320-v1.0]]", "[[academy-shared-persona-tool-governance-gap-requirements-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/academy-decision-trace-batch-321-360-v1.0.md"
tags: [academy, pmo, traceability, decisions, locked]
---

# Academy — Decision Trace Batch D-321–360

> **Founder-approved initial principal-direction review, not a complete clause audit or evidence of implementation/tests.** [[academy-pmo-master-index-v0.1|Master Index]] and locked authorities govern. `Partial` flags details needing explicit expression; [[academy-shared-persona-tool-governance-gap-requirements-v1.0|shared persona/tool gaps]] are approved initially, not amendments to other locked sources. All named tools remain logical contracts, not live grants or software.

**Key:** [[academy-persona-tool-contract-batch-v1.0|TC initial logical tool contracts]]; [[academy-persona-workforce-coordination-detailed-specification-v0.1|PW coordination draft]]; [[academy-support-governance-trace-safety-detailed-specification-v1.3|SG support/governance]]; [[academy-ai-teaching-knowledge-detailed-specification-v1.1|TK teaching]]; [[academy-infrastructure-operations-detailed-specification-v1.0|IO infrastructure]]; [[academy-persona-review-incident-gap-requirements-v1.0|RI approved initial requirements]]; ST = linked approved initial gap requirements. Candidate checks are not executed.

| Decision | Principal direction / selected requirement trace | Remaining verification |
|---|---|---|
| D-321 | Persona uses only tools approved for role and current task — PW-11 draft, TC §1. | Inventory, assignment and actual platform enforcement unimplemented. |
| D-322 | Independent current user/persona/purpose/scope checks before read/action — PW-11 draft, TC §1. | Check entitlement, org, privacy, consent and separate execution; persona request alone is not permission. |
| D-323 | No passwords/unrestricted DB credentials for personas — PW-11 draft, IO-09. | Credential handling, service identity and enforcement remain to be designed. |
| D-324 | Return task-needed authorised information only; investigate excess — PW-12 draft, TC §1. | Containment, privacy and field-level filters need implementation and tests. |
| D-325 | Human-controlled approval/change for persona-proposed tools/permissions — PW-02/11 draft, TC §1. | No persona self-grant or development authority. |
| D-326 | Orbi requests approved published programme descriptions/eligibility — TC-03. | Public metadata is not lesson access; verify publication and source freshness. |
| D-327 | Orbi may look up learner's own support status with checks — TC-03. | Correct account and minimum output, no blanket third-party status. |
| D-328 | Learner-requested human-support submission with necessary authorised context — TC-04. | Explain and seek required approval; no promise human is available. |
| D-329 | Orbi may explain approved refund/account policy and route; not execute — SG-04. | Human approval and separate execution for sensitive actions; commercial policy open. |
| D-330 | Tool failure honestly explained with appropriate next step — PW-12 draft, [[academy-persona-review-incident-gap-requirements-v1.0|RI-01]]. | Distinguish unavailable/invalid from actual denial; retain mandatory Founder review and minimised trace. |
| D-331 | Lumi retrieves approved current/permitted earlier lessons with Tutor entitlement — TC-01. | Independently check account, programme, task, scope and free-lesson no-Tutor rule. |
| D-332 | Lumi reads relevant authorised progress, not full history — TC-02. | Current account/programme context; no dynamic programme redesign. |
| D-333 | Governed tool may record authorised activity, not formal pass/certificate — TC-02. | Event definitions, rights and human assessment remain separate. |
| D-334 | Lumi may use approved practice and appropriate generated examples — TK-02/04. | Protect assessment and substantive IP; generated example is not approved curriculum. |
| D-335 | Lumi handoff to Orbi/Pris without inherited permissions — PW-06 draft, TC §1. | User disclosure, scope, minimisation and denial review. |
| D-336 | Pris obtains task-relevant approved governance policy after checks — TC-05. | No blanket legal access; protect privilege and confidentiality. |
| D-337 | Pris requests only specific metadata/lesson needed for defined review — TC-05. | Authorised initiator/process, purpose and named lesson for audit. |
| D-338 | Pris trace request only for authorised governance/audit purpose — TC-05, SG-09. | No blanket traces, full chats or automatic reviewer access. |
| D-339 | Pris submits minimised concern/evidence/uncertainty to human, no final penalty — TC-05, SG-05. | Human review/decision and notice process need design. |
| D-340 | Pris may propose policy changes; human controlled review/approval — PW-02 draft, TC §1. | No self-change, implementation or automatic approval. |
| D-341 | Nex prepares every denied request for Founder, no discarding unimportant cases — TC-06, SG-06. | Each event preserved, related retries only may group, queue reliability open. |
| D-342 | Nex may flag urgency/learner impact using approved notification method — RI-03, TC-06. | Channel, objective priority and privacy/capacity not selected. |
| D-343 | Authorised tool records actual Founder's specific decision, not Nex recommendation — **partial**: TC-06; ST-01 approved. | Authenticate/attribute decision, more-info is not approval. |
| D-344 | After approval separately authorised process rechecks current conditions — TC-07, SG-07. | No standing grant or auto-execution of withdrawn work. |
| D-345 | Nex may recommend pause, human activation and Founder restart — **partial**: SG-11; ST-02 approved. | No authorised operator beyond Founder appointed; no self-activation. |
| D-346 | Written tool purpose, users/personas, data, actions and checks — TC §1–2. | Technical schema, ownership/versioning and separate tool approval still needed. |
| D-347 | Reject incomplete/invalid tool input safely without guessing — PW-12 draft, TC §1. | Actual denial cannot be relabelled to evade Founder review. |
| D-348 | Prevent duplicate action effects while retaining attempts — PW-12 draft, TC §1. | Idempotency, race and uncertain outcomes remain design/test work. |
| D-349 | Assess tool changes, retain history, test before approval — PW-02 draft, [[academy-test-and-readiness-gate-plan-v1.0|gate plan]] §4. | Versioning, dependency impact and authorised human approval required. |
| D-350 | Do not claim success before confirmation; report pending/uncertain — PW-12 draft, TC §1. | Reconcile unknown effects rather than blind replay. |
| D-351 | Design common persona capability for potential future reuse — **partial**: ST-03 approved. | No future vertical/repository/deployment automatically approved. |
| D-352 | Academy persona approval does not authorise another vertical — **partial**: ST-04 approved. | Distinct purpose, information/permissions and privacy required. |
| D-353 | Keep Academy programme/learner/assessment rules identifiable — **partial**: ST-03 approved. | Boundaries/interfaces remain design; no selected physical architecture. |
| D-354 | Shared capability changes: impact all affected personas/verticals, test and approve — **partial**: ST-05 approved. | Dependency inventory, reviewer and regression evidence open. |
| D-355 | Persona architecture approval does not authorise repository rename/creation/build — [[academy-development-tracker-v0.1|development tracker]] §5. | Core authoring then separate naming, boundaries and build decision. |
| D-356 | Both shared safeguards and applicable Academy rules apply — **partial**: ST-06 approved. | Policy composition and source reconciliation open. |
| D-357 | Apparent shared/Academy conflict blocks affected access, human reconciliation — **partial**: ST-06 approved. | Every actual persona denial still routes to Founder; controlled source amendments. |
| D-358 | Establish missing vertical/org context before dependent access — PW §3 draft; ST-07 approved. | Do not assume context or confuse missing context with actual denial. |
| D-359 | No safeguard bypass when shared capability unavailable — SG-10, ST-08 approved. | Only separately approved alternative could apply; none selected here. |
| D-360 | Shared platform membership does not automatically copy Academy learner data — **partial**: ST-04 approved. | Separate consent, privacy, permission and execution; no transfer approved. |

## Follow-up

Forty rows reviewed for principal direction only; D-361 onward and detailed source/programme clauses remain. Integrate approved initial requirements via controlled amendments after appropriate review and approval. Tool contracts, hypothetical reuse and tests do not authorise actual tools, implementation, repository operations or release.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted D-321–360 trace and shared persona/tool governance gap requirements. |
| v1.0 | 2026-11-23 | Founder approved this initial document at its stated scope; prior draft preserved. Full trace, controlled integration, execution of checks and development authority remain open. |
