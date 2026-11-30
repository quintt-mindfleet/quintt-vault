---
title: "Academy Build Design — API, Data and Verification Batch"
version: "0.1"
status: draft
---

# API, data and verification: connected build-design batch

**Draft for review, not an approved implementation plan.** This batch develops the [[academy-connected-platform-pillar-approval-decision-v1.0|D-557 approved working cohort]] into connected API, workers, contracts, data, verification and whole-scope trace proposals. It deliberately does not select a stack, provider, database service, package/version, executable migration or release. Existing locked requirements and newer controlled amendments continue to govern.

| Area | Draft | Key design dependency |
|---|---|---|
| API | [[academy-build-api-boundaries-operations-v0.1|Boundary and operation catalogue]] | Trusted context, policy, accurate outcomes, owning module |
| Workers | [[academy-build-workers-dispatch-recovery-v0.1|Dispatch and recovery]] | Recheck authority; remote effects and retries are not local atomic transactions |
| Packages | [[academy-build-cross-module-contracts-v0.1|Cross-module contracts]] | Semantic interfaces and compatible ownership before protocol choice |
| Database | [[academy-build-postgres-ownership-enforcement-v0.1|PostgreSQL ownership and enforcement]] | Independently enforced policy, privileged paths, transactions and synthetic data |
| Tests | [[academy-build-verification-strategy-v0.1|Verification and evidence strategy]] | Candidate negative, concurrency, human-review and recovery checks; unexecuted |
| Scope trace | [[academy-build-whole-scope-trace-v0.1|Whole-scope trace and dependencies]] | Map current sources without repeating closed grouped audits |

## Worked example: paid sponsored invitation

1. Authorised organisation representative requests an invitation. API constructs trusted context and Organisation checks verification, applicable payment approval, seat availability and selected entitlements. Entitlement checks remain independent.
2. A local transaction may record invitation/reservation and a communication dispatch intent together. Worker sends through an authorised provider; timeout or failed delivery does not silently reset invitation's 168-hour clock and is not evidence of delivery.
3. Learner accepts strictly before the exact expiry instant. A conditional state transition must prevent acceptance and expiry/cancellation from both winning and releasing/claiming the same seat twice; test, not assume, concurrency behaviour.
4. Sponsorship AG starts at acceptance, subject to applicable checks. Bundled FDE begins only when an eligible learner deliberately starts. Local audit and records do not themselves prove external email delivery or payment verification.

## Worked example: persona denial

Lumi requests a protected resource for a defined purpose. The independently enforced check denies the persona request. Access remains denied; preserve the individual event and route the minimised evidence via Nex to the Founder. A request-specific human decision cannot override independent privacy or access rules; re-evaluate current context before any authorised execution. The user may get a safe explanation, but a handoff to Pris is separately authorised, not mandatory for every refusal. A learner's question, missing context and an unavailable policy check are not automatically classified as a persona denial.

## Delivery planning

A provisional whole-scope dependency sequence is now held in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]]; the [[academy-tech-pmo-executive-dashboard-v0.1|dashboard]] reports the same sub-cluster states. This sequence is a planning draft, not a build order approved for execution. The Founder reviews and approves the completed Tech PMO before development. Detailed frontend remains a Founder-participatory design discussion; local and cloud infrastructure must follow the approved build requirements.
