---
title: "Academy Build Design — Verification tooling and evidence decision preparation"
version: "0.1"
status: draft
---

# Verification tooling and evidence decision preparation

> **Decision-preparation draft, not an approved stack, package selection or development authority.** Applies [[academy-record-integrity-design-packs-approval-v1.0|D-563]] at its stated scope. Previously approved Academy requirements and later controlled amendments remain authoritative.

## Decision to make

If the TypeScript candidate is selected, **Vitest** is one candidate for module/contract tests and **Playwright** one candidate for cross-browser UI and accessibility-supporting checks. Equivalent alternatives remain possible; neither tool alone establishes accessibility, security, legal compliance or an independent human assessment. Do not choose tools before their runtime/platform and cross-module responsibilities are confirmed.

| Check type | Evidence to plan | Independent boundaries |
|---|---|---|
| Module / contract | Deterministic examples and errors against requirement/version | DB and file authority still require their own tests. |
| Database and isolation | Real PostgreSQL with authorised synthetic fixtures; actor and worker roles, pool reset, owner/BYPASSRLS paths | Privileged/direct DB paths cannot be assumed safe from API tests. |
| Concurrency / recovery | Last seat, acceptance at expiry, half-credit consumption, provider timeout and duplicate dispatch | Remote effects and local transactions are distinct. |
| Persona / privacy | Scoped tool calls, prompt injection, actual denial → Nex → Founder, pause/restart, minimal trace | Human decision and independent access enforcement are not model behaviour alone. |
| Experience / accessibility | Founder-reviewed journeys plus keyboard, screen-reader, reduced motion, supported devices and error states | Automated checks do not replace human usability/accessibility assessment. |
| Release / recovery | Restore, data boundaries, policy after migration, operational and human-review evidence | Tests are not automatically release permission. |

Use [[academy-build-cross-domain-verification-cases-v0.1|candidate verification cases]] as unexecuted inputs. Define reproducible environment, fixture ownership, CI, evidence retention, failure triage and sign-off later. Optional independent external assurance remains deferred under D-550 without waiving applicable duties or independent human assessment.
