---
title: "Academy — Record and Integrity Design Packs"
version: "0.1"
status: draft
---

# Record and integrity design packs — connected batch

Following [[academy-cross-domain-contract-packs-approval-v1.0|D-562]], these **eight logical data-design packs** expand 32 selected record groupings into minimum facts, ownership, scope, transaction and policy constraints, candidate checks and unresolved decisions. They supplement—not replace—the approved Level 4 logical data designs and later controlled amendments. They are not SQL, a final schema, exhaustive data coverage, executed tests or development authorisation.

| # | Data area | Pack |
|---|---|---|
| 1 | Identity / account / role | [[academy-build-data-identity-assignment-integrity-v0.1|Identity and assignment integrity]] |
| 2 | Organisation / invitation / seat | [[academy-build-data-organisation-invitation-integrity-v0.1|Organisation and invitation integrity]] |
| 3 | Order / payment / reconciliation | [[academy-build-data-payment-reconciliation-integrity-v0.1|Payment and reconciliation integrity]] |
| 4 | Entitlement / programme clocks | [[academy-build-data-programme-clocks-integrity-v0.1|Programme clock integrity]] |
| 5 | Removal credit / fractions | [[academy-build-data-credit-fractions-integrity-v0.1|Credit fraction integrity]] |
| 6 | Content / learning / assets | [[academy-build-data-content-learning-integrity-v0.1|Content and learning integrity]] |
| 7 | Persona / denial / oversight | [[academy-build-data-persona-safety-integrity-v0.1|Persona and safety integrity]] |
| 8 | Assessment / support / evidence | [[academy-build-data-assessment-support-integrity-v0.1|Assessment and support integrity]] |

## Design interpretation

- **R / C labels are conceptual:** required for the stated record or state / conditional. They do not approve SQL nullability, field names, data collection or a table per conceptual record.
- Establish trusted actor, scope, relationship, purpose and policy before operation. Enforce applicable PostgreSQL protections independently and separately check file, tool, API, service and privileged paths.
- Atomic local decisions cannot guarantee external payments, email, S3 or model effects. Correlation is not idempotency; preserve verified, pending, denied and uncertain outcomes accurately.
- Selected examples use synthetic fractions and scenarios. Candidate checks are **unexecuted** and do not establish legal, security or release assurance.

Pre-start FQP removal credit expiry, credit consumption race/value, detailed version transition and retention, role-template rollout, provider/model selection, physical schema and other listed questions remain open. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]] and [[academy-tech-pmo-executive-dashboard-v0.1|dashboard]] track working progress; the completed Tech PMO still needs Founder approval before development. Frontend design remains Founder-participatory; infrastructure choices follow design requirements.
