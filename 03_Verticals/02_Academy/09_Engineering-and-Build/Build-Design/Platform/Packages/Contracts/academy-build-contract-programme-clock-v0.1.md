---
title: "Academy Contract Pack — 04 — Programme validity and eligibility contract pack"
version: "0.1"
status: draft
---

# 04 — Programme validity and eligibility contract pack

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

> **Working contract pack, not a final protocol or permission to build.** Applies [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] at its stated scope. Fields are logical references, not a selected schema; candidate checks are unexecuted. Approved source requirements and later controlled decisions govern.

**Source anchors:** [[academy-build-entitlement-credit-operation-record-policy-trace-v0.1]], [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0]], [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]].

| Candidate operation | Request facts (untrusted until checked) | Trusted facts and owner checks | Proposed factual result | Guard / atomicity |
|---|---|---|---|---|
| Establish direct AG clock | programme/version and verified payment evidence reference | actual purchase-time evidence and current eligibility context | programme clock ref with one-year period, or pending human review if unverified | direct AG including bundle anchors to actual purchase time; do not equate entitlement activation with clock |
| Establish sponsored AG clock | accepted invitation and sponsored learner account | valid acceptance event and verified membership/seat | programme clock ref with start at learner acceptance | organisation purchase and issue of invitation do not start this learner AG clock |
| Initiate bundled FDE | explicit eligible learner initiation + FDE programme reference | verified full AG completion including formal requirements; certificate may be pending | record deliberate start and one-year period once, or unmet/unknown eligibility | free preview and merely opening a paid activity do not substitute for selected deliberate start |
| Initiate paid FQP | candidate deliberate FQP initiation and role-pathway reference | AG or FDE FQP eligibility as applicable and actual offer/access | record FQP start and one-year period once or pending eligibility | invitation acceptance or purchase alone is not start; qualification and role assignment remain separate |

## Cross-boundary and verification notes

Annual period uses same date/time next year, Feb 29 → Feb 28 in a non-leap year. Preserve separate AG/FDE clocks. Candidate cases: unknown purchase evidence, sponsor acceptance, FDE preview, certificate pending, FQP ineligibility and clock anniversary. Timezone display, exact programme-expiry inclusivity and event evidence mechanisms remain open.

The contract is transport-neutral; authentication context is constructed server-side and each downstream data, file, tool and action boundary is separately enforced. Local transactions cannot guarantee external effects. Trace correlation does not provide idempotency. No package, physical schema, provider, developer sequence, test result or release is selected here.
