---
title: "Academy Level 2 — Authorisation architecture view"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-level2-view-authorisation-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-authorization-architecture-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/01_Architecture-Views/02_Authorisation/academy-level2-view-authorisation-v1.1.md"
tags: [academy, architecture, navigation, level-2, locked]
---

# Authorisation — Level 2 view

This **Founder-approved Level 2 architecture view** synthesises existing source-linked system and component responsibilities at stated scope (D-481); its linked grouped trace is not exhaustive reconciliation or evidence of implementation.

**Related Level 2 architecture documents:** [[academy-l2-identity-and-address-lifecycle-v1.0]], [[academy-l2-scoped-authorisation-boundaries-v1.0]], [[academy-l2-organisation-seats-and-entitlements-v1.0]].

**Approved architecture (D-474):** [[academy-l2-payment-status-and-learner-communications-v1.0]], [[academy-l2-support-disclosure-and-human-review-v1.0]].

**Approved action-level architecture (D-474):** [[academy-l2-platform-administration-and-sensitive-access-v1.0]], [[academy-l2-organisation-authority-and-reporting-v1.0]], [[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0]]. The source role cells remain authoritative.

**Approved Level 2 lifecycle architecture (D-475):** [[academy-l2-persona-denial-decision-and-recheck-v1.0]], [[academy-l2-learner-memory-and-record-boundaries-v1.0]].

**Approved Level 2 architecture (D-479):** [[academy-l2-secondary-email-verification-and-recovery-v1.0]], [[academy-l2-sponsored-seat-reservation-and-credit-v1.0]], [[academy-l2-ag-completion-and-fde-study-gates-v1.0]].

**Approved Level 2 architecture (D-480):** [[academy-l2-trace-access-correction-and-disposal-v1.0]], [[academy-l2-current-context-and-revocation-v1.0]], [[academy-l2-sensitive-support-access-and-review-v1.0]].

## Level 2 authorisation architecture — approved at stated scope

The [[academy-authorization-architecture-v1.2|Authorisation Foundation]] is the authority for exact roles, actions and conditions. This view joins the approved logical enforcement documents; it does not replace the source's role cells with a new permission matrix or demonstrate implementation.

1. **Identity and context:** CMP-01 distinguishes each B2C/B2B account, active verified email and organisation; CMP-02 distinguishes the acting persona, human requester and technical credential. Missing vertical or organisation context blocks dependent protected work. See [[academy-l2-identity-and-address-lifecycle-v1.0|identity lifecycle]] and [[academy-l2-current-context-and-revocation-v1.0|current context and revocation]].
2. **Action and scope:** CMP-03 resolves the exact source action, separately held role, platform/organisation/cohort/assignment/own scope, relationship, entitlement and applicable conditions. Explicit restriction overrides a grant; default deny. One person may hold several roles, but faculty does not automatically become assessor or learner, and funding does not grant private content.
3. **Enforce independently:** Apply the decision at every relevant database, content, file, tool and action boundary, not solely at a client or persona prompt. Read, advice, handoff and execution are separate acts. A recipient receives no authority from the sender. PostgreSQL enforcement is a direction for local data, with independent controls elsewhere; the mechanism remains open.
4. **Protect special actions:** Platform role appointment, emergency access, policy approval versus execution and support exceptions follow the actual source cells; organisation reporting and export are separately scoped. Raw answers, private chats and faculty notes are not sponsor-visible by default. A Quintuple-approved human assessor explicitly assigned to the work makes the formal assessment decision under the programme's standards. Learner access to their own work and any faculty or other access follow the exact source-matrix action, conditions and assignment; designated Tutor-led Learning Sessions receive assigned faculty review. No one assesses their own submission, and no role alone automatically issues a certificate.
5. **Recheck and account:** After delay, approval, changed assignment or recovery, check current identity, organisation, purpose, consent, entitlement and action again. Stop only the affected dependent access; maintain independently authorised functions when their own controls are available. SYS-09 records minimised decisions and outcomes. A required permission or trace outage blocks affected work absent an approved alternative.

**Denied persona path:** A denial remains denied and is routed through Nex/Masterpod to Founder, preserving each actual event, including grouped retries. Unrelated requests stay distinct. Founder approval is specific to the request, not a standing grant or execution authority. Recheck all applicable privacy, consent, organisation and action permissions before separately authorised execution. Human support exceptions are governed separately and do not automatically grant a persona access.

**Unresolved verification:** The approved action-level documents [[academy-l2-platform-administration-and-sensitive-access-v1.0|platform]], [[academy-l2-organisation-authority-and-reporting-v1.0|organisation/reporting]] and [[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0|teaching/entitlements]] map logical actions while retaining source cells as authority. Their relationship to all 272 source role/action cells and downstream specifications has not been verified for semantic equivalence. Tenant representation, exception legal basis and certificate authority remain open; no access-control tests are claimed.

## Foundational inputs and draft traces

- [[academy-authorization-architecture-v1.2|Authorization source]] → [[academy-foundation-l2-l4-trace-authorization-v0.1|Level 2/4 trace and open findings]]

## Mapped responsibilities

| Source section | Requirement grouping | Logical systems and component navigation |
|---|---|---|
| [[academy-authorization-architecture-v1.2|Authorization]] §2–2.2 | Independently evaluate actor, purpose, scope and current context; separate B2C and each B2B account and records. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-01, CMP-02, CMP-03]]; [[academy-level2-system-03-index-v0.1|SYS-03]] / [[academy-level2-components-system-03-index-v0.1|CMP-04]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §2.3–2.5 | One associated email/account, at most two addresses and one active; verified addition, expiry, recovery and organisation conditions. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-01, CMP-03]]; [[academy-level2-system-03-index-v0.1|SYS-03]] / [[academy-level2-components-system-03-index-v0.1|CMP-04]]; [[academy-level2-system-10-index-v0.1|SYS-10]] / [[academy-level2-components-system-10-index-v0.1|CMP-23]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §3–4.2 | Platform roles, privileged actions and oversight are purpose-scoped; audit rights do not grant unrestricted learner access. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-25]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §4.3–4.4 | Organisation administration, delegated cohorts and sponsor reporting exclude unrelated records, private chats and raw answers by default. | [[academy-level2-system-03-index-v0.1|SYS-03]] / [[academy-level2-components-system-03-index-v0.1|CMP-04, CMP-05]]; [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §4.5–4.6; §5 | Quintuple assigns faculty/assessors; payment, invitation, programme entitlement, seat and credit are distinct. | [[academy-level2-system-03-index-v0.1|SYS-03]] / [[academy-level2-components-system-03-index-v0.1|CMP-05]]; [[academy-level2-system-04-index-v0.1|SYS-04]] / [[academy-level2-components-system-04-index-v0.1|CMP-06, CMP-07, CMP-08]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15, CMP-16]]; [[academy-level2-system-10-index-v0.1|SYS-10]] / [[academy-level2-components-system-10-index-v0.1|CMP-22]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §6–8 | Persona checks and handoffs are independent; protect data, actual denial review, pause and affected-operation failure. | [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11, CMP-12]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-19]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20, CMP-21]] |

The corpus boundary and lesson blueprint appear in all applicable views without copying their source files. Level 4 requirements remain in their current authoritative locations, referenced from the linked traces; Level 4 organisation is not performed in this Level 2 work. Any genuinely missing responsibility or conflict is an open finding to discuss with the Founder, not permission to redraft.

## Approved logical system architecture files

The actual approved files are stored once in their respective Level 2 system folders; these links do not imply exclusive ownership by this foundation.

- [[academy-sys-01-identity-access-architecture-v1.0|SYS-01 system architecture]]
- [[academy-sys-02-persona-workforce-architecture-v1.0|SYS-02 system architecture]]
- [[academy-sys-03-learner-organisation-architecture-v1.0|SYS-03 system architecture]]
- [[academy-sys-04-programme-entitlements-architecture-v1.0|SYS-04 system architecture]]
- [[academy-sys-07-assessment-faculty-architecture-v1.0|SYS-07 system architecture]]
- [[academy-sys-08-support-governance-architecture-v1.0|SYS-08 system architecture]]
- [[academy-sys-09-trace-safety-architecture-v1.0|SYS-09 system architecture]]
- [[academy-sys-10-payments-communications-architecture-v1.0|SYS-10 system architecture]]
- [[academy-sys-11-infrastructure-operations-architecture-v1.0|SYS-11 system architecture]]

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Added direct links to relocated approved system architecture files. |
| v0.1 | 2026-11-23 | Linked additional source-derived Level 2 drafts for review. |
| v0.1 | 2026-11-23 | Linked next batch of source-derived Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked action-level authorisation architecture drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked new source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Expanded this navigation into a substantive source-linked Level 2 architecture view for Founder review. |
| v1.0 | 2026-11-23 | Founder approved this view at stated scope (D-481); open decisions and unexecuted checks remain. |
| v1.1 | 2026-11-23 | Founder approved the controlled review-scope wording amendment (D-483); prior view preserved. |
