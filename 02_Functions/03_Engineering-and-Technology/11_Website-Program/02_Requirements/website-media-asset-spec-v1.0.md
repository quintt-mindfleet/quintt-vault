---
title: "Website Media and Screenshot Asset Specification"
type: system-document
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [designpod, ctopod, masterpod]
related:
  - "[[website-archetype-and-component-specs-v1.0]]"
  - "[[visual-identity-and-art-direction-v0.1]]"
  - "[[website-content-and-claim-register-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-media-asset-spec-v1.0.md
tags: [media, screenshots, assets, deployment, dpdp]
---

# Website Media and Screenshot Asset Specification

Version v1.0 · 7 November 2026
**For the Founder: §2 is the folder to upload into. §6 is the PII rule — read it before capturing anything.**

There is no photography on this site ([[visual-identity-and-art-direction-v0.1]] §8). The only images are **real captures of the live platform**, in bordered frames, with mono captions. This document defines where they live, how they are named, and what makes a capture publishable.

---

## 1. Where the files live

Assets live in the **website code repository**, not in the vault. The vault holds this specification; the repo holds the binaries.

```
<website-repo>/
└── public/
    └── media/
        ├── screenshots/
        │   ├── manifest.json          ← the contract the build reads
        │   ├── academy/
        │   ├── programme/
        │   ├── campus/
        │   ├── distribution/
        │   └── proof/
        ├── og/                        ← 1200×630 social cards
        └── documents/                 ← Annexure A / Programme Handbook PDF
```

`public/` is the conventional static root for Next.js, Astro and Vite alike. If the repo uses a different static directory (`static/`, `assets/`), keep the `media/` subtree identical beneath it and record the deviation in the repo README.

**`.gitignore` must not exclude `public/media/`.** Verify before the first commit — a silently ignored asset folder is the most common way a proof block ships empty.

---

## 2. Folder-and-file naming

| Rule | Detail |
|---|---|
| Folder | Lowercase kebab, one per surface: `academy/`, `programme/`, `campus/`, `distribution/`, `proof/` |
| File | `<surface>-<view>-<yyyymmdd>.<ext>` |
| Example | `academy/learner-record-20261107.avif` |
| Never | Spaces, capitals, underscores, `final`, `v2`, `new`, `copy` |

The date is the capture date and is **not optional** — the caption prints it, and the claim register requires a dated source.

---

## 3. Format and budget

| Property | Requirement |
|---|---|
| Master capture | 2560px wide, 2× |
| Delivered | 1280px wide, AVIF (primary) + WebP (fallback) |
| Aspect | **16:10** for surface frames; crop to it, do not letterbox |
| Weight | **≤ 180 KB per file** |
| Total folder | **≤ 3 MB** |
| Colour | sRGB, no embedded profile bloat, no borders or browser chrome |
| Alt text | Mandatory, in the manifest — not in the filename |

Serve with explicit `width` and `height` attributes to prevent layout shift. Images are `loading="lazy"` except any above the fold, which is `fetchpriority="high"` and **must not** be the LCP element — the LCP is the hero headline.

---

## 4. The manifest

`public/media/screenshots/manifest.json` is the contract. The build reads it; nothing is hard-coded in components.

```json
{
  "assets": [
    {
      "id": "academy-learner-record",
      "file": "academy/learner-record-20261107.avif",
      "fallback": "academy/learner-record-20261107.webp",
      "surface": "academy",
      "width": 1280,
      "height": 800,
      "capturedOn": "2026-11-07",
      "instance": "learn.quintt.co.in",
      "caption": "Learner record — live instance, 7 Nov 2026",
      "alt": "A learner record showing assessed competencies and their verification state",
      "claimRef": "C10",
      "piiCleared": true,
      "piiClearedBy": "Anand Ganesan"
    }
  ]
}
```

`piiCleared` is **required and must be `true`**. A capture without a named clearance does not render.

---

## 5. Shot list — what to capture

| # | Surface | What | Used on |
|---|---|---|---|
| 1 | `academy` | Learner record / dashboard | `/academy` proof block |
| 2 | `academy` | A citation-audited answer — source shown, audit trail visible | `/academy` |
| 3 | `programme` | Assessment and verification state | `/academy/programme` |
| 4 | `programme` | An FDE module | `/academy/programme` |
| 5 | `proof` | **The refusal** — the actual database error returned to an anonymous key against `enquiries` | `/proof`, `/security` |
| 6 | `og` | 1200×630 card per P0 page | Social and `Organization` schema |

**Shot 5 is the highest-value capture in the company.** It is a real system output, it is unfakeable, and it is the only visual any competitor cannot produce. Take it at a readable zoom; the error text must be legible without squinting.

---

## 6. PII and publication rules — DPDP

A screenshot published on the website is a **publication of personal data**. Rules:

1. **No real learner.** Seed a demo account. Names, emails, phone numbers and photos must be synthetic.
2. **No institution that has not consented in writing.** Redact college and school names, logos and codes.
3. **No other tenant's data.** Cross-tenant material in a capture is a data-breach image, not an illustration.
4. **No government identifiers** — no Aadhaar, no APAAR, no board roll numbers.
5. **No assessment scores tied to a real person.**
6. If a single real element cannot be removed, **the capture is not taken** — it is not redacted in Photoshop and shipped.

The date in the filename is the attestation: the caption prints it, so a stale or unverifiable capture cannot be passed off as current.

---

## 7. When an asset is missing

The proof block is **removed**, and the spec panel expands to occupy the space.

A bordered placeholder, a "coming soon" frame, or a stylised mockup is **never** shipped. On a site whose proposition is verifiable claims, a fake surface is the worst available failure.

This is also the reason the build must read the manifest rather than assume assets exist: absence has to degrade gracefully, not break the layout.

---

## 8. Upload procedure

1. Capture at 2560px, on the live instance, with synthetic data.
2. Crop to 16:10; remove browser chrome, OS UI, cursors and notifications.
3. Export AVIF and WebP at 1280px wide; check each is ≤ 180 KB.
4. Place in `public/media/screenshots/<surface>/` using the naming rule.
5. Add an entry to `manifest.json` with caption, alt, `claimRef`, `piiCleared`, `piiClearedBy`.
6. Commit assets **and** manifest in the same commit — never one without the other.
7. Verify the page renders with the caption and that the caption's date matches the filename.

---

## 9. Acceptance

| # | Check |
|---|---|
| 1 | Every rendered proof block has a manifest entry with `piiCleared: true` |
| 2 | No image exceeds 180 KB; folder total under 3 MB |
| 3 | Every caption carries a date matching its filename |
| 4 | Every `claimRef` resolves to a row in the claim register |
| 5 | Alt text present on all six assets |
| 6 | No real personal data anywhere in `public/media/` |
| 7 | With the manifest emptied, pages degrade with no layout break |
