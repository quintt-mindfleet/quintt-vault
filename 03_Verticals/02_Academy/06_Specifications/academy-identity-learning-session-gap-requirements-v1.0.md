---
title: "Academy — Identity and Learning Session Gap Requirements"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-identity-learning-session-gap-requirements-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-decision-trace-batch-081-120-v1.0]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-tutor-architecture-v1.2]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.4]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-identity-learning-session-gap-requirements-v1.0.md"
tags: [academy, identity, learning, requirements, locked]
---

# Academy — Identity and Learning Session Gap Requirements

> **Founder-approved initial requirements.** The [[academy-decision-trace-batch-081-120-v1.0|decision trace]] found selected requirements needing more explicit wording. IG-04 restates an existing OE-16 requirement for completeness, not a newly discovered gap. The [[academy-authorization-architecture-v1.2|Authorization Architecture]], [[academy-tutor-architecture-v1.2|Tutor Architecture]] and approved programme rules govern; no locked source is amended, new technical control is implemented, or build authorised here. Checks are proposed, not executed.

| ID | Proposed requirement / decision | Boundary and open work | Check |
|---|---|---|---|
| IG-01 | An organisation may permit personal email domains for invited learners, including organisations without a company domain; adding a B2B secondary requires organisation approval. **D-092**. | Domain alone does not prove affiliation or ownership; independent verification, separate account and one-address-per-account rules apply. | IG-T01 |
| IG-02 | Organisation owner appoints/removes administrators; administrators cannot appoint peers by default. Founder or specifically authorised authority decides platform-administrator suspension with recorded reason and review. Super Admin cannot suspend Founder. **D-107**. | Define verified authority, safety, delegation, review and independently enforced scope; no new delegated person appointed. | IG-T02 |
| IG-03 | High-risk authorisation policy changes require Founder approval, a documented change and separately authorised execution; organisation exports are limited to approved fields and authorised scope and audited. **D-108**. | Define high-risk classification, export contract/approval, retention and legal/privacy review; no default raw answers, private chats or faculty notes. | IG-T03 |
| IG-04 | A paid programme's one-year validity does not automatically pause when learner is suspended; original expiry remains unless Quintuple approves an exception. Disclose this before purchase. **D-110**. | Separate suspension from removal/credit; define exceptional authority, conditions, notice and accounting. No automatic extension. | IG-T04 |
| IG-05 | At programme-defined milestone, learner can choose among available windows for the AI-led Tutor Learning Session; designated sessions receive later assigned Quintuple faculty review. **D-114**. | Define milestone map, available capacity and interruption handling; no guarantee of a slot, live human meeting or review turnaround. | IG-T05 |
| IG-06 | Learner may revisit earlier lessons with valid entitlement and within programme rules, without bypassing forward sequence. Onboarding recommendations and any self-assessment are revisable support context, not permanent judgment or automatic entry barrier. **D-116**. | Information to collect, lawful use, correction and prerequisites need programme/UX design. | IG-T06 |
| IG-07 | Whether learner waits for faculty review depends on disclosed programme and milestone rules, not a universal gate. For interrupted Tutor Learning Session preserve evidence where possible, inform learner and offer fair continuation or rescheduling under programme rules. **D-117**. | Define evidence integrity, availability and actual milestones; do not mark incomplete evidence complete or promise recovery of every recording. | IG-T07 |
| IG-08 | After each designated milestone session provide assigned faculty a brief distinguishing learner evidence, AI observations and uncertainty, with supporting evidence; give learner appropriate feedback and next steps. **D-118**. | Scope access and minimise sharing, disclose AI and human review; format, capacity and timing remain open. | IG-T08 |
| IG-09 | Formative learning sessions do not automatically count as formal assessment evidence. A programme may designate one only under its defined rules and with prior learner disclosure. **D-119**. | Preserve independent assigned human assessment, standards, evidence and challenge; ordinary Tutor chat is private by default. | IG-T09 |
| IG-10 | Aim to support all 16 approved teaching styles where relevant to programme, subject to suitable content and testing; Tutor chooses an appropriate approach and learner can request a different explanation or approach. **D-120**. | Seven approved behaviour families remain governing context; no claim that every style is implemented, used for every learner or independently approved as a model. | IG-T10 |

## Candidate checks — not executed

| ID | Scenario and expected result |
|---|---|
| IG-T01 | Organisation without company domain invites eligible user with personal-domain address: allow subject to independent verification/unique email and seat rules; a new secondary still needs B2B approval. |
| IG-T02 | Administrator attempts to appoint peer or Super Admin attempts to suspend Founder: deny absent explicitly applicable authority; authorised platform-admin suspension includes recorded reason and review. |
| IG-T03 | Persona attempts high-risk policy change or sponsor requests raw answers export: no self-grant or default raw-data export; require applicable Founder approval, separately authorised execution and scoped audit. |
| IG-T04 | Sponsored learner is suspended during annual paid access: validity does not automatically pause, and policy was disclosed before purchase; any exception follows Quintuple approval. |
| IG-T05 | Learner reaches milestone and selects an available window: schedule AI-led session and later assigned faculty review, not a claimed live human appointment. |
| IG-T06 | Learner revisits permitted earlier lesson and asks to correct self-assessment: preserve valid access and fixed forward order; recommendation is revisable and not an automatic entry barrier. |
| IG-T07 | Two milestones have different disclosed review-gating rules and a session is interrupted: follow each programme rule, preserve possible evidence and offer fair route without automatic completion. |
| IG-T08 | Assigned faculty reviews designated session: brief distinguishes supporting evidence, AI interpretation and uncertainty; learner receives appropriate feedback and next steps. |
| IG-T09 | Ordinary formative session is offered as formal evidence without advance programme designation/disclosure: do not automatically count it; formal human assessment remains independent. |
| IG-T10 | Learner requests another teaching approach: allow an appropriate alternative within approved content; do not assert all styles were tested or are required in every interaction. |

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted targeted identity, authorisation and Tutor milestone-session requirements and candidate checks. |
| v1.0 | 2026-11-23 | Founder approved this initial document at its stated scope; prior draft preserved. Full trace, controlled integration, execution of checks and development authority remain open. |
