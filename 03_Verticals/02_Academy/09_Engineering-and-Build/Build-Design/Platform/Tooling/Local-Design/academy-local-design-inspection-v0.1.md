---
title: "Academy Local Development Design — Local inspection, logs and evidence"
version: "0.1"
status: draft
---

# Local inspection, logs and evidence

**Draft authoring for BD-F03; not a setup instruction.** Sources: [[academy-quality-privacy-v0.1]]; [[academy-quality-integrity-v0.1]]; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves proposed completion criteria at working scope only. Earlier approved directions prevail.

**Purpose:** Give the Founder and assistant a comprehensible future way to inspect synthetic state and distinguish a running process, an intended event, a verified outcome and an error—without granting blanket database or conversation access.

**Proposed future workflow:** Define which app/API/worker health and domain states can be inspected by each authorised role, using safe structured logs and a scoped pgAdmin connection where appropriate. Correlate synthetic request, local event and relevant worker outcome with protected evidence; do not equate provider acceptance with delivery or a database row with human approval.

**Verification and recovery:** Check that logs and screenshots contain neither credentials nor unnecessary private material and that a role cannot read protected rows simply because an admin tool is present. An operator must be able to identify environment and actual source revision before diagnosing errors. If log/trace required for protected work is unavailable, fail safely under the approved policy; do not suppress a persona denial.

**Candidate evidence:** synthetic log samples, scoped account/role test, observed state and reviewer; storage, retention, logging library, trace policy and diagnostic commands remain open.

## Approval boundary

This is a candidate design, not a selected tool/version, verified machine state or authorisation to create repositories, install packages, run commands, change databases, use real data or deploy. Complete design and Tech PMO require Founder approval before development in a separate chat; release remains separate.
