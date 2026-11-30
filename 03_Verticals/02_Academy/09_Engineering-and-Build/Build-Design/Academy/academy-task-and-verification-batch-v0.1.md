---
title: "Academy — Task and Verification Planning Batch"
version: "0.1"
status: draft
---

# Task and verification planning — connected batch

Following [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]], the Tech PMO register now includes a **provisional dependency-aware task sequence** and this batch includes eight candidate verification packs. Neither is approved for execution. Stack/provider options remain unselected; no test has run. This is planning for the whole approved scope, not a narrowed first slice.

| # | Verification group | Pack | Examples |
|---|---|---|---|
| 1 | Identity / role context | [[academy-candidate-execution-tests-identity-context-v0.1|Identity and context]] | Forged claims, reporting/privacy and persona role recommendations |
| 2 | Organisation / invitations | [[academy-candidate-execution-tests-invitation-v0.1|Invitations and seats]] | Last-seat contention and exact 168-hour edge |
| 3 | Payment / dispatch | [[academy-candidate-execution-tests-payment-dispatch-v0.1|Payment and dispatch]] | Forged provider event, uncertain charge and delivery evidence |
| 4 | Entitlement / credit | [[academy-candidate-execution-tests-entitlement-credit-v0.1|Clocks and credits]] | Separate start anchors, exact thresholds and independent half expiries |
| 5 | Curriculum / learning | [[academy-candidate-execution-tests-curriculum-learning-v0.1|Learning and retrieval]] | Published versions, free preview, account isolation and protected assets |
| 6 | Persona / denial | [[academy-candidate-execution-tests-persona-denial-v0.1|Persona and Founder review]] | Scoped tool access, denial retention, approval and uncertainty |
| 7 | Assessment / qualifications | [[academy-candidate-execution-tests-assessment-v0.1|Independent assessment]] | Human outcome, relevant actual run/test and certificate distinction |
| 8 | Support / safety | [[academy-candidate-execution-tests-support-safety-v0.1|Support and recovery]] | Sensitive access, protected trace, pause and Founder-approved restart |

The **32 scenarios are unexecuted**, use synthetic fixtures conceptually and are selected examples, not an exhaustive acceptance suite. Each requires exact source/version mapping, test tooling, environment, ownership, actual result and evidence before it can support a delivery or release decision. Direct PostgreSQL, privileged, file, service and tool paths require independent verification, not just API tests.

The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]] remains the single proposed task sequence and detailed status source; the [[academy-tech-pmo-executive-dashboard-v0.1|executive dashboard]] reports categories and progress. Founder-led detailed frontend design, unresolved business choices, stack/packages, local/cloud requirements and full task coverage remain to be completed. Development starts only after completed Tech PMO approval; production and release have separate gates.
