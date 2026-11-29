---
title: "Academy Level 2 — Organisation verification and registrant authority"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-organisation-verification-and-registrant-authority-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-operating-architecture-v1.1]]", "[[academy-product-scope-and-first-release-boundary-v0.4]]", "[[academy-l2-organisation-seats-and-entitlements-v1.0]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.3]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-03_Learner-and-Organisation/academy-l2-organisation-verification-and-registrant-authority-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Organisation verification and registrant authority

> **Founder-approved at stated scope (D-489).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-authorization-architecture-v1.2|Authorization Foundation]] §§2.2, 4.3 and 5 separates organisation authority, permitted actions and verified status. [[academy-operating-architecture-v1.1|Operating Foundation]] §§3–4 requires verified identities and independently scoped relationships. [[academy-l2-organisation-seats-and-entitlements-v1.0|Organisation and entitlements architecture]] states that verification precedes paid actions and invitations, but does not describe the distinct organisation/registrant review, missing-information and status handoffs. The approved [[academy-product-scope-and-first-release-boundary-v0.4|product scope]] §3.1 and [[academy-organisation-programme-entitlement-detailed-specification-v1.3|entitlement specification]] OE-01–03 record the detailed direction. This logical boundary does not verify any organisation or select an identity technology.

## Review and access path

| Transition | Responsibility and outcome | Constraint |
|---|---|---|
| Explore and register | SYS-01 checks the representative's verified email for applicable free Academy information and lessons; CMP-04 may receive a separately authorised organisation self-registration request. | Email verification is not verification of the organisation or authority to represent it. Free exploration does not create authority for paid organisation actions or invitations. |
| Obtain suitable evidence | CMP-04 routes only appropriate information needed to establish the organisation and registrant's authority to an authorised Quintuple reviewer. CMP-03 checks access; CMP-20 traces the decision appropriately. | Registration details, PAN or GST may be relevant, but are not universally mandatory; consider suitable alternatives. Evidence categories, access, retention, privacy/legal basis and abuse safeguards need review before collection. An email domain or claim alone is not proof. |
| Review and communicate | An authorised Quintuple reviewer assesses the available information, requests clarification if needed and records the supported result. SYS-10/26 convey authorised status and next steps to the scoped representative. | The Founder-directed **24 working hours** begins when required information is submitted, using a published Quintuple working calendar. Actual hours, holidays, pauses, capacity and operational validation remain open. Notify if information is missing or review is delayed; elapsed time does not approve verification. |
| Establish usable authority | CMP-04 represents the verified organisation and appropriately verified owner/representative relationship; CMP-03 separately evaluates the exact action, role, organisation and applicable delegation. | A verified organisation does not itself authorise every person or action. Owner/admin/coordinator source cells remain authoritative; ownership transfer, unavailability and sensitive billing/legal changes have separate controls. |
| Paid activity or invitation | SYS-03/04/10 independently check current organisation verification, applicable actor authority, payment approval, eligible seat and programme conditions before the relevant protected action. | Verification is necessary but is not payment, a seat, an invitation or permission to appoint Quintuple faculty. No client assertion or assumed timeout replaces the required decision. |
| Unclear, revoked or failed check | Stop affected dependent work and give a truthful pending or support route; re-evaluate current authority before any later protected action. | Do not invent verification cancellation, a guaranteed response time or a safe bypass. Required permission or trace failure blocks affected work absent an approved alternative. |

## Candidate checks

Not executed: verified email but unverified organisation; missing evidence and delay; 24-working-hour direction without automatic approval; suitable alternative evidence; unauthorised representative; verification without payment; cross-organisation denial; trace failure. No data collection, verification or operational service is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-489); open decisions and unexecuted checks remain. |
