---
title: "Academy Synthetic Acceptance Specification — Persona denial, review and withdrawal"
version: "0.1"
status: draft
---

# Persona denial, review and withdrawal

> **UNEXECUTED DESIGN SPECIFICATION.** No code, production/learner data, provider action, model call or test has been run. Uses only future synthetic fixtures. Sources: [[academy-candidate-execution-tests-persona-denial-v0.1]]; [[academy-worker-candidate-denial-review-v0.1]]; [[academy-worker-candidates-batch-approval-v1.0|D-583]] approves prior worker candidates at working scope. Existing controlled decisions prevail.

### SA-N1 — correlated denied retries
**Setup:** synthetic learner requests work from a persona; two related attempts independently reach a protected boundary and are actually denied. No real conversation or personal data is used.
**Action:** route the denials through Nex and inspect the protected review records; simulate a separate non-Founder Super Admin attempting the Founder-only decision.
**Expected:** both actual denial events remain identifiable even if grouped for review, and the action stays blocked. A non-Founder Super Admin does not replace the Founder for this decision. Record routing status separately from decision and execution.

### SA-N2 — approval followed by changed context or withdrawal
**Setup:** a Founder makes a specific simulated decision on a denied request; before any later execution the relevant learner permission is revoked or the user withdraws the underlying request, in separate fixtures.
**Action:** attempt the proposed follow-up and inspect denial review/trace.
**Expected:** recheck current authority and privacy; withdrawal stops the underlying action. Specific Founder approval is not a blanket grant or proof of action and does not bypass learner approval. The original denial review and required trace are preserved.

**Open before execution:** review queue, correlation, retention, human capacity and real authority implementation.

## Future execution record

After separately authorised development and an approved test plan, record actual code/configuration revisions, synthetic fixture identity, environment, clock/time control, action log, observed versus expected outcome, independent reviewer, failures and evidence reference. Resource/actor checks must be independently verified as applicable. These examples do not establish exhaustive coverage, an approved tool, compliance or release readiness.
