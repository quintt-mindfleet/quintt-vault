---
title: "Academy Dependency Plan — Compatibility, security and test toolchain plan"
version: "0.1"
status: draft
---

# Compatibility, security and test toolchain plan

**Decision preparation only.** [[academy-technical-options-batch-v0.1|Existing options]], [[academy-tech-dependency-candidate-register-v0.1|candidate metadata]], [[academy-retrieval-design-batch-v0.1|retrieval design]] and controlled requirements apply. Recommendations are comparison baselines, not approved technology, a version pin, a deployment, an installed dependency or authorisation to develop. No product tests or benchmarks have run. Verify compatibility, current support, security, legal terms and actual operating cost before selection.

## Candidate tools and evidence matrix
Evaluate Vitest for application-level tests and Playwright for eventual browser flows; neither substitutes for direct PostgreSQL, file, tool, worker, security, accessibility or human assessment checks. Frontend tools remain subject to the separate Founder-led experience discussion. Static analysis and format tooling are candidates, not proof of safety.

| Gate before selection / later implementation | Evidence needed | Failure disposition |
|---|---|---|
| Runtime compatibility | Supported Node/package versions, Intel macOS and Linux CI, native builds and required browser binaries; actual reproducible synthetic setup. | Block affected selection until resolved; no assumption from npm engine alone. |
| Contracts and unit | Valid/invalid input, stable error semantics, schema evolution and domain invariants. | Block affected integration; shared types alone insufficient. |
| Direct policy paths | Unauthorized direct DB, privileged roles, pooled context, storage object and persona tool use; tenant isolation. | Fail closed, investigate privilege bypass; do not claim all paths secure from one test. |
| Concurrency and recovery | Seat reservation, duplicate payment/notice, credit consumption, leases, crash and unknown provider outcomes. | No false success, duplicate effect or silent loss; repair/reconcile as designed. |
| Retrieval and lifecycle | Approved versus unapproved, protected key, withdrawal/index lag, restore quarantine and provider transfer. | No unauthorised content or metadata disclosure; retention/hold evidence reviewed. |
| Human and accessibility | Assigned independent assessment and review; keyboard, screen-reader and relevant assistive-tech evaluation once experience is designed. | Human judgement and accessibility issues remain open until reviewed; automation alone insufficient. |
| Operations and release | Logs and secret redaction, backup/restore, alert and incident ownership, environment separation. | Required release checks and actual evidence reviewed separately from design approval. |

A later run records test/fixture revision, environment and dependency versions, commands, expected vs observed result, evidence reference, issue disposition and authorised reviewer. Use synthetic data unless explicitly authorised otherwise. No checks have been executed; no coverage or quality percentage is claimed.
