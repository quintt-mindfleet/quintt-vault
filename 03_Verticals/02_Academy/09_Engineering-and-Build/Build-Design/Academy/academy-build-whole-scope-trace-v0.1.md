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
| Identity, people, organisations | [[academy-authorization-architecture-v1.5]], [[academy-build-auth-context-policy-v0.1]] | API, Auth, Organisations, DB, policy verification | Trusted context and privilege path; concrete operations and data constraints. |
| Programme, eligibility, clocks, credit | [[academy-organisation-programme-entitlement-detailed-specification-v2.5]], [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]] | Organisations, Entitlements, Payments, API, Workers | Pre-start FQP removal expiry, event evidence, exact consumption race and relevant terms. |
| Curriculum and learning | [[academy-learning-experience-architecture-v1.2]], [[academy-build-curriculum-publishing-retrieval-v0.1]] | Curriculum, Learning, Persona, DB and files | Content/source lineage, authorised retrieval, index and provider design. |
| Assessment, qualification, faculty | [[academy-build-assessment-qualification-handoffs-v0.1]], [[academy-data-design-assessment-qualification-v1.1]] | Assessment, Qualifications, API, assets | Evidence and independent human reviewer workflow. |
| Persona, safety, oversight, support | [[academy-persona-foundation-architecture-v1.0]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0]] | Persona, Governance, Support, Auth, Workers | Each task/tool permission, actual denial, scope, human decisions and pause/restart. |
| Payments and communications | [[academy-communications-business-event-review-bulk-v1.0]], [[academy-build-payment-communications-recovery-v0.1]] | Payments, Communications, Workers, API | External reconciliation, provider and template choices, notifications. |
| Experience and accessibility | [[academy-user-experience-and-journeys-v0.5]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0]] | Frontend, API, modules, testing | Founder-led detailed design, assistive and reduced-motion experience; onboarding remains separate. |
| Operations, privacy, tests and release | [[academy-test-and-readiness-gate-plan-v1.1]], [[academy-build-governance-support-safety-v0.1]] | Platform tooling/tests, Infra, Tech PMO | Full-scope applicable obligations, environment, evidence and independent release gates. |

## Next decisions and checks

Complete operation-to-record/policy/evidence mappings and dependent state transitions, review the real source versions, and track any uncovered item as a delta; resolve cross-module access, package versions and provider risks before approving implementation. Coordinate local/AWS infrastructure requirements only after the build requirements have been developed. This map is a planning aide and does not approve deployment, expert review results, testing or development.
