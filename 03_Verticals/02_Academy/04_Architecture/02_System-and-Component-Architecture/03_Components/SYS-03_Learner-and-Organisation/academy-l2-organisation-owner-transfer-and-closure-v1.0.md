---
title: "Academy Level 2 — Organisation owner transfer and closure"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-organisation-owner-transfer-and-closure-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-organisation-authority-and-reporting-v1.0]]", "[[academy-l2-sponsored-seat-reservation-and-credit-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-03_Learner-and-Organisation/academy-l2-organisation-owner-transfer-and-closure-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Organisation owner transfer and closure

> **Founder-approved at stated scope (D-484).** Logical boundaries only; no operational controls, execution or release are authorised.

## Source and identified gap

[[academy-authorization-architecture-v1.2|Authorization]] §4.3 distinguishes owner transfer, owner-unavailable recovery and conditional organisation closure. [[academy-l2-organisation-authority-and-reporting-v1.0|Organisation action architecture]] assigns each action but does not articulate the changeover and closure handoffs affecting current delegation, sponsored access and retained evidence. This draft develops CMP-04/05 with existing checks; it does not choose a recovery process, contract term or deletion policy.

## Logical transitions

| Event | Handoff and outcome | Boundary |
|---|---|---|
| Request normal ownership transfer | CMP-03 checks the current verified owner's authority for this organisation; CMP-04 relates the intended recipient, verification and recipient acceptance to the transfer. CMP-20 records the authorised action and relevant reason/outcome. | Delegation of access is not transfer. Do not expose unrelated organisation or B2C data; recipient acceptance and verification are source conditions, not proof that transfer has completed. |
| Complete transfer | After applicable checks and acceptance, an authorised process records the new owner and re-evaluates affected ownership-dependent actions. | Do not assume every existing admin or coordinator grant is automatically retained or revoked; the treatment of existing delegations requires an approved policy. Any actor continues only under a current independently checked grant and scope. |
| Owner unavailable | Route an evidenced request to Quintuple for verification and a replacement decision; CMP-04 reflects a change only after an appropriately authorised outcome. | No support ticket, email domain or organisation member's assertion by itself establishes ownership. Evidence, fallback identity checks, replacement authority and fair handling remain open. |
| Organisation closure request | CMP-03 checks the source's conditional owner action; CMP-04 relates the request to the relevant organisation, contract, learners and authorised human review. | Closure is not automatic destruction of learning, assessment or audit records. Retention, legal obligations, notices, current entitlements and closure procedure require review; do not infer approval from the request. |
| Effect on sponsored learners | Check affected organisation relationships, current grants and programme entitlements independently; communicate applicable status and routes without revealing another person's private material. | Organisation removal ends that sponsored account access under source rules, while an earned certificate remains independently retainable. Closure consequences, certificate delivery and verification without organisation email remain open; do not transfer organisation records to B2C. |
| Delay, denial or failure | If identity, ownership, required permission or required trace is unavailable, block the affected privileged action; preserve independently authorised activity where possible and route for human support. | Do not infer successful transfer or closure from a pending request. Record minimised status; no outage bypass or new emergency privilege is approved. |

## Dependencies and proposed verification

SYS-01 checks identity and action; SYS-03 governs organisation relationship; SYS-04 governs affected entitlements; SYS-07 protects certificate/evidence; SYS-09 provides minimised trace; SYS-10 communicates authorised status. Candidate checks, **not executed**: verified owner with recipient acceptance, missing acceptance, unavailable owner, unprivileged coordinator, separate role held by the same person, pending closure with retained evidence, independently retainable earned certificate and trace outage. No operations, actual transfer or organisation closure is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 architecture for Founder review; proposed checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-484); open decisions and unexecuted checks remain. |
