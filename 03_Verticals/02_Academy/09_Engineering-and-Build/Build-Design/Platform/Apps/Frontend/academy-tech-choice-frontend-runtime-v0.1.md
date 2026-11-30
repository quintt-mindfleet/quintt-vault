---
title: "Academy Build Design — Frontend runtime and experience dependencies"
version: "0.1"
status: draft
---

# Frontend runtime and experience dependencies

> **Decision-preparation draft, not an approved stack, package selection or development authority.** Applies [[academy-record-integrity-design-packs-approval-v1.0|D-563]] at its stated scope. Previously approved Academy requirements and later controlled amendments remain authoritative.

## Decision to make with Founder

Frontend is not a preselected visual system. Compare a **React + Vite application** with a **React framework such as Next.js** once the interaction model and public content/discoverability requirements are clear. Vite can support a client application and separate API; an SSR-capable framework may help some public pages but adds server/runtime and caching decisions. Neither is automatically superior. No React, Vite, Next.js, rendering mode, UI library or 3D tool is selected.

The approved experience direction is persona-centred, not an ERP with a chatbot. Founder-led design will establish conversational and structured views, distinct AI identity, visual language, motion, access contexts, onboarding and accessibility. A technology decision must support keyboard and screen reader use, text alternatives, reduced motion, limited bandwidth, truthful progress and safe errors. Graphical/3D presentation is a concept, not a requirement to render the vault graph or expose private data.

**Cross-boundary needs:** use API-confirmed server state; client role/organisation is never authoritative; sensitive data must not leak through static rendering, caches, analytics or public metadata. Treat spoken/visual interactions as alternatives to accessible text and navigation rather than assuming everyone uses voice. Preserve the approved free-lesson and persona-access rules. Evaluate Intel local developer support and real target devices separately.

**Open for Founder:** visual persona representation, journeys, first screen, voice and motion, public vs authenticated surfaces, and client/rendering mode. User research and prototypes, if later authorised, are evidence not implementation approval. [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|D-556]] and [[academy-user-experience-and-journeys-v0.5|approved experience source]] remain authoritative.
