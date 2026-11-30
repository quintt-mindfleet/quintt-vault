---
title: "Academy Technical Options — Frontend application and accessibility"
version: "0.1"
status: draft
---

# Frontend application and accessibility

**Decision-preparation draft** for DT-17, DT-19; expands [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] and [[academy-tech-dependency-candidate-register-v0.1|candidate dependency register]]. Comparisons are logical trade-offs, not verified vendor claims or selected products. Existing approved decisions and locked ADRs prevail.

| Option | Potential benefit | Cost or risk to evaluate |
|---|---|---|
| Client-rendered application with API | Clear application/API boundary and potentially simple interactive flows. | Loading, accessibility, search indexing and initial performance need deliberate design. |
| Server-rendered or hybrid framework | Can support server-driven/public pages and initial render. | More runtime/deployment complexity and cache/session/privacy hazards if poorly designed. |
| Primarily server-rendered progressive enhancement | Potentially simpler baseline interactions and accessible defaults. | Rich persona interactions and offline/streaming behaviour need careful evaluation. |

**Provisional evaluation direction:** compare against actual Founder-approved journeys and accessibility requirements before committing. React and Vite are candidates from the dependency register, not a selection; they do not imply a particular rendering architecture. Structured and persona-led routes both need explicit loading, denied, pending and unknown outcomes. Browser data cannot confer authority.

**Evidence before choosing:** Founder-reviewed journey prototypes, supported devices/browser matrix, keyboard/screen reader/reduced motion checks, perceived latency with real task assumptions, accessible error handling, bundle/deployment cost, security and Intel local support. Synthetic design evaluation is not an executed test result.

**Dependencies / hold:** detailed frontend design is Founder-led; onboarding fields/screens remain a separate signup/payment discussion. Stable versioned API contracts and approved frontend design precede implementation; no component library or visual design is selected.

## Approval boundary

Before selection, record the actual option versions, supported environments, evidence/date, trade-offs, costs, security/privacy, deciding authority, affected sources and controlled ADR or amendment as applicable. This brief authorises no installation, data use, development, testing, infrastructure or release.
