---
title: "Academy Level 2 — Secondary email verification and recovery"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-secondary-email-verification-and-recovery-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-identity-and-address-lifecycle-v1.0]]", "[[academy-l2-organisation-authority-and-reporting-v1.0]]", "[[academy-l2-payment-status-and-learner-communications-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-01_Identity-and-Access/academy-l2-secondary-email-verification-and-recovery-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Secondary email verification and recovery

> **Founder-approved at stated scope (D-479).** Adds source-derived logical lifecycle and handoff details to existing components; does not amend locked sources, settle open decisions or authorise implementation. Candidate checks are not test results.

## Source and identified detail

[[academy-authorization-architecture-v1.2|Authorization]] §§2.3–2.5 defines independent proofs, address inactivity, renewal and recovery. The approved [[academy-l2-identity-and-address-lifecycle-v1.0|identity lifecycle]] captures these rules in a summary table; this draft makes the **cross-component state transitions and failure boundaries** explicit for CMP-01/03, organisation authority and notices. It does not select an identity provider, code mechanism, clock convention or support override.

## Logical transitions

| Trigger | Logical action and result | Guard / failure |
|---|---|---|
| Request a secondary | CMP-01 checks a secure signed-in session and the account's existing associated addresses. Send a code to active A and, after proof of A, permit addition of B and send a separate code to B. | At most two associated addresses and one active. Each address belongs to only one Academy account. For B2B, authorised organisation approval also applies; a domain alone is not proof. Pending reservation, code expiry and concurrency are open. |
| Verify B | Confirm B's own proof and any required B2B approval; distinguish associated from verified and active status. | A sent code is not proof; failed or uncompleted checks do not grant B recovery or switch eligibility. Do not weaken existing uniqueness rules for a pending address. |
| Switch active address | For an already verified eligible associated address, a securely signed-in user may switch without a new code on every ordinary switch. SYS-10 sends normal messages only to the active address. | Previous active address becomes inactive; its inactivity interval is determined from last qualifying use. Session controls and exact events/clocks remain open. |
| Inactivity and notice | A secondary unused for 30 days loses verification. Display an in-app reminder five days before expiry; on expiry show notice and email active A. | Sign-in, recovery and other defined verification actions can qualify as use; exact qualifying events, time zone, boundary and clock remain to be specified. Do not imply verification remains valid during renewal grace. |
| Renew | During the 15-day post-expiry renewal period, the previously verified B may receive direct renewal verification at B. After the period, route verification through active A first. | Expired B cannot recover the account until reverified. Ordinary B2B re-verification does not require a new organisation approval while existing approval remains valid. Exact cutoffs/initiation remain open. |
| Recover inaccessible A | If B is previously verified and unexpired, send recovery code to B and, after successful recovery, permit B to become active. | No eligible accessible address means direct the user to email provider or organisation; no human-support override is assumed. A recovery message is a narrow exception to normal active-only notices. |
| Remove A after recovery | Require secure session plus additional verification through B before removing A. A new C follows the separate addition and organisation-approval process. | Controlled release, retention and subsequent address reuse need design; any later reuse is for a new account, never transfer of old learning records. |
| Organisation withdraws approval | CMP-04 recognises an authorised withdrawal, notifies the learner and CMP-03 prevents future use of that address for sponsored account purposes. | Handling an active/only reachable address is open; no loss of independently retainable earned certificate is assumed. Do not continue sponsored-record access solely for certificate delivery. |

## Verification and dependencies

SYS-01 enforces identity and access, SYS-03 controls organisation approval, SYS-10 provides narrowly authorised notices, SYS-09 records minimised decisions. Required permission or trace failures block affected actions absent an approved safe process. Candidate tests, **not executed**: two independent proofs, cross-account duplicate address, expired secondary rejected for recovery, renewal at both 15-day boundaries, B2B approval withdrawal, no active-address support override and concurrent additions. Exact proof, timing, notices, recovery/certificate delivery and privacy policy remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 lifecycle architecture from approved foundational sources; decisions and proposed checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-479); open decisions and unexecuted checks remain. |
