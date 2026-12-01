---
title: "Academy Local Development Design — Synthetic fixtures and external-effect isolation"
version: "0.1"
status: draft
---

# Synthetic fixtures and external-effect isolation

**Draft authoring for BD-F03; not a setup instruction.** Sources: [[academy-synthetic-acceptance-batch-v0.1]]; [[academy-technical-options-test-evidence-v0.1]]; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves proposed completion criteria at working scope only. Earlier approved directions prevail.

**Purpose:** Provide a future isolated way to exercise candidate journeys with fictional identities, organisations, payments and evidence; none of the approved candidate specifications has run.

**Proposed future workflow:** Design a reproducible fixture manifest that identifies generation method, scenario/version, intended environment and reset boundary without real learners, real addresses, credentials or private assessment data. Use clearly marked synthetic users, relationships, published content, clocks and payment/notification outcomes. Separate fake remote adapters from real provider configuration and reject ambiguous environment selection.

**Verification and recovery:** Verify fixture creation/reset targets the explicitly approved disposable development environment and preserves the Founder’s existing PostgreSQL databases. Capture repeatable time and concurrency setup when selected; exercise success, denial, unavailable and uncertain paths without creating real external effects. If a fixture contains real personal data or a live credential, stop and follow the separately approved incident process rather than propagate it.

**Candidate evidence:** fixture provenance, environment identity, reproducible seed/reset, test revision, actual result and reviewer. Exact fixture generator, clocks, test tools and storage are unselected.

## Approval boundary

This is a candidate design, not a selected tool/version, verified machine state or authorisation to create repositories, install packages, run commands, change databases, use real data or deploy. Complete design and Tech PMO require Founder approval before development in a separate chat; release remains separate.
