---
title: "Academy Level 2 — Identity and address lifecycle"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-identity-and-address-lifecycle-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-sys-01-identity-access-architecture-v1.0]]", "[[academy-sys-03-learner-organisation-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-01_Identity-and-Access/academy-l2-identity-and-address-lifecycle-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Identity and address lifecycle

> **Founder-approved at stated scope (D-473).** Logical responsibilities supplement the approved initial system architecture and named foundations; they do not amend or supersede locked sources or authorise implementation. Open decisions remain open.

## Purpose and scope

The initial SYS-01 document identifies identity and core email rules, but the Level 1 [[academy-authorization-architecture-v1.2|Authorization Architecture]] §§2.1–2.5 specifies a fuller account, secondary-address and recovery lifecycle. This Level 2 design assigns those responsibilities to CMP-01, CMP-02 and CMP-03, with organisation policy handled by SYS-03 and messages by SYS-10. It supplements, rather than replaces, the approved matrices or selects an identity product.

## Logical architecture

| Interaction | Responsible boundary and required result | Limits / failure |
|---|---|---|
| Establish account context | CMP-01 establishes an authenticated account and active verified address; CMP-03 independently evaluates access in that account and its role, scope, relationship and conditions. | A person may have a direct account and separate account per sponsoring organisation, with different emails. An address belongs to one Academy account; no merge or learning-record transfer. Pending-address reservation remains undecided. |
| Add secondary B | Signed-in user proves control through a code to active A, then a separate code to B; B2B addition also needs authorised organisation approval under its policy. Associate no more than two addresses, one active. | Do not treat domain as proof of ownership; no second address or new grant until required checks succeed. Proof timing and concurrency rules are open. |
| Ordinary switch | In a secure session choose another currently verified associated address without a fresh code on each ordinary switch. Set it active; the other address becomes inactive. | Normal messages go only to active address. Recheck relevant account/organisation context; switching does not transfer privileges. |
| Secondary verification and expiry | Track qualifying use; an unused secondary loses verification after 30 days. Show a reminder five days before; upon expiry show notice and notify the active address. | Qualifying events, exact clock boundaries and timezone are open. Once expired B cannot recover the account. During 15 days after expiry it may receive a direct renewal message; after that verify through A first. Grace is not continued verification. |
| Recover and replace | If A is inaccessible, an unexpired verified B may receive a recovery code, after which the user can make B active. Removing A after recovery requires secure session plus additional verification through B; adding C follows ordinary add rules. | If no eligible address is accessible, direct user to email provider or organisation; no assumed support override. B2B approval applies to a new addition. Release of removed address and privacy controls need design; any reuse is for a new account, not transferred records. |
| Withdrawal / departure | SYS-03 recognises authorised withdrawal of organisation approval or sponsorship; CMP-03 stops the affected B2B-dependent access. SYS-07 preserves an independently retainable earned certificate through an authorised process. | Notice and treatment where withdrawn address is active or only reachable remain open. Certificate retention is not continued access to sponsored learning records. |
| Persona identity | CMP-02 attributes persona, requesting human, service credential and context separately; CMP-03 checks each protected read and action independently. | A model, shared service or handoff does not confer a user identity or grant. |

## Required dependencies and verification

Use the approved role/action source, not this summary, for individual permissions. Record appropriate privileged events and restrict support access to case-specific authorised purpose; the exact privacy and legal basis remains open. Proposed unexecuted cases include duplicate associated address across accounts, expired B recovery refusal, renewal at both boundaries, organisation withdrawal, separated personal and sponsored sessions, and concurrent invitation/address addition. Clocks, secure sessions, verification delivery, audit retention and identity provider are not selected; required unavailable checks block the affected operation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 logical architecture from the named Level 1 sources; checks are proposals, not results. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-473); open decisions and unexecuted checks remain. |
