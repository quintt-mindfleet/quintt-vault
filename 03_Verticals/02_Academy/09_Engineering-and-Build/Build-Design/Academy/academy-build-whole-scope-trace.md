---
title: "Academy Build Design — Whole-scope trace and design dependencies"
version: "0.1"
status: draft
---

# Whole-scope trace and design dependencies

> **Working draft, not approved design or implementation.** This expands the D-557 working-design cohort and prior approved requirements. It does not authorise code, services, database changes, test execution, production data or release. All candidate tests are unexecuted.

## Status and method

This is a draft navigation and coverage map, **not an exhaustive requirements audit**. The existing Level 3 184 grouped C baseline and Level 4 first-pass closeout remain accepted only at their respective scopes; neither proves atomic or build completeness. Trace the approved sources and genuine later changes to build design, interfaces, verification and PMO sequence without reopening previously accepted work solely to repeat an audit. Missing detail or conflict is an explicit dependency, not an invented requirement.

| Scope cluster | Principal source / working design | Technical destinations | Remaining trace |
|---|---|---|---|
| Identity, people, organisations | [[academy-authorization-architecture]], [[academy-build-auth-context-policy]] | API, Auth, Organisations, DB, policy verification | Trusted context and privilege path; concrete operations and data constraints. |
| Programme, eligibility, clocks, credit | [[academy-organisation-programme-entitlement-detailed-specification]], [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]] | Organisations, Entitlements, Payments, API, Workers | Pre-start FQP removal expiry, event evidence, exact consumption race and relevant terms. |
| Curriculum and learning | [[academy-learning-experience-architecture]], [[academy-build-curriculum-publishing-retrieval]] | Curriculum, Learning, Persona, DB and files | Content/source lineage, authorised retrieval, index and provider design. |
| Assessment, qualification, faculty | [[academy-build-assessment-qualification-handoffs]], [[academy-data-design-assessment-qualification]] | Assessment, Qualifications, API, assets | Evidence and independent human reviewer workflow. |
| Persona, safety, oversight, support | [[academy-persona-foundation-architecture]], [[academy-pre-product-experience-and-quint-oversight-decision]] | Persona, Governance, Support, Auth, Workers | Each task/tool permission, actual denial, scope, human decisions and pause/restart. |
| Payments and communications | [[academy-communications-business-event-review-bulk]], [[academy-build-payment-communications-recovery]] | Payments, Communications, Workers, API | External reconciliation, provider and template choices, notifications. |
| Experience and accessibility | [[academy-user-experience-and-journeys]], [[academy-pre-product-experience-and-quint-oversight-decision]] | Frontend, API, modules, testing | Founder-led detailed design, assistive and reduced-motion experience; onboarding remains separate. |
| Operations, privacy, tests and release | [[academy-test-and-readiness-gate-plan]], [[academy-build-governance-support-safety]] | Platform tooling/tests, Infra, Tech PMO | Full-scope applicable obligations, environment, evidence and independent release gates. |

## Next decisions and checks

Complete operation-to-record/policy/evidence mappings and dependent state transitions, review the real source versions, and track any uncovered item as a delta; resolve cross-module access, package versions and provider risks before approving implementation. Coordinate local/AWS infrastructure requirements only after the build requirements have been developed. This map is a planning aide and does not approve deployment, expert review results, testing or development.
