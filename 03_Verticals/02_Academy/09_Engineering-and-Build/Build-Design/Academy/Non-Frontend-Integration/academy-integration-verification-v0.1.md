---
title: "Academy — Verification design and evidence"
version: "0.1"
status: draft
---

# Verification design and evidence

**Existing PMO items advanced:** BD-F02. Sources: [[academy-build-cross-domain-verification-cases-v0.1]]; [[academy-synthetic-acceptance-batch-v0.1]]. Controlled authorities and later amendments prevail. This is a working design, not final design approval or implementation authority.

**Trace structure:** for each controlled requirement record source and version, concrete operation/invariant, owner, policy boundary, fixture, expected outcome, test level and evidence reference. A grouped L3 requirement or a linked test title is not proof of atomic coverage. Include negative controls as well as success paths; specify synthetic identities and resources, never production personal data in local fixtures.

**Candidate layers:** unit checks for clock and credit arithmetic and policy predicates; integration checks with real transaction boundaries for seat, credit and evidence races; API/worker contract checks for duplicate and uncertain outcomes; file/index checks for revocation; system checks for independent human assessment, certificate pending and support privacy. Record configuration, selected versions, actor/role and actual outcome so a pass is reproducible. Physical role bypass and restoration exercises need a dedicated environment and explicit authorisation.

**Gate semantics:** a proposed scenario is unexecuted until a test run produces reviewed evidence. A passing individual test does not approve a whole design or release. Defects and exceptions require owner, severity, disposition and retest evidence; mandatory requirements cannot be waived by an arbitrary passing percentage. Unexecuted cases: 168h boundary, 29-Feb annual expiry, two valid halves with independent expiries, persona denial, FC1–FC8 actual run/test, and direct database privilege bypass. Open: framework, test environment, fixtures and authorised acceptance owner.
