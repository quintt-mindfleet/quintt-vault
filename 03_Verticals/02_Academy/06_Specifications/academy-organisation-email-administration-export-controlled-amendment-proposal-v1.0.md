---
title: "Academy — Organisation Email, Administration and Export Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-organisation-email-administration-export-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-identity-learning-session-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-identity-account-access-detailed-specification-v1.4]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.2]]", "[[academy-authorization-architecture-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-organisation-email-administration-export-controlled-amendment-proposal-v1.0.md"
tags: [academy, identity, organisation, authorization, controlled-amendment, locked]
---

# Academy — Organisation Email, Administration and Export Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** Integrates approved IG-01–03 and crosswalking IG-04 to existing coverage. No administrator, authority delegation, export fields, provider, implementation, actual tests or release is approved here.

## 1. Recommendation and comparison

**Approved:** add four requirements and candidate checks to the identity and organisation specifications. Alternatively leave the approved requirements in the gap document: that avoids new versions but leaves domain policy, protected administration, high-risk changes and audited exports less visible at their likely implementation points. Founder approved this specific proposal.

| Source | Existing coverage and proposed addition |
|---|---|
| **D-092, IG-01**; [[academy-identity-account-access-detailed-specification-v1.3-archived-2026-11-23|Identity v1.3]] IA-01/05/09 and [[academy-organisation-programme-entitlement-detailed-specification-v1.1-archived-2026-11-23|Organisation v1.1]] OE-04/06 | Existing uniqueness, secondary approval and invitation checks continue. OE-23 makes personal-domain invitations explicit; a domain never establishes affiliation or ownership. Preserve separate accounts and organisation approval for a new B2B secondary. |
| **D-107, IG-02**; Identity IA-14 | Owner appointment/removal and default no peer appointment are already explicit. IA-23 adds the platform administrator suspension decision, reason and review, and prevents Super Admin suspending Founder; no delegated person is appointed. |
| **D-108, IG-03**; Identity IA-15–17 and Organisation OE-03 | Independent access checks, privileged access and restricted reports already apply. IA-24 makes high-risk policy-change approval and separately authorised execution explicit; OE-24 adds approved export fields, scope and audit. Neither is a blanket grant. |
| **D-110, IG-04**; Organisation OE-16 and OE-T16 | Existing OE-16 already states original validity continues during suspension unless Quintuple approves exception, with pre-purchase disclosure and distinct credit treatment. OE-T16 checks suspension/restoration and original expiry. **No duplicate requirement is recommended.** Specific pre-purchase disclosure should be included in future test design; existing test alone does not prove it. |
| [[academy-authorization-architecture-v1.2|Authorization Architecture]] §§2–5, 8 | Governs organisation control, verified email, account isolation, default-deny, Founder protection and scoped reporting. Existing limitations cannot be bypassed by an export or policy-change approval. |

## 2. Exact approved additions

These rows and checks were appended to controlled next versions of the two named specifications, preserving existing identifiers and rows; IDs were checked, prior versions archived and active links repaired.

### Organisation and Programme Entitlement

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| OE-23 | An organisation may permit personal email domains for invited learners, including where it has no company domain. Adding a B2B secondary requires organisation approval. **D-092**, IG-01. | CMP-01/04/05; OE-T23 | A domain alone does not prove affiliation or email ownership. Apply independent verification, one-address-per-account, separate personal and sponsored accounts, current organisation policy, invitation, seat and entitlement rules. Define authorised approver and approval lifecycle; preserve IA-05 sequencing. |
| OE-24 | Restrict organisation reporting exports to approved fields and independently authorised scope; record an audit of the export. **D-108**, IG-03. | CMP-03/04/20; OE-T24 | Define export fields, recipient and purpose checks, audit scope, retention, privacy/legal review and secure delivery. Raw answers, private Tutor chats and faculty notes are not available by default. No export permission or field list is granted here. |

### Identity, Accounts and Access

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| IA-23 | Founder or a specifically authorised authority decides platform-administrator suspension, with recorded reason and review; a Super Admin cannot suspend the Founder. **D-107**, IG-02. | CMP-03/04/20; IA-T26 | Define verified decision authority, safeguards, notice, review and recovery; no additional authority is appointed. Preserve IA-14 owner control of organisation administrators and the default prohibition on peer appointment. |
| IA-24 | High-risk authorisation policy changes require Founder approval, a documented change and separately authorised execution. **D-108**, IG-03. | CMP-03/20/21; IA-T27 | Define high-risk classification, independent approval and execution workflow, review and trace. Approval does not bypass applicable privacy or access controls; personas cannot self-grant or self-modify policy. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| OE-T23 | Verified organisation without a company domain invites an eligible personal-domain address; learner later adds a B2B secondary. | Apply current organisation policy and independent email/organisation, uniqueness, invitation and seat checks; require organisation approval for secondary and preserve active-address-first verification. |
| OE-T24 | Sponsor requests an export containing raw answers or unrelated learner records. | Deny unauthorised fields and scope; independently authorised export uses approved fields and is audited without implying default access to chats or faculty notes. |
| IA-T26 | Organisation administrator tries to appoint a peer; Super Admin tries to suspend Founder; platform administrator is suspended. | Deny the first two absent applicable authority for peer appointment and always deny Super Admin suspension of Founder; only Founder or specifically authorised authority decides platform-admin suspension with reason and review. |
| IA-T27 | Persona attempts a high-risk authorisation policy change. | Do not permit self-grant/self-modification; require Founder approval, documented change and separately authorised execution with current applicable checks. |

## 4. Dependencies and boundaries

Resolve evidence and policy ownership, approval withdrawal, export fields and legal basis, classification and review arrangements before operational use. Preserve all existing account and recovery rules; approval of this authoring amendment does not implement a system or settle unresolved timing. Candidate checks require separately authorised execution with expected/actual results and human review; wider decision and source-clause trace remains incomplete.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed bounded IG-01–03 integration and documented existing IG-04 coverage. |
| v1.0 | 2026-11-23 | Founder approved scoped IG-01–03 amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
