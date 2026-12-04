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

**Founder selection (2026-12-03):** React + Vite is selected for the first API-backed Academy client application, with TypeScript, Vitest and Testing Library; SSR is deferred. See [[academy-tech-choice-frontend-runtime-v0.1|the runtime decision record]] for scope and rationale. This does not select a hosting topology, component library, design system, authentication/session method, or 3D/motion tooling. Structured and persona-led routes still need explicit loading, denied, pending and unknown outcomes. Browser data cannot confer authority.

**Evidence still required for detailed design/build:** Founder-reviewed screen journeys, supported device/browser matrix, keyboard/screen-reader/reduced-motion checks, perceived latency against real task assumptions, accessible error handling, bundle/deployment cost, security/privacy and Intel local support. The stack choice itself is not an executed compatibility, accessibility, security or performance test.

**Dependencies / hold:** detailed frontend design remains Founder-led; onboarding fields/screens are a separate discussion. Stable versioned API contracts and screen-specific decisions remain necessary before integration. No component library or final visual design is selected.

## Approval boundary

The runtime direction is selected at stated scope. Exact option versions, supported environments, compatibility evidence, costs, security/privacy, affected source updates and controlled architecture changes remain to be recorded as applicable. This brief does not itself authorise installation, infrastructure, deployment or release; the separately authorised foundation task remains bounded to its own scope.
