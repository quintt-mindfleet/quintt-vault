---
title: "Academy — Persona Review, Cost and Denial Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-persona-review-cost-denial-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-faculty-persona-review-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.3]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.6]]", "[[academy-persona-foundation-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-persona-review-cost-denial-controlled-amendment-proposal-v1.0.md"
tags: [academy, persona, oversight, controlled-amendment, locked]
---

# Academy — Persona Review, Cost and Denial Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** Integrates approved FP-03–05. No new reviewer appointment, persona access, queue, metric implementation, charge, test, development or release is authorised.

## 1. Recommendation and comparison

**Approved:** add three requirements and candidate checks to AI teaching and support/governance specifications. Alternatively retain the approved details in the gap document and persona foundation: fewer version changes, but programme-level costing, review information and human reviewer fallback remain less explicit at detailed-specification level. Founder approved this specific proposal.

| Source | Existing coverage / proposed addition |
|---|---|
| **D-192, FP-03**; [[academy-ai-teaching-knowledge-detailed-specification-v1.2-archived-2026-11-23|AI Teaching v1.2]] TK-11/T11 | Existing row protects planned unlimited Tutor and aggregate costing without default full chats; TK-21 adds programme and relevant entitlement attribution for later commercial decisions. No cap or charge is selected. |
| **D-193/195, FP-04**; [[academy-support-governance-trace-safety-detailed-specification-v1.4-archived-2026-11-23|Support v1.4]] SG-06–08 | Existing rows route all actual denials to Founder and minimise traces. SG-22 adds the denial-review information and safe status, without weakening routing, current checks or privacy. |
| **D-199, FP-05**; [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§3, 5; four approved persona charters | Foundation states Founder reviews the four current personas and future reviewer fallback via Masterpod. SG-23 brings this into the detailed specification without appointing new reviewers, granting data access or requiring prior approval of every routine authorised response. |
| [[academy-authorization-architecture-v1.2|Authorization]], [[academy-persona-workforce-coordination-detailed-specification-v0.1|Persona workforce coordination draft]] | Default-deny, independent authorisation, required trace and Founder denial decisions continue; coordination draft is not approved by this proposal. |

## 2. Exact approved additions

These rows and checks were appended to controlled next versions of the two named specifications, preserving existing identifiers and rows; IDs were checked, prior versions archived and active links repaired.

### AI Teaching and Knowledge

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| TK-21 | Aggregate Tutor usage and model costs by programme and relevant entitlement for later commercial decisions, without logging full conversations merely for cost tracking. **D-192**, FP-03. | CMP-13/20/25; TK-T21 | Define minimal metrics, attribution, provider accounting, retention, privacy and validation before operation. Planned unlimited Tutor remains subject to entitlement and availability; no new cap, fee, subscription or operating service is approved. |

### Support, Governance, Trace and Safety

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| SG-22 | Denial-review information includes requesting persona, purpose, requested scope, denial reason and relevant context, with sensitive details minimised; give the affected person appropriate status without disclosing internal security details. **D-193**, **D-195**, FP-04. | CMP-18/19/20; SG-T22 | Every actual denied persona request stays denied and routes via Nex/Masterpod to Founder; group only related retries while retaining individual events. Additional evidence and recipient access require independent authorisation. No default full chat, fixed turnaround or queue implementation is approved. |
| SG-23 | Each persona has an associated accountable human reviewer; Founder currently reviews all four. Future designated expert reviewers may be assigned, and if unavailable route through Masterpod to Founder. **D-199**, FP-05. | CMP-12/19/20; SG-T23 | Reviewer access is independently authorised and minimised. Routine authorised work need not be individually preapproved; all actual persona denials still require Founder decision. Future appointments, review scope, oversight frequency and capacity remain open. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| TK-T21 | Cost metrics are requested for two programmes and relevant entitlements. | Use authorised minimally necessary aggregate usage and model-cost measures without full chats merely for costing; no automatic cap or charge. |
| SG-T22 | Related retries and an unrelated persona denial occur. | Retain each event, group only related retries, route every actual denial to Founder with necessary minimised review context and give privacy-safe status without revealing internal security details. |
| SG-T23 | Future expert reviewer is unavailable, or a persona is asked for routine authorised work. | Route the unavailable review via Masterpod to Founder; routine authorised work need not await individual preapproval. Any actual denial stays blocked and requires Founder decision. |

## 4. Dependencies and boundaries

Define data minimisation, metric accuracy and privacy/legal review; classify denial versus missing context or check outage without suppressing actual denials. Specify safe queue durability, urgency, notices, review scope and capacity before operation. A reviewer does not inherit data access, request approval does not bypass current checks and no alternative to required trace or Founder denial review is assumed. Candidate checks are unexecuted; separately authorised testing needs expected/actual results and human review. No provider, live model, system, external data or release is authorised by this amendment.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed bounded FP-03–05 costing, denial-review and human-reviewer integration. |
| v1.0 | 2026-11-23 | Founder approved scoped FP-03–05 amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
