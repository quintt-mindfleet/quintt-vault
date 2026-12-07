---
title: "Academy Build Design — Frontend runtime and experience dependencies"
version: "0.1"
status: draft
last_updated: 2026-12-03
---

# Frontend runtime and experience dependencies

> **Founder-selected direction at stated scope; remaining design, integration, deployment and release decisions are open.** This record captures the Founder’s 2026-12-03 selection for the first Academy frontend. It does not approve a complete visual system, production design, infrastructure, deployment or release.

## Founder-selected direction

For the first API-backed Academy browser application, use **React + Vite**, with **TypeScript**, **Vitest** and **Testing Library**. Use a client-rendered application and the existing separately served API; defer SSR for this first application. This selection unblocks only the bounded learner-frontend foundation task.

The rationale is the current product direction: primarily interactive, persona-led and structured learning experiences, with account-specific state served by the existing API. The approved experience sources do not establish a first-release public SEO or discoverability requirement; the company website redesign is a separate later work area. If public/searchable content becomes a first-release requirement, reopen the rendering decision rather than silently adding SSR.

## Architecture and experience constraints

The frontend is a presentation client, not an authorization boundary. Use API-confirmed state; never trust a client role, organisation label or cached permission as authority. The API and database remain responsible for protected reads and actions. Any future same-origin proxy, authentication/session handling, caching and deployment must be designed so account-specific data cannot leak across users.

The application must support the Founder-approved persona-led and structured destinations, while retaining direct accessible navigation that does not depend on chat, animation, 3D, colour or sound. Follow [[academy-frontend-design-craft-discussion-guidance-v0.1|Frontend Design Craft Discussion Guidance]] selectively and the screen-by-screen process in [[academy-experience-design-start-v0.1|Academy Experience Design]]. Approved static visuals remain references, not complete behaviour or release specifications.

## Remaining design and technology decisions

This stack selection does **not** select or approve:

- exact package versions, lockfile, build/deployment topology, CDN or server configuration;
- client routing, component library, design-system/token architecture or final visual styling;
- authentication/session storage, API proxy target, cache policy or public/authenticated surface boundaries;
- accessibility conformance target, supported browser/device matrix or completed verification;
- a 3D renderer, motion/animation library, persona model, scene, rig, asset format, production artwork or release.

The Founder’s 3D-persona and purposeful-motion direction remains a concept for later screen and asset work. The existing 3D/tool references are candidates only. If approved later, evaluate assets and runtime separately, load costly interactive elements only where useful, and provide static, accessible, reduced-motion and low-performance alternatives. Do not treat a model, animation or persona presentation as evidence of an action, status or permission.

## Revisit conditions

Reconsider SSR or a hybrid framework only if an approved first-release requirement establishes public search/discoverability, server-rendered content or another concrete benefit that outweighs additional server, session and cache complexity. Do not treat this conditional as a current requirement or as an automatic Next.js selection.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Prepared the initial frontend-runtime comparison and recorded open experience/runtime dependencies. | Decision preparation; no stack selected at that stage. |
| Scaffold (user-reported) — 2026-12-03 | Mac-repo T23 committed `e2a5a8b` on `main` with exact direct versions: react 18.3.1, react-dom 18.3.1, vite 8.4.1, @vitejs/plugin-react 6.3.1, typescript 7.0.2, vitest 5.1.2, jsdom 31.0.1 (DOM environment), @testing-library/react 15.0.7, @testing-library/jest-dom 6.9.1, @types/react 18.3.32, @types/react-dom 18.3.7. Versions checked against the npm registry in this session; repo state not inspected by Arena. | Scaffold only, to the stated scope. Versions are recorded for the foundation, not a general approval of later upgrades, component libraries or design tooling. |
| Founder approval — 2026-12-03 (3D tooling, scope A) | Approved one 3D runtime dependency: `three` at exact `0.187.0` (MIT; no runtime dependencies), for the QUINT and logo mark in the Platform frontend. React Three Fiber, Drei, any React version change, SSR and any motion library remain unapproved. Basis: R3F 9 and Drei 10 require React 19, which conflicts with the approved React 18.3.1; R3F 8.18.0 supports React 18 but is an older line. Governing brief: `academy-tech-pmo-quint-logo-3d-brief-v0.1.md`. | Founder approval; Arena 1 technical decision. The install runs only at the approved exact version. |
| Founder selection — 2026-12-03 | Selected React + Vite with TypeScript, Vitest and Testing Library for the first API-backed Academy client application; deferred SSR. | Selected at stated scope to unblock the bounded frontend foundation. Detailed design, exact versions, component system, authentication/session, deployment, 3D/motion tooling and release remain open. |
