---
title: "Academy Synthetic Acceptance Specification — Current context and independent resource checks"
version: "0.1"
status: draft
---

# Current context and independent resource checks

> **UNEXECUTED DESIGN SPECIFICATION.** No code, production/learner data, provider action, model call or test has been run. Uses only future synthetic fixtures. Sources: [[academy-candidate-execution-tests-identity-context-v0.1]]; [[academy-access-examples-batch-v0.1]]; [[academy-worker-candidates-batch-approval-v1.0|D-583]] approves prior worker candidates at working scope. Existing controlled decisions prevail.

### SA-A1 — revocation during delayed execution
**Setup:** synthetic user U has Organisation A membership and an authorised queued operation; revoke the relevant membership before protected execution. Organisation B and a personal account are separate fixtures.
**Action:** execute the queued operation with its original request reference and current trusted policy context; attempt a direct protected resource path as well.
**Expected:** the revoked A relationship cannot authorise the delayed protected action or a direct database/file/tool path. Do not expose B or personal data. Record source/version and denial or unavailability accurately; a failed required check is not an allow.

### SA-A2 — reporting and role recommendation
**Setup:** synthetic manager M and reportee R have a reporting relationship but no separate permission to each other’s private communications; a persona recommends a role for R.
**Action:** request M’s private conversation as R; inspect R’s permissions before and after a separately authorised human assigns an approved role template.
**Expected:** reporting alone does not expose M’s private communications or all permissions. The persona recommendation alone grants nothing; an authorised assignment applies the template’s standard policies only within existing scope and restrictions.

**Open before execution:** specific delegation matrix, identity/policy implementation and independently controlled DB/file/tool test paths.

## Future execution record

After separately authorised development and an approved test plan, record actual code/configuration revisions, synthetic fixture identity, environment, clock/time control, action log, observed versus expected outcome, independent reviewer, failures and evidence reference. Resource/actor checks must be independently verified as applicable. These examples do not establish exhaustive coverage, an approved tool, compliance or release readiness.
