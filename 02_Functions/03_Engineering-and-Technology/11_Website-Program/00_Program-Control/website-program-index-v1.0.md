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

## Strategy layer (issued earlier)

| # | Document | Status |
|---|---|---|
| 00 | Program Lead and Conflict Register | v0.1 — partly superseded by doc 10 |
| 01 | Corporate Brand Strategy | v0.1 — v0.2 needed (names, ranking, FDE, revenue story) |
| 02 | Corporate Narrative and Messaging | v0.1 — vocabulary still current |
| 03 | Brand Architecture and Service Positioning | v0.1 — partly superseded by doc 10 §B |

## Blockers — status as of 7 Nov

| ID | Item | Status |
|---|---|---|
| **O-01** | Registered office address | **Supplied — needs MCA verification** (pin 600041 = Chennai district; string says Kanchipuram) |
| **O-02** | Named grievance officer | **Partly** — "Karthick, Legal Officer" · full name + consent outstanding |
| **O-03** | **Visual register ratification** | **OPEN — the one item now blocking design** |
| **O-05** | Analytics tool | **Resolved** — Umami, self-hosted on AWS |
| **O-08** | Website Supabase project | **Resolved** — `Quintt-website` / `zhjwxamqeypgtvbvwcpd` / `ap-south-1` / clean |
| **O-09** | Refund policy decisions | **Open** — needs ratification, see L4 §9 |

Only **O-03** now blocks every screen, and **O-09** blocks one legal page.

## Legal pack issued

`19` status · `20` L1 Privacy Notice · `21` L2 Consumer Terms · `22` L4 Refund & Cancellation · `23` L5 Grievance Redressal — all DRAFT, all requiring Indian counsel review before publication.

## The two figures that must agree

`programmes.duration_minutes` = **4,500** (75 h) — matching Annexure A and `Course.timeRequired: PT75H`.

## The two gates that cannot be skipped

- **Gate 9** — the anonymous key cannot read `enquiries`, *demonstrated*
- **Gate 17** — every P0 claim has a source and an approver
