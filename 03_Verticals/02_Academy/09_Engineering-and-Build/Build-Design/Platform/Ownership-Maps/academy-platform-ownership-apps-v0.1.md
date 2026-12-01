---
title: "Academy Platform Ownership Map — Application entry points"
version: "0.1"
status: draft
---

# Application entry points

> **Current decision update:** [[academy-api-platform-repository-decision-v1.0|D-606]] decides the API remains inside Platform initially. Earlier open-status language below is historical; later extraction needs a separate decision.

**Proposed responsibility map**, not a code tree creation instruction. Sources: [[academy-application-operations-batch-v0.1]]; [[academy-worker-candidates-batch-v0.1]]; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope only. Approved logical repository structure and controlled decisions prevail.

| Approved location / boundary | Candidate responsibility | Must not infer | Open design or future verification |
|---|---|---|---|
| `apps/frontend` | Founder-approved user interactions, accessible presentation and requests to permitted application interfaces. | Cannot grant authority through hidden controls, client-supplied roles or persona text; must not expose credentials. | Founder-led detailed frontend, onboarding and technology remain open; check keyboard, screen reader and truthful pending/unknown states later. |
| `apps/api` | Accept untrusted requests, establish trusted server context and route to authorised domain operations. | Not an alternative source of business rules or permission to bypass module and database/file/tool checks. | API separate-repository status remains unanswered; current approved baseline places it here unless separately changed. |
| `apps/workers` | Execute authorised bounded background work and report actual local/remote outcome. | Queue receipt does not prove provider success, delivery, human approval or current requester authority. | Recheck authority after delays; test retries, uncertainty and protected trace later. |
| Shared app boundary | Use versioned `packages/contracts` and independently owned domain capabilities; expose minimum facts. | Do not couple a frontend role label or worker credential to blanket cross-module access. | Protocol, component libraries, runtime, queue and deployment topology remain open. |

## Boundary

Locations are logical placements in the proposed Platform repository, not claims that code, services or folders currently exist. A folder is not a security boundary, separate deployment or standalone repository. Exact internal files, contracts, schema, versions, policies and test cases need approval; no development, test execution or data use is authorised.
