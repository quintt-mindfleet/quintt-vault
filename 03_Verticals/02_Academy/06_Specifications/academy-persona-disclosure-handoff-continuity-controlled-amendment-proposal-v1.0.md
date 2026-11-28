---
title: "Academy — Persona Disclosure, Handoff and Continuity Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-persona-disclosure-handoff-continuity-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-persona-disclosure-coordination-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.7]]", "[[academy-identity-account-access-detailed-specification-v1.6]]", "[[academy-persona-foundation-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-persona-disclosure-handoff-continuity-controlled-amendment-proposal-v1.0.md"
tags: [academy, persona, disclosure, handoff, controlled-amendment, locked]
---

# Academy — Persona Disclosure, Handoff and Continuity Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** Integrates approved PD-01–05. No persona, access rule, live switch, disclosure classification, test, development or release is implemented or authorised here.

## 1. Recommendation and source comparison

**Approved:** add five requirements and candidate checks to support/governance and identity specifications. Alternatively retain them in the approved gap document and persona foundation: fewer version changes, but disagreement, disclosure, user messaging and mid-session boundaries remain less explicit in detailed specifications. Founder approved this specific proposal.

| Source | Existing coverage / proposed addition |
|---|---|
| **D-224, PD-01**; [[academy-support-governance-trace-safety-detailed-specification-v1.5-archived-2026-11-23|Support v1.5]] SG-05–08 | Existing rows govern advisory Ethics, Founder denial routing and trace. SG-24 makes consequential disagreement escalation explicit without conflating it with ordinary differences or overriding human authority. |
| **D-234, PD-02**; Support SG-05 and [[academy-content-learning-delivery-detailed-specification-v1.2|Content v1.2]] CD-05/17 | Existing rows protect metadata versus lesson access and keep Pris advisory. SG-25 clarifies classification and consultation, while independent checks and existing email verification remain mandatory. |
| **D-213, PD-03**; Support SG-11 and [[academy-ai-teaching-knowledge-detailed-specification-v1.4|AI Teaching v1.4]] TK-14 | Existing rows require safe pause, notice and reading where independently permitted. SG-26 specifies accessible, privacy-safe user messaging and appropriate human route; no capacity or restart guarantee. |
| **D-219, PD-04**; [[academy-identity-account-access-detailed-specification-v1.5-archived-2026-11-23|Identity v1.5]] IA-15 | Existing row requires revocation or expiry to stop affected authorisation; IA-26 makes mid-session continued independently authorised access and in-flight limitations explicit. |
| **D-223, PD-05**; Support SG-03/08 | Existing support handoffs minimise context and require approval where needed. SG-27 makes receiver identification and independently checked authority explicit for persona/human handoffs. |

## 2. Exact approved additions

These rows and checks were appended to controlled next versions of the two named specifications, preserving existing identifiers and rows; IDs were checked, prior versions archived and active links repaired.

### Support, Governance, Trace and Safety

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| SG-24 | Escalate consequential disagreements between personas to an appropriately authorised human; neither persona may override permissions or reserved human decisions. **D-224**, PD-01. | CMP-12/18/19; SG-T24 | Define consequential disagreement, minimised evidence, authorised recipient and pending handling. Ordinary wording differences need not trigger formal escalation. Every actual denied persona request separately remains denied and routes via Nex/Masterpod to Founder. |
| SG-25 | Classify programme metadata before disclosure. Public information may follow an approved disclosure rule; sensitive or uncertain requests consult Pris for advisory input. **D-234**, PD-02. | CMP-03/09/19; SG-T25 | Independent controls decide and enforce; Pris advice is not an access grant. Block sensitive disclosure when classification is uncertain. Preserve applicable email verification; metadata access does not grant lessons, keys, unpublished plans/prices or unrelated private information. Define classification and approved disclosure rules. |
| SG-26 | When a persona is paused, show affected users a clear, simple service-unavailable message and, where appropriate, a human-support route, without revealing sensitive incident details. **D-213**, PD-03. | CMP-18/21/23; SG-T26 | Apply authorised pause and Founder-approved restart; preserve independently authorised services and human routes where available. Define propagation, accessibility and human coverage; no availability guarantee. |
| SG-27 | Persona handoffs are visible to the user, identifying the receiving persona or human route without revealing internal security details. **D-223**, PD-05. | CMP-12/18/20/23; SG-T27 | Disclose necessary sharing, minimise data and obtain learner approval where required. Receiver independently checks authority; no automatic transfer of chat or privilege. Define timing, accessibility and failure handling. |

### Identity, Accounts and Access

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| IA-26 | When entitlement or organisation access ends during a session, stop further access that depends on it while preserving independently authorised access. **D-219**, PD-04. | CMP-03/04/06; IA-T29 | Define timely propagation, user notice and in-flight handling without claiming completed effects can be undone. Preserve independently retainable earned certificates and separately authorised post-expiry assessment processes; no automatic deletion or failure. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| SG-T24 | Personas disagree about a consequential recommendation. | Escalate to an authorised human with minimised context; do not take unauthorised action. Any actual denied request independently remains denied and reaches Founder. |
| SG-T25 | User requests public metadata, an unpublished price and information with uncertain classification. | Apply the approved public rule only to appropriate public material under applicable verification; consult Pris where relevant and independently block unauthorised or uncertain sensitive disclosure. |
| SG-T26 | Founder pauses Lumi while written reading and human support are independently available. | Explain affected service simply, preserve other authorised routes where possible and do not automatically restart. |
| SG-T27 | Orbi hands an issue to Lumi or human support. | Identify receiver and necessary sharing, obtain required approval and independently check recipient authority; do not transfer unrestricted chat or inherited privilege. |
| IA-T29 | Sponsored entitlement ends mid-session. | Stop further entitlement-dependent access while retaining independently authorised certificate access and applicable assessment process; do not automatically erase history or fail the learner. |

## 4. Dependencies and boundaries

Define classifier, decision ownership, consent and lawful basis, accessible notices, human capacity, safe in-flight handling and outage behaviour. PostgreSQL and other boundaries independently enforce their applicable controls; a persona's advice, handoff or request cannot self-grant access. Required trace failure blocks affected interactions; no exception is selected. Candidate checks are unexecuted and require separately authorised tests with expected/actual results and human review. No development, external system access or release follows from this amendment.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed bounded PD-01–05 persona disagreement, disclosure, pause, entitlement and handoff integration. |
| v1.0 | 2026-11-23 | Founder approved scoped PD-01–05 amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
