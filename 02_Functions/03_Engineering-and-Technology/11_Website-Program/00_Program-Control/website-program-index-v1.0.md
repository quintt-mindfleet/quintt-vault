---
title: "Website Program — Requirements Index"
type: map-of-content
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [masterpod, ctopod, pmopod]
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/website-program-index-v1.0.md
tags: [website-program, index, map-of-content]
---

# 09 — Requirements Index

**Quintuple Technology Private Limited — Corporate Website Programme**
Version v1.0 · 7 November 2026

Read in this order. Each document is authoritative within its own scope and defers upward.

| # | Document | Authority | Read if you are |
|---|---|---|---|
| **10** | **Decision Register** | **The single source of truth for *why*.** Anything contradicting it is wrong; anything absent from it is undecided | Everyone, first |
| 11 | Requirements Specification | Scope, audiences, P0/P1/P2, success metrics, definition of done | Everyone |
| 12 | Site Architecture and Page Specs | URL map, navigation, redirects, page-by-page content | Design, frontend, copy |
| 13 | Content and Claim Register | Every claim, its source, approver and status | Copy, Founder |
| 14 | Funnel and Data Requirements | Schema, RLS, edge functions, consent, retention | Backend |
| 15 | Legal and Compliance Requirements | Document set, DPDP mapping, publication process | Legal, Founder |
| 16 | Technical, SEO and Discovery | Stack, performance, structured data, crawl files, measurement | Frontend, DevOps |
| 17 | Build Backlog and Acceptance Criteria | Epics, tickets, launch gate, sequence | Delivery |
| 18 | **Archetype and Component Specifications** | Six archetypes, weight scale, six slots, component inventory, per-page stacks | Design, frontend |
| 19 | **Media and Screenshot Asset Specification** | Asset folders, naming, manifest, PII rules, shot list | Founder, frontend |
| 20 | **Copy Standard — HV-1 Conformance** | How copy is written: R1–R7, asymmetry, banned syntax, CI grep list | Copy, design |

## Strategy layer (issued earlier)

| # | Document | Status |
|---|---|---|
| 00 | Program Lead and Conflict Register | v0.1 — partly superseded by doc 10 |
| 01 | Corporate Brand Strategy | v0.1 · **locked** |
| 02 | Corporate Narrative and Messaging | v0.2 · **locked** — terminology amended (D-TERM-01) |
| 03 | Brand Architecture and Service Positioning | v0.2 · **locked** — terminology amended |
| 04 | **Visual Identity and Art Direction** | v0.1 · draft — settles O-03; radii and mono pending a rendered comparison |

## Blockers — status as of 7 Nov

| ID | Item | Status |
|---|---|---|
| **O-01** | Registered office address | **Resolved** — Perungudi, Chennai 600041 |
| **O-02** | Grievance officer | **Resolved** — Karthick Saravanan, Legal Officer |
| **O-03** | **Visual register ratification** | **Resolved** — S-67 white base + `--inverse` punctuation. Radii and mono await a rendered comparison |
| **O-05** | Analytics tool | **Resolved** — Umami, self-hosted on AWS |
| **O-08** | Website Supabase project | **Resolved** — `Quintt-website` / `zhjwxamqeypgtvbvwcpd` / `ap-south-1` / clean |
| **O-09** | Refund policy decisions | **Resolved** — ratified; pro-rata unit with counsel until ~22 Nov |

No design blocker remains. Two sub-items are open inside O-03 and both need a rendered comparison rather than more discussion.

## Design layer

| Document | Scope |
|---|---|
| `01_Strategy/visual-identity-and-art-direction-v0.1` | Register, tokens, type, grid, motif, motion, banned devices |
| `02_Requirements/website-archetype-and-component-specs-v1.0` | 21 routes → 6 archetypes, weight scale, stacks, 11 components |
| `02_Requirements/website-media-asset-spec-v1.0` | Screenshot folders, manifest, PII rules — **read §2 and §6 before capturing** |
| `02_Requirements/website-copy-standard-hv1-conformance-v1.0` | HV-1 applied to the site; asymmetry as a design rule |

## Build handoff

**`BUILD-FE-033`** (`Build-Packets/`) is the single document the development account consumes. It carries the tokens, all 13 components, the archetype weight system, the build order, the media contract, the copy gates and the acceptance list. Nothing outside it is required to start.


## Legal pack issued

`19` status · `20` L1 Privacy Notice · `21` L2 Consumer Terms · `22` L4 Refund & Cancellation · `23` L5 Grievance Redressal — all DRAFT, all requiring Indian counsel review before publication.

## The two figures that must agree

`programmes.duration_minutes` = **4,500** (75 h) — matching Annexure A and `Course.timeRequired: PT75H`.

## The two gates that cannot be skipped

- **Gate 9** — the anonymous key cannot read `enquiries`, *demonstrated*
- **Gate 17** — every P0 claim has a source and an approver
