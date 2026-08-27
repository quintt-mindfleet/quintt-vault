---
title: "Quintt Website Hosted Release — About Redesign"
type: engineering-release-record
status: living
version: v1.0
last_updated: 2026-08-20
owner: ctopod
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Website-Releases/Quintt-Website-Hosted-Release-2026-08-20.md
tags: [engineering, website-release, freshness-indexed]
---

# Quintt Website Hosted Release — About Redesign

**Record type:** Engineering function-local hosted release evidence

**Record ID:** `ENG-CTOPOD-20260820-HOSTED-ABOUT-01`

**Date:** 2026-08-20

**Repository:** `quintt-mindfleet/quintt`

**Expected and deployed commit:** `000e996d63a212775936e4614897840f2db8412e`

**Website commit:** `feat(website): complete about page visual redesign`

**Fly application:** `quintt-web`

**Fly release:** Version `20`

**Machine:** `8d3e56ae9d6508`

**Region:** `bom` / Mumbai, India

**Deployment timestamp:** `2026-08-20T04:21:35Z`

**Rollback target:** Version `19`, commit `fc6650e7f8bb45271a21c9354c410d297ddb6a75`

**Hosted status:** `HOSTED-GREEN PASS`

## Scope

The release promotes the complete About-page visual redesign and final polish. The release includes the Governed System Constitution hero, the `Intelligence = Models × Context²` thesis mechanism, the Five Invariants system, the Quintuple → MindFleet → Edu OS / MindFleet Academy / Distributor OS hierarchy map, the Built in Sequence trajectory, the founder-led team composition, and responsive spacing, transition, image-treatment, and reduced-motion refinements.

The release does not change the approved narrative hierarchy, Academy programme terms, CTA destinations, public profile boundaries, security configuration, database behavior, or canonical records.

## Pre-deployment evidence

OpenCode reported all pre-deployment gates as passing:

| Gate | Evidence |
|---|---|
| STEP-0 | Repository, remote, branch, exact commit, clean tree, Fly configuration, and rollback target verified |
| Dependencies | `npm ci` passed with zero vulnerabilities reported |
| Lint | `npm run lint` passed |
| Tests | 18 tests passed across 8 files |
| Build | Bounded production build passed |
| Sitemap | 13 `<loc>` and 13 `<lastmod>` entries generated |
| Robots | Sitemap reference and AI crawler rules present |
| Diff check | `git diff --check` passed |

## Hosted route evidence

All required public routes returned HTTP 200 after deployment. The apex domain redirected with HTTP 308 to the canonical `www` host.

| Route | Result |
|---|---:|
| `/` | 200 |
| `/about` | 200 |
| `/academy` | 200 |
| `/edu-os` | 200 |
| `/mindfleet` | 200 |
| `/distributor-os` | 200 |
| `/proof` | 200 |
| `/robots.txt` | 200 |
| `/sitemap.xml` | 200 |
| `quintt.co.in → www.quintt.co.in` | 308 |

## About-page evidence

The hosted About page contains and renders the approved visual and narrative markers:

- Constitution hero and five invariants.
- `Intelligence = Models × Context²` thesis mechanism.
- Bounded Determinism as the boundary-closing invariant.
- Quintuple → MindFleet → Edu OS hierarchy.
- MindFleet Academy as the Edu OS student-learning persona.
- Distributor OS as the generalisation proof.
- Built in Sequence: The Method → MindFleet → Distributor OS → Edu OS.
- Founding-team treatment for Anand Ganesan and A. Vimal Christopher.
- Team images `anand.png` and `vimal.jpeg`, both verified HTTP 200.
- No public reporting-line language.
- Overflow handling and reduced-motion support present.

## Narrative and funnel evidence

The hosted checks confirm that Edu OS remains positioned for schools, colleges, and universities; Academy remains the student-learning persona of Edu OS; the programme remains two-tier, 25 sessions, and 75 hours; ₹2,500 + GST remains the course fee rather than a platform fee; the Academy CTA resolves to `https://learn.quintt.co.in/`; stale live-cohort and first-cohort-pending language is absent; and the Proof route exposes four Academy evidence images with dialog, zoom, and lightbox behavior.

## Security and discoverability evidence

The hosted response retained Organization, Place, Academy SoftwareApplication, Offer, BreadcrumbList, Proof WebPage, and About entity schema. The sitemap contains 13 URLs and 13 last-modified entries. Robots rules are present. Security headers are present: HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, strict-origin referrer policy, and a restrictive permissions policy. `OPTIONS /api/events` returned `{"ok":true}`. The IndexNow key file returned HTTP 200.

## Governance and limitations

This record is an additive write to the Engineering function-local release folder. No files under `01_Canonical/` were modified. The release was deployed through the explicitly approved OpenCode/Fly.io path after founder approval of the About redesign. The prior production release remains the documented rollback target.

## Source evidence

- OpenCode deployment report supplied in the task attachment `pasted_content_7.txt`.
- Website commit: `000e996d63a212775936e4614897840f2db8412e`.
- Fly release: `quintt-web` version `20`, machine `8d3e56ae9d6508`, region `bom`.

**Final status:** `HOSTED-GREEN PASS`
