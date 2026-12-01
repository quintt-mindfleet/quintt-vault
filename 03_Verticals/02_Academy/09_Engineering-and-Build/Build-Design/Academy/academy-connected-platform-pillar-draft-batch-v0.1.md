---
title: "Academy Build Design — Connected Platform Pillar Draft Batch"
version: "0.1"
status: draft
---

# Connected Platform pillar draft batch

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Review basis:** eight connected draft groups cover the twelve approved module groupings below. They are early build-design drafts, not approval of detailed interfaces, a complete implementation blueprint, an executable test plan or authorisation to build. The Founder requested bulk drafting with recommendations using the approved experience mental model; retain all existing scope and safeguards. Frontend experience is reserved for active Founder participation. Requirements that remain genuinely open cannot be assumed away.

| Group | Modules | Draft | Cross-boundary focus |
|---|---|---|---|
| 1 | Auth | [[academy-build-auth-context-policy-v0.1|Identity, context and policy]] | Human/persona/service distinction; independent enforcement |
| 2 | Persona | [[academy-build-persona-work-orchestration-v0.1|Governed work and orchestration]] | Scoped lead/specialist handoffs, denial and result evidence |
| 3 | Curriculum | [[academy-build-curriculum-publishing-retrieval-v0.1|Publishing and retrieval]] | Reviewed versions, protected sources and file access |
| 4 | Learning | [[academy-build-learning-progress-experience-v0.1|Learning and progress]] | Entitlements, approved content, formal assessment separation |
| 5 | Organisations + Entitlements | [[academy-build-organisation-entitlement-lifecycle-v0.1|Organisations and entitlement lifecycle]] | Invitation and programme clocks, credit and eligibility |
| 6 | Payments + Communications | [[academy-build-payment-communications-recovery-v0.1|Payments, communications and recovery]] | Trustworthy evidence and non-atomic external outcomes |
| 7 | Assessment + Qualifications | [[academy-build-assessment-qualification-handoffs-v0.1|Assessment and qualification handoffs]] | Human assessment, versioned evidence and certificates |
| 8 | Governance + Support | [[academy-build-governance-support-safety-v0.1|Governance and support safety]] | Founder oversight, denial, pause, audit and sensitive support |

## Cross-module operation walk-throughs

### A. Sponsored invitation to eligible learning

1. An authenticated representative selects an organisation context. Auth independently checks authority; Organisations checks verification, payment approval, seat and entitlement selection.
2. Organisations issues/queues an invitation and starts the 168-hour validity clock. Communications receives a permitted event intent; delivery delays cannot reset the clock.
3. An eligible learner accepts before expiry, with the separate B2B account; Entitlements records the sponsored AG anchor. FDE bundle start is a later deliberate eligible act. A component failure remains visible and recoverable; no cross-account history transfer.
4. Learning asks Entitlements for current access and Curriculum for the appropriate published version. Persona access is separately checked. No persona or UI bypasses the free-preview and FDE prerequisites.

### B. Persona-led request and consequential action

1. A human asks Nex for an in-scope status. Auth checks the human, active context, Nex, purpose and target. Each tool/recipient has a separate scope check.
2. A bounded lead or function gathers permitted facts. If a required check fails, the protected action does not proceed. If an actual persona request is denied, preserve the denial and route via Nex to Founder under the existing foundation.
3. Nex reports what is confirmed, pending or unknown. Preparing an action is distinct from performing it; any required human decision and a fresh context check precede execution. Local recording cannot guarantee an external effect; reconcile the actual outcome.

### C. Learning to formal outcome

1. Learning tracks authorised progress against the correct published programme version; practice or percentage is not a pass.
2. Assessment records the submitted version and routes independently to a qualified human. For FDE, the human considers the project ZIP and recorded Professional Review together with the required actual relevant run/test.
3. Qualifications records the applicable outcome and certificate state. Programme access, progress, formal completion, qualification and certificate issuance are different facts with different authorities.

## Coverage and next action

These three scenarios expose dependencies but do not claim exhaustive journey coverage, approved technical schemas, passed tests or readiness. Next draft API/worker contracts, DB enforcement and transaction details, software/AI provider choices, full-scope trace, accessibility and test strategy. Identify actual unresolved business decisions (including FQP pre-start credit expiry, detailed recovery, provider and content rules) without reopening already approved requirements. Build-design and PMO work run in parallel; infrastructure is selected after requirements. Founder approval of the completed Tech PMO remains the development green flag.
