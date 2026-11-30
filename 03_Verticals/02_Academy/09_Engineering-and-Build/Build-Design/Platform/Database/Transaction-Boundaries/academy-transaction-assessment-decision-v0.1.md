---
title: "Academy Logical Transaction Boundary — Submission, human decision and certificate"
version: "0.1"
status: draft
---

# Submission, human decision and certificate

**Scope:** selected logical design for DT-13, DT-14; sources [[academy-walkthrough-assessment-isolation-v0.1]]; [[academy-build-data-assessment-support-integrity-v0.1]] and [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]]. Controlled requirements prevail. This is not a physical schema, approved isolation strategy or executable instruction.

**Operation and authority:** an eligible learner submits the relevant versioned evidence; an assigned authorised independent human reviewer evaluates it and records the formal decision. FDE FC1–FC8 requires ZIP and recorded Professional Review considered together, plus an actual relevant run/test.

**Logical invariant:** submission, human decision, programme completion, qualification, certificate and operational role assignment are distinct facts. A progress event, AI suggestion or uploaded file is not a pass. Protected assessor materials do not enter ordinary teaching knowledge; object access is checked independently.

**Proposed local commit boundary:** record a human decision with reviewer authority, applicable standard/version, evidence references and attribution as a coherent local outcome. Completion and certificate issuance are separate governed transitions; remote file storage or certificate delivery cannot be included in a claimed database-atomic commit. Keep evidence version stable for the decision while permitting controlled corrections with lineage.

**Race/recovery:** if assignment changes or permission is revoked before decision, recheck current authority and prevent unauthorised outcome. Duplicate submission or decision requests must not silently create conflicting current decisions; a correction or appeal needs the later-approved authorised process. An authorised pre-expiry submission can be reviewed later under applicable rules; no invented deadline.

**Candidate checks / open:** missing run/test, unassigned reviewer, revoked reviewer, changed object, duplicate decision and certificate delivery uncertainty. Define correction, assignment, evidence verification and release procedures; cases unexecuted.

## Common design boundary

No cross-repository, provider or file system effect is presumed atomic with PostgreSQL. Exact ownership, approved authority, schema, isolation/ordering, recovery, test criteria and ADR decisions must be finalised in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. Candidate checks have not run. No development, services or release is authorised.
