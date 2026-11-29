---
title: "Academy Level 2 — Scoped authorisation and protected actions"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-scoped-authorisation-boundaries-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-sys-01-identity-access-architecture-v1.0]]", "[[academy-system-and-component-architecture-v1.1]]", "[[academy-level2-authorisation-role-cell-reconciliation-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-01_Identity-and-Access/academy-l2-scoped-authorisation-boundaries-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Scoped authorisation and protected actions

> **Founder-approved at stated scope (D-473).** Logical responsibilities supplement the approved initial system architecture and named foundations; they do not amend or supersede locked sources or authorise implementation. Open decisions remain open.

## Purpose and scope

[[academy-authorization-architecture-v1.2|Authorization]] §§2–4, 6 and 8 defines the authoritative role/action matrices. The approved SYS-01 initial architecture assigns independent enforcement to CMP-03 but does not describe the cross-system decision and enforcement path for those matrices. This draft defines the logical boundary without copying the matrix as a substitute or approving a policy engine. The [[academy-level2-authorisation-role-cell-reconciliation-v0.1|role-cell transcription]] is supporting evidence, not semantic equivalence proof.

## Decision and enforcement path

1. Identify the actual human or persona and the independently identifiable service credential; establish current account, user, purpose and applicable vertical/organisation. An authenticated identity alone is not authorisation.
2. Identify the requested **action and resource**: read, advise, request, change or execute are different. Resolve the applicable source-matrix action and separately examine each role grant in platform, organisation, cohort, assignment or own scope. If mapping is ambiguous, block the affected operation pending a controlled decision rather than promote a candidate mapping to authority.
3. Verify applicable role, explicit relationships or assignments, active status, entitlement, consent/other conditions and restrictions. Explicit restrictions override grants; default deny. Faculty is not automatically an assessor; a sponsor, administrator or support ticket does not give blanket private-content access.
4. Enforce the decision at the data, content, tool and action boundaries, not only in a client, AI prompt, directory label or initiating service. Each recipient and each new resource/action is separately checked; no authority passes through handoffs. PostgreSQL-enforced policy is the intended local direction, with independent safeguards for non-database boundaries.
5. Before a delayed or approved action, recheck current identity, organisation, purpose, grant, relationship, entitlement and privacy conditions. Revocation or expiry stops access dependent on it; preserve independently authorised activity where possible. A check outage or missing context must not be treated as permission.
6. Generate minimised, linked evidence of actor, purpose, scope, decision and outcome; sensitive access and privileged actions also require relevant reason and oversight. Access to audit evidence is separately scoped, and no persona edits or deletes its own events.

## Sensitive paths and authority separation

| Protected path | Logical boundary |
|---|---|
| Sponsor reporting | SYS-03 and CMP-03 permit only approved fields for the sponsored programme and delegated scope. Raw assessment answers, private chats and private faculty notes are not sponsor-visible by default; platform access is not blanket access. |
| Teaching versus assessment | SYS-07 limits formal evidence to explicitly assigned authorised assessors; faculty and assessor grants are distinct. No one assesses their own submission. Certificate issue or revocation requires a separately authorised process, not a faculty/assessor grant by itself. |
| Support or emergency | Sensitive support access defaults to learner approval, with controlled exceptions subject to approved grounds, independently authorised human decision, minimum scope, reason, limited duration and recording. Founder emergency access is time-limited and reviewed. Exact legal basis, exceptional grounds and notice remain open. |
| Policy and delegation | Founder approval of high-risk policy change is distinct from separately authorised execution. No self-grant or automatic entitlement override. Privileged operations need stronger authentication; exact mechanism is open. |
| Persona denial | Actual denied request stays denied and goes via Nex to Founder, including every related retry event; unrelated requests remain distinct. Founder approval is request-specific, does not override privacy or organisation boundaries and is followed by fresh checks and independently authorised execution. Missing context or check outage is not automatically an actual denial, but cannot be used to hide one. |

## Verification and open work

Compare each applicable role/action/condition cell against these enforcement responsibilities and downstream designs; the existing 272-cell transcription is not that comparison. Prioritise negative and cross-organisation cases, independent recipient checks, revoked assignment, scoped export, learner-approved support and no self-assessment. Tests are proposed, not run. Policy expressions, precise action ownership, human exception authority, retention and enforcement mechanisms remain open; do not infer a new permission from this document.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 logical architecture from the named Level 1 sources; checks are proposals, not results. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-473); open decisions and unexecuted checks remain. |
