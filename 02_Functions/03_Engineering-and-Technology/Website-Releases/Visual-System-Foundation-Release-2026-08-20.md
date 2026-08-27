---
title: "Quintuple Website — Visual System Foundation Release"
type: engineering-release-record
status: living
version: v1.0
last_updated: 2026-08-20
owner: ctopod
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Website-Releases/Visual-System-Foundation-Release-2026-08-20.md
tags: [engineering, website-release, freshness-indexed]
---

# Quintuple Website — Visual System Foundation Release

**Date:** 2026-08-20  
**Function:** Engineering & Technology  
**Repository:** `quintt-mindfleet/quintt`  
**Branch:** `main`  
**Commit:** `fc6650e7f8bb45271a21c9354c410d297ddb6a75`  
**Status:** Approved, pushed to GitHub, pending Fly.io deployment

## Release scope

This release is the first approved visual-design foundation following the completed narrative and funnel work. It preserves all approved product positioning, programme details, proof disclosures, routes, CTA destinations, analytics, SEO, and technical discoverability behavior.

The release includes the user-approved homepage split-composition hero using the supplied governed-system visual asset at:

```text
public/design-handoff/q-01-governed-system-hero.png
```

The homepage hero now presents the narrative in a two-part composition: the governed-system thesis and CTA on the left, and the capability-to-recorded-state visual on the right. A restrained hover treatment and a high-contrast `Capability → Recorded state` label make the visual mechanism legible without introducing an unsupported animation claim.

## Shared visual-system changes

The Phase 1 typography and shell foundation is included through Space Grotesk display typography, Manrope body typography, IBM Plex Mono system labels, strengthened dark-mode tokens, glass surfaces, reduced-motion-safe utilities, and the glassmorphism navbar.

The reusable component pass updates `FeatureGrid` and `EvidenceBlock` through a shared `premium-surface` treatment. Cards and evidence surfaces now use controlled radial light, top-edge signal lines, clearer depth, tone-aware accent borders, stronger hover elevation, focus-within treatment, and reduced-motion-safe transitions. Image evidence frames receive stronger framing and hover elevation without changing their disclosures or claims.

## Verification

The following gates passed before commit and push:

- ESLint
- Vitest: 18 tests across 8 files
- Production build using bounded Node heap
- `git diff --check`
- Homepage hero asset integrity: PNG, 1536×1024
- Homepage SSR marker verification
- Existing narrative and funnel markers preserved
- Remote `main` verified at `fc6650e7f8bb45271a21c9354c410d297ddb6a75`

The website working tree retains four pre-existing untracked audit documents under `Docs/`; these were intentionally excluded from the visual release commit.

## Deployment state

This release has not yet been deployed to Fly.io. The prior production release remains the live baseline until OpenCode deploys and verifies commit `fc6650e7f8bb45271a21c9354c410d297ddb6a75`.

Required hosted checks should cover the homepage hero, shared navbar, Proof evidence cards, Academy programme cards, Edu OS cards, dark/system surfaces, responsive behavior, and preservation of the existing P1.1 route, schema, sitemap, robots, security-header, canonical, and analytics checks.

## Governance boundary

This is a function-local Engineering release record. No change was made to `01_Canonical/`. Any elevation of the visual system into canonical brand/design doctrine remains a proposal matter for Strategy & Capital.
