---
title: "Academy Technical Options — Test tools, evidence and accessibility"
version: "0.1"
status: draft
---

# Test tools, evidence and accessibility

**Decision-preparation draft** for DT-02, DT-20; expands [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] and [[academy-tech-dependency-candidate-register-v0.1|candidate dependency register]]. Comparisons are logical trade-offs, not verified vendor claims or selected products. Existing approved decisions and locked ADRs prevail.

| Option | Potential benefit | Cost or risk to evaluate |
|---|---|---|
| Small integrated test toolchain plus browser automation | Consistent developer workflow across unit, integration and browser checks. | Shared harness can hide environmental limitations; direct DB, file and privileged cases need independent paths. |
| Separate purpose-specific tools | Can use specialised database, accessibility and security capabilities. | More dependencies, version coordination and skill requirements. |
| Primarily manual review | Useful for human assessment, accessibility and qualitative experience. | Cannot substitute for repeatable concurrency, privilege and recovery verification. |

**Provisional evaluation direction:** combine repeatable automated checks with appropriate human review; Vitest and Playwright are candidates, not approved selections. Design evidence to identify code/config revision, synthetic fixture, environment, expected and actual outcome, reviewer and failure disposition. Protect results and avoid real learner data in ordinary fixtures.

**Evidence before choosing:** Intel local and CI/browser binary support, licence/security and maintenance, direct database/object/worker coverage, accessibility with assistive technology, deterministic time and controlled concurrent execution, evidence export/retention. No test has run.

**Dependencies / hold:** approved test plans, environments and fixture boundaries; mandatory failing controls block affected release. Optional external assurance remains deferred, not a waiver of required human assessment or legal duties.

## Approval boundary

Before selection, record the actual option versions, supported environments, evidence/date, trade-offs, costs, security/privacy, deciding authority, affected sources and controlled ADR or amendment as applicable. This brief authorises no installation, data use, development, testing, infrastructure or release.
