---
title: "Website Narrative and Funnel Release — 2026-08-20"
type: engineering-release-record
status: living
version: v1.0
last_updated: 2026-08-20
owner: ctopod
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Website-Releases/Website-Narrative-and-Funnel-Release-2026-08-20.md
tags: [engineering, website-release, freshness-indexed]
---

# Website Narrative and Funnel Release — 2026-08-20

**Record ID:** `ENG-CTOPOD-20260820-02-WEBSITE-FUNNEL`

**Function:** Engineering / ctopod

**Status:** `IMPLEMENTED_AND_PUSHED`

**Source repository:** `quintt-mindfleet/quintt`

**Website commit:** `d295ca69d007994e8f9ab5360c48c9427980209c`

**Recorded:** 2026-08-20

**Write mode:** Additive Engineering release record. No canonical record was changed.

## Corrected product hierarchy

The website now implements the confirmed commercial architecture:

> **Edu OS is the institutional education operating system. MindFleet Academy is Edu OS's student-learning persona and public proof wedge. The Governance-First Programme is the live paid course delivered through that persona.**

Edu OS is positioned for schools, colleges, and universities. Its broader platform scope includes the student-learning, faculty-operations, institutional-compliance, management-intelligence, and student-lifecycle contexts. MindFleet Academy is the built and live student-learning experience through which the platform is demonstrated.

The legacy live-cohort narrative is not used in this release. The current programme is live, deployed, and already serving 15 students according to Founder-provided product state.

## Commercial funnel implemented

The public funnel now distinguishes the free platform from the paid programme:

| Layer | Website treatment |
|---|---|
| Edu OS | Free institutional education platform and B2B/B2G conversation surface |
| MindFleet Academy | Student-learning persona of Edu OS and primary public product wedge |
| Governance-First Programme | Paid two-tier programme delivered through Academy |
| Programme scope | 25 sessions / 75 hours |
| Course fee | ₹2,500 + GST |
| Programme entry | `https://learn.quintt.co.in/` |
| Edu OS institutional route | `/edu-os` and `/contact` for pilot/deployment discussion |

## Website changes

The release updates the following implementation surfaces:

- Academy page content now states the Edu OS relationship, two-tier 75-hour programme, ₹2,500 + GST course fee, free platform distinction, and live student-learning status.
- Academy CTAs now use `Start the Governance-First Programme` and route to `https://learn.quintt.co.in/`.
- Academy secondary CTAs route visitors to Edu OS rather than treating Academy as an unrelated standalone product.
- Edu OS page content now identifies Academy as its live student-learning persona and routes visitors toward the Academy experience or an institutional pilot discussion.
- Homepage entity and proof copy now present Academy as the first live persona of Edu OS, not as a separate unrelated build.
- Navigation descriptions now describe Edu OS as the institutional platform and Academy as its student-learning persona.
- Academy metadata and JSON-LD descriptions now reflect the live two-tier, 75-hour paid Governance-First Programme.
- Proof copy no longer describes the programme as waiting for a first cohort; staged visuals remain honestly labeled presentation artifacts.

## Verification

The following checks passed locally:

| Check | Result |
|---|---|
| ESLint | Passed |
| Vitest suite | Passed |
| Production build | Passed |
| Sitemap generation | Passed |
| JSON content validation | Passed |
| Narrative/funnel assertions | Passed |
| Academy SSR route markers | Passed |
| Edu OS SSR route markers | Passed |
| Diff whitespace check | Passed |
| Website GitHub push | Passed |

The website repository remote `main` was verified at `d295ca69d007994e8f9ab5360c48c9427980209c`.

## Governance and deployment state

This release changes website-local narrative and funnel implementation only. It does not write to `01_Canonical/`. The Academy–Edu OS relationship is a material product-architecture and commercial-narrative decision; any canonical elevation or amendment remains a proposal to Strategy & Capital.

The code is pushed to GitHub but has not been deployed to Fly.io by this record. OpenCode must deploy the exact SHA through the existing Fly workflow and verify the hosted Academy and Edu OS routes before production state is marked updated.

Existing legal status remains unchanged:

```text
LEGAL_ACCEPTANCE: BLOCKED_PENDING_APPROVED_TEXT
```

Existing visual-design work remains the next website build phase, constrained by this narrative and funnel contract.
