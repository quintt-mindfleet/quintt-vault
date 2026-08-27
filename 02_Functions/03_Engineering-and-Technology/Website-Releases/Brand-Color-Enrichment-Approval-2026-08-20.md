---
title: "Quintt Website Brand-Color Enrichment Release"
type: engineering-release-record
status: living
version: v1.0
last_updated: 2026-08-20
owner: ctopod
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Website-Releases/Brand-Color-Enrichment-Approval-2026-08-20.md
tags: [engineering, website-release, freshness-indexed]
---

# Quintt Website Brand-Color Enrichment Release

**Date:** 2026-08-20
**Function:** Engineering & Technology
**Project:** Engineering / ctopod
**Website repository:** `quintt-mindfleet/quintt`
**Website commit:** `f5c54b9808becfee04b150580bf8fef4185441cb`
**Status:** Approved by Founder; verified on local preview; pushed to GitHub `main`; pending Fly.io promotion through OpenCode

## Scope

The approved visual increment completes the whole-site brand-color enrichment pass on top of the narrative, funnel, SEO/GEO/AIO, typography, dark-mode foundation, glassmorphism shell, split-composition homepage hero, and responsive Academy proof gallery already present in the website repository.

The objective was to move the public site away from an overly neutral black/white/grey treatment while preserving the governed-system tone, content hierarchy, accessibility, reduced-motion behavior, and the existing Academy-first conversion funnel. The pass introduces a deliberate product identity system rather than decorative color usage.

| Brand role | Website treatment |
|---|---|
| **Amethyst** | Intelligence, MindFleet substrate, primary interactive emphasis, selected states, hero and platform accents |
| **Topaz** | Governance signal, approval, Academy programme action, CTA surfaces, and important proof markers |
| **Verdant** | Edu OS, institutional trust, stable system state, and education-platform surfaces |
| **Graphite / Platinum** | Structural background, typography, framing, contrast, and restrained premium foundation |

## Implementation surface

The color hierarchy is defined through the shared design tokens in `src/index.css` and applied across the canonical navigation shell, CTA bands, feature grids, evidence blocks, Academy proof surfaces, platform identity surfaces, section labels, metrics, diagrams, and other reusable primitives. The approved homepage split composition remains intact, including the governed-system hero visual and the `Capability → Recorded state` framing.

No narrative, route, pricing, CTA destination, evidence claim, legal text, or backend behavior was changed in this increment. The Academy funnel continues to point programme learners to `https://learn.quintt.co.in/`; Edu OS remains the free institutional platform for schools, colleges, and universities; the ₹2,500 + GST amount remains the Governance-First Programme fee rather than a platform fee.

## Verification gate

The following checks passed after approval:

| Gate | Result |
|---|---|
| `npm ci` | Passed |
| `npm run lint` | Passed |
| `npm run test -- --run` | Passed; 18 tests across 8 files |
| `npm run build` | Passed |
| `npm run sitemap:generate` | Passed |
| `git diff --check` | Passed |
| Public preview route render | Passed on homepage and route surface inspection |
| Founder visual review | Approved |

The repository was confirmed clean and aligned with `origin/main` after verification. No uncommitted website changes remained at the time of this record.

## Promotion boundary

The implementation is **not deployed to Fly.io by Brain**. The next action is OpenCode promotion of the verified `main` commit to the configured Fly.io Mumbai application, followed by hosted/rendered verification. Local-green is not hosted-green; production promotion must not be inferred from this record.

The production rollback target remains the immediately preceding verified Fly release until OpenCode records the new release version and rollback mapping.

## Governance boundary

This is an additive Engineering function-local release record. No write was made to `01_Canonical/`. Any change to canonical brand/design doctrine, company narrative, pricing, or strategic positioning must be emitted as a proposal to Strategy & Capital rather than written here.

## OpenCode deployment packet

```text
Repository: quintt-mindfleet/quintt
Branch: main
Expected release commit: f5c54b9808becfee04b150580bf8fef4185441cb
Target: Fly.io app quintt-web, Mumbai (bom)

Before deploy:
1. Assert repository toplevel is the Quintt website repository.
2. Assert branch is main and HEAD equals f5c54b9808becfee04b150580bf8fef4185441cb.
3. Assert working tree is clean.
4. Run npm ci, npm run lint, npm run test -- --run, npm run build, npm run sitemap:generate, and git diff --check.
5. Abort before deploy if any assertion or gate fails.

Deploy:
6. Deploy the exact verified main commit using the repository's existing Fly.io configuration.
7. Record the Fly release version, machine, region, and rollback target.

Hosted verification:
8. Verify /, /academy, /edu-os, /mindfleet, /distributor-os, and /proof return the expected success status.
9. Verify the Academy programme CTA, Edu OS institutional positioning, proof gallery/lightbox, and brand-color surfaces render on the hosted site.
10. Verify canonical redirects, sitemap, robots, security headers, and analytics OPTIONS endpoint remain healthy.
11. Return the exact release evidence and update this Engineering release record with the hosted result.
```
