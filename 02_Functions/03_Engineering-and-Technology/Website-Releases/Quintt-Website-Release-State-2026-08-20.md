---
title: "VAULT PACKET A — ENGINEERING WEBSITE STATE"
type: engineering-release-record
status: living
version: v1.0
last_updated: 2026-08-20
owner: ctopod
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Website-Releases/Quintt-Website-Release-State-2026-08-20.md
tags: [engineering, website-release, freshness-indexed]
---

# VAULT PACKET A — ENGINEERING WEBSITE STATE

**Packet ID:** `ENG-CTOPOD-20260820-01-A`
**Addressed to:** Vault Agent
**Destination:** `02_Functions/03_Engineering-and-Technology/` and the Engineering-owned Website-Dev release record location
**Write mode:** Additive release/state record; do not edit `01_Canonical/`

## Intended record

Create an additive Markdown release record named:

```text
02_Functions/03_Engineering-and-Technology/Website-Releases/Quintt-Website-Release-State-2026-08-20.md
```

If `Website-Releases/` does not exist, create it only after the explicit-path assertion confirms that this is the approved Engineering function-local location. Do not infer or overwrite another folder.

## Record content

Quintuple’s public website was rebuilt around the governed narrative: Quintuple Technology is the company; MindFleet is the governance method/substrate; MindFleet Academy, Edu OS, and MindFleet Distributor OS are distinct operating/proof surfaces. The website must not represent MindFleet as a standalone commercial product.

The implementation corrected Edu OS from a Tamil-Nadu-government-schools-only description to an education operating system for **schools, colleges, and universities**. Academy is represented as the **completed, live first commercial product** with its public entry at `https://learn.quintt.co.in/`; Edu OS access remains a separate surface.

The P0 website release was committed and deployed to Fly.io app `quintt-web` in Mumbai (`bom`) at commit `e7e44a4`. The release included the Academy-first global CTA, Academy in the primary shell, Edu OS grouped under Platform, canonical www normalization, owned social asset replacement, and first-party analytics endpoint wiring. OpenCode evidence confirmed public checks for the homepage, Academy, Edu OS, Proof, robots, sitemap, owned social asset, analytics OPTIONS endpoint, and canonical domain behavior.

The P1.1 technical discoverability release was committed and pushed to `origin/main` at `dcf9910`. It includes shared Organization/SoftwareApplication/BreadcrumbList JSON-LD for the public entity surfaces, truthful sitemap `lastmod` values, a fail-closed IndexNow submission command, an IndexNow key-file endpoint gated by `INDEXNOW_KEY`, production security headers, and explicit `0.0.0.0:8080` container binding. Local lint, tests, build, sitemap, rendered Academy, schema, redirect, key-file, analytics, and header checks passed. Production Fly deployment and IndexNow submission remain pending OpenCode evidence at the time of this packet.

The website is technically public and live from the P0 release, but legal acceptance is not complete. The correct status is:

```text
LEGAL_ACCEPTANCE: BLOCKED_PENDING_APPROVED_TEXT
```

HTTP 200 responses from legal pages are not approval. The Fly binding warning is carried as a monitored hardening caveat until the P1.1 deployment verifies the explicit runtime binding.

The later visual redesign is intentionally deferred until the narrative spine, Academy-first funnel, P0 release, and P1.1 discoverability layer are stable. The Academy product walkthrough video is also deferred until an approved source video exists; no placeholder or fabricated demonstration is to ship.

## Source evidence

- Website repo commits: `88c3f3c`, `7e80b2c`, `e7e44a4`, `dcf9910`.
- P0 Fly release evidence: `deployment-01M0DMW19NTBJNE6MCWTH443FK`.
- Local verification record: `Docs/p1-1-verification-2026-08-20.md`.
- P1 audit record: `Docs/p1-seo-geo-aio-audit-2026-08-20.md`.
- Production release record: `Docs/production-release-inspection-2026-08-19.md`.

## Assertion gate

Expected target count before write: `0` for `Quintt-Website-Release-State-2026-08-20.md`. Abort before write if the count is not zero or if the destination is not approved by Engineering canon.
