---
title: "Navigation Architecture and Mega Menu"
type: content-specification
status: approved
version: v1.0
last_updated: 2026-11-08
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[home-page-narrative-v1.0]]"
  - "[[website-archetype-and-component-specs-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/navigation-architecture-v1.0.md
tags: [website-program, navigation, approved]
---

# Navigation Architecture

Approved 8 November 2026. **Design reference: sample 04, the two-tier hierarchy.**

Replaces the flat eleven-item bar that currently renders — the legacy nav data fed an unconstrained list, producing wrapped labels and a `QuintupleHome` collision on the first screen.

---

## 1. Four groups, one action

| Group | Items |
|---|---|
| **Products** | Academy `LIVE` · Campus `PILOT` · Distribution `ONE CUSTOMER` · Studio `ENGAGING` |
| **Platform** | The governed method · Architecture · Forward Deployed Engineering |
| **Evidence** | Proof · Security |
| **Company** | About · Careers · Contact |

**Primary action** — Enrol → `/academy/programme`, right-aligned, always visible.

**Eleven items become four.** The status tags are doing real work: they pre-qualify the click, and no competitor puts their live-tenant count in a navigation menu.

## 2. Item data

| Group | Label | Description | Path | Status |
|---|---|---|---|---|
| Products | Academy | Governed learning and assessment, assessed on a running system | `/academy` | LIVE |
| Products | Campus | Institutional deployment, aggregate-only data access | `/campus` | PILOT |
| Products | Distribution | Order, credit and route for field operations | `/distribution` | ONE CUSTOMER |
| Products | Studio | Build, rescue and extend engagements | `/studio` | ENGAGING |
| Platform | The governed method | IaaGS — grounded, cited, audited, bounded | `/proof` | — |
| Platform | Architecture | MindFleet as substrate, not a product | `/about#architecture` | — |
| Platform | Forward Deployed Engineering | The role the programme trains for | `/academy/programme` | — |
| Evidence | Proof | Claims, how each was verified, what is not proven | `/proof` | — |
| Evidence | Security | Residency, access control, DPDP position | `/security` | — |
| Company | About | The five, the team, the architecture | `/about` | — |
| Company | Careers | No open roles, stated plainly | `/careers` | — |
| Company | Contact | One conversation | `/contact` | — |

**MindFleet appears only as Architecture.** It is never a product item, never priced, and never available separately.

**`/status` and `/kaniyan` are P1** and stay out of the menu until they exist. A nav item that 404s costs more than a missing nav item.

## 3. Structure

**Desktop (≥1024px)** — two-tier panel:
- Upper tier: oversized rows. Product name at 28px, description in muted grey, status tag at far right, hairline between rows
- Hovered or focused row: `--panel` background, 2px accent left edge
- Lower tier: a full-width strip labelled **SHORTCUTS** in mono, holding Proof · Security · About · Careers · Contact

The strip duplicates items from other groups deliberately — it is a shortcut row, and the mono label says so, which is what stops it reading as an error.

**Mobile (<1024px)** — the panel does not exist. A full-screen drawer: logo and close button, four accordion groups, Enrol pinned at the bottom. Status tags render inline. Tap targets at least 44px.

## 4. Brand mark

The wordmark is replaced by the official logo, supplied manually to `public/media/brand/`.

Two variants are required because the header sits **over the dark hero** on `/` and over white everywhere else: `logo-light.svg` for dark surfaces and `logo-dark.svg` for light ones. If only one file is supplied, the header falls back to the text wordmark rather than rendering an invisible mark.

Header height 64px mobile, 80px desktop. Logo height 24px desktop, 20px mobile.

## 5. Behaviour

- Opens on hover with a 120ms intent delay, and on click or keyboard
- Escape closes and returns focus to the trigger
- Arrow keys move between triggers and within a panel
- Closed panel is not in the tab order
- Body scroll locked while the mobile drawer is open
- The header is transparent over the dark hero on `/` and turns solid white with a hairline after 8px of scroll

## 6. Rejected references

| Sample | Why not |
|---|---|
| 01 Four-column index | Status tags were scrambled in the mockup, and its featured rail showed "2,341 active learners" — we have zero live tenants, so that pattern invites a claim we cannot make |
| 02 Dark panel with preview | A dark menu under a dark hero is two heavy surfaces stacked, and the preview invented a different product with named users |
| 03 Card grid with icons | Graduation cap, school building and a video camera for Studio — cliché, and semantically wrong. Remove the icons and the design has nothing left |

Sample 04 needs no screenshots, implies no scale, and carries its hierarchy in type and space rather than decoration. It ships now.
