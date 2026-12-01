---
title: "Academy Local Development Design — Local application and worker profile"
version: "0.1"
status: draft
---

# Local application and worker profile

> **Current decision update:** [[academy-api-platform-repository-decision-v1.0|D-606]] decides the API remains inside Platform initially. Earlier open-status language below is historical; later extraction needs a separate decision.

**Draft authoring for BD-F03; not a setup instruction.** Sources: [[academy-application-operations-batch-v0.1]]; [[academy-worker-candidates-batch-v0.1]]; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves proposed completion criteria at working scope only. Earlier approved directions prevail.

**Purpose:** Model how the approved Platform `apps/{frontend,api,workers}`, modules and shared packages will collaborate locally without selecting a runtime, framework, ports, queue or separate service architecture. API separate-repository status remains unanswered; the approved current tree remains the baseline unless changed.

**Proposed future workflow:** After stack and manifest selection, define a synthetic local run profile for the frontend, API, worker and isolated PostgreSQL. Route browser requests through the approved local API boundary; do not expose credentials or accept client-supplied role claims as trusted context. Worker tasks use separately scoped execution identity and recheck authority; queueing is not proof of a provider action.

**Verification and recovery:** Record chosen runtime versions, commands, health checks and resource limits only after approval; use test doubles or deliberately disabled integration for external payments, model calls and notifications until separately authorised. If a required dependency or policy check is unavailable, report a safe local failure; never silently point a local app at production.

**Candidate evidence:** reproducible startup/shutdown on the reported Intel machine, scoped synthetic actor and worker checks, no outbound real-provider effects. Frontend appearance and interactions remain Founder-led and are not selected by this profile.

## Approval boundary

This is a candidate design, not a selected tool/version, verified machine state or authorisation to create repositories, install packages, run commands, change databases, use real data or deploy. Complete design and Tech PMO require Founder approval before development in a separate chat; release remains separate.
