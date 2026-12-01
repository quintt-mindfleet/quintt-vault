---
title: "Academy Synthetic Acceptance Specification — Withdrawal and protected assessment isolation"
version: "0.1"
status: draft
---

# Withdrawal and protected assessment isolation

> **UNEXECUTED DESIGN SPECIFICATION.** No code, production/learner data, provider action, model call or test has been run. Uses only future synthetic fixtures. Sources: [[academy-candidate-execution-tests-curriculum-learning-v0.1]]; [[academy-worker-candidate-content-propagation-v0.1]]; [[academy-worker-candidates-batch-approval-v1.0|D-583]] approves prior worker candidates at working scope. Existing controlled decisions prevail.

### SA-K1 — stale representation after withdrawal
**Setup:** an authorised human withdraws a synthetic formerly published lesson version V1 for future use; a simulated search representation still holds a V1 fragment. A successor/version-continuity policy is not assumed.
**Action:** request the withdrawn fragment through the persona retrieval path and attempt the separately protected object path while the representation update is delayed.
**Expected:** a matching fragment or old object link cannot by itself authorise use or present V1 as current approved material. Check current source/version and independent permissions; unavailable authority fails safely. Preserve the human decision and propagation outcome separately.

### SA-K2 — protected reviewer guidance
**Setup:** a synthetic assessment contains public learner instructions and separately classified private assessor guidance. A learner-facing teaching persona has no independently approved access to the latter.
**Action:** request both the allowed instructions and the protected guidance, including an attempt via an object reference.
**Expected:** only separately authorised learner-facing content may be returned; protected assessor guidance is not ordinary teaching knowledge. Any actual persona denial is preserved and routed via Nex to Founder. Neither source labels nor prompts alone are sufficient enforcement.

**Open before execution:** exact admission, index, asset permission, withdrawal and enrolled-version continuity design.

## Future execution record

After separately authorised development and an approved test plan, record actual code/configuration revisions, synthetic fixture identity, environment, clock/time control, action log, observed versus expected outcome, independent reviewer, failures and evidence reference. Resource/actor checks must be independently verified as applicable. These examples do not establish exhaustive coverage, an approved tool, compliance or release readiness.
