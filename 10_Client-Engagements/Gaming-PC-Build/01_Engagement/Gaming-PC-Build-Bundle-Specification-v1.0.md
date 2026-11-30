---
title: Gaming PC Build — Client Quotation Specification
type: vertical-kb
status: draft
version: v2.1
last_updated: 2026-11-28
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: founder-only
persona_routing:
  - masterpod
  - cfopod
  - ctopod
related:
  - "[[Gaming-PC-Build-Quotation-Options-v1.0]]"
vault_path: Quintuple-KB/10_Client-Engagements/Gaming-PC-Build/01_Engagement/Gaming-PC-Build-Bundle-Specification-v1.0.md
tags: [client-engagement, gaming-pc, quotation, bundle, streaming, procurement]
---

# Gaming PC Build — Client Quotation Specification

> Records the content of the client-facing pack issued to **Anu** as
> `03_Client-Facing/Gaming-PC-Build-Quotation-v1.3.pdf` — seven A4 pages, branded with the
> official Quintuple mark, Ref `QTN-GPC-2026-11`, 28 Nov 2026 — together with the interactive
> configurator `03_Client-Facing/Gaming-PC-Build-Configurator-v1.0.html`.
> Both are generated, client-consumable artifacts, git-ignored per the repository's
> binary-artifact rule; this document is the vault-native record. Hosting and share links are
> recorded in §9.
>
> **Relationship to prior work:** this document extends
> [[Gaming-PC-Build-Quotation-Options-v1.0]] (the pricing-basis and market analysis) with a
> client-facing packaging layer — RGB aesthetic specification, a defined streaming bundle, and
> commercial terms. The earlier document's status is unchanged and its market analysis still
> applies. Its package structure is superseded *in presentation* by the six bundles below.

## §1 — What changed from the internal pricing document

Three additions, requested by the Founder:

1. **Aesthetic specification** — every model now carries addressable RGB cooling and a
   tempered-glass or showcase cabinet. RGB is priced as a line item, not absorbed silently.
2. **A defined streaming bundle** — display, keyboard/mouse, headset, controller, microphone,
   speakers, desk mat and UPS, specified per tier rather than left to the client.
3. **A client-facing document** — six options, two package types, terms and a signature block.

## §2 — Package definitions

| Package | Contents | Rationale |
|---|---|---|
| **Option A — System unit** | Tower only, assembled, tested, licensed Windows | For a client who already owns or will separately buy a display and peripherals |
| **Option B — Complete setup** | Tower + display + input + audio + controller + microphone + UPS | One invoice, one delivery, one support relationship; a desk that streams on day one |

Option B is not a downgrade of Option A unless stated in the notes on the model page. Where a
specification does differ (Model 01, memory), it is disclosed in the document itself.

## §3 — The six bundles

Prices are GST-inclusive street prices as at 28 November 2026, ₹4,500–₹8,000 of assembly,
testing and one year of support included in every build.

| # | Model | Package | Core specification | Memory | Display | Total |
|---|---|---|---|---|---|---|
| 1 | 01 Essential | A | Ryzen 5 9600X · RX 9060 XT 16GB · 1TB | 32GB | — | **₹1,98,800** |
| 2 | 01 Essential | B | as above, 16GB · 1TB | 16GB | 24" 1080p 165Hz | **₹2,03,290** |
| 3 | 02 Performance | A | Ryzen 7 9800X3D · RTX 5070 Ti 16GB · 2TB | 32GB | — | **₹3,46,800** |
| 4 | 02 Performance | B | as above · 850W | 32GB | 27" 1440p 240Hz IPS | **₹3,95,439** |
| 5 | 03 Elite | A | Ryzen 7 9800X3D · RTX 5080 16GB (Zotac) · 2TB | 32GB RGB | — | **₹4,37,800** |
| 6 | 03 Elite | B | RTX 5080 (Galax/PNY) · 2TB | 32GB RGB | 27" 1440p 240Hz QD-OLED | **₹4,96,889** |

### Disclosed compromises and levers

- **Bundle 2 is ₹3,290 above the ₹2,00,000 mark.** Removing the controller (₹5,990) lands it at
  ₹1,97,300. The document states this openly rather than downgrading the graphics card to hit a
  round figure.
- **Bundle 3 vs 6:** the 5080 is roughly 15–18% more frames than the 5070 Ti for 27% more money,
  with identical 16GB of memory. The Elite tier is justified by the OLED panel and build quality,
  not by the frame counter.
- **Bundle 5 specifies Zotac** for its five-year India warranty. Bundle 6 uses Galax/PNY to hold
  the price inside the band — a deliberate trade of warranty depth for budget.

## §4 — Aesthetic specification (all models)

- Tempered-glass cabinet; Model 03 uses a dual-chamber O11-class showcase.
- Addressable RGB throughout, controlled from the motherboard and configured before delivery.
- Model 01: RGB tower air cooler + 3 × RGB fans.
- Models 02 and 03: 360mm ARGB liquid cooler with an infinity-mirror pump block.
- Model 03 adds a six-fan ARGB kit and RGB memory.
- Cable management included; sleeved extension kit is an optional add-on at ₹2,500.

## §5 — Optional additions

| Add-on | Price |
|---|---|
| 1080p60 webcam | ₹5,500 |
| Ring light with desk stand | ₹3,500 |
| Elgato Stream Deck MK.2 | ₹14,500 |
| Second 2TB NVMe drive | ₹27,000 |
| 16GB → 32GB memory (Model 01 · B) | ₹23,000 |
| Upgrade to 1440p 240Hz IPS display | ₹11,000 |
| Upgrade to 1440p 240Hz QD-OLED | ₹29,799 |
| Upgrade to 32" 4K 240Hz QD-OLED | ₹61,200 |
| Xbox Elite Series 2 controller | ₹14,000 |
| Capture card (stream a console through the PC) | ₹9,500 |
| Sleeved cable extension kit | ₹2,500 |
| Year 2 on-site support | ₹8,000 |

## §6 — Commercial terms as drafted (unconfirmed)

| Term | Value in the document |
|---|---|
| Currency | INR, inclusive of 18% GST |
| Validity | 7 days — to 5 December 2026 |
| Payment | **100% on order.** No part-payment option. |
| Lead time | 5–7 working days from advance |
| Delivery and installation | Included within Chennai; outside at actuals |
| Support | 1 year, assembly-level (remote + Chennai on-site) |
| Excluded | Desk, chair, monitor arm, software beyond Windows, games, extended warranties |

### Payment — decided 28 Nov 2026

**Full payment on order.** The drafted 50% / 50% split was corrected by the Founder and is not
offerable: components are bought new, to order, and 50% would not fund the purchase.

The arithmetic is blunt. At zero margin the component cost is ~98% of the invoice, so *any* split
that withholds money until delivery means Quintuple finances the build out of its own pocket. Zero
margin and payment-in-advance are the same decision seen from two sides; the second cannot be
relaxed without reversing the first.

The client-facing document states it plainly rather than omitting it — an unstated payment term
defaults to the client's assumption, which is pay-on-delivery, the one outcome that breaks the
cash flow. The reason is printed next to it: every part is bought new, to order, from authorised
distributors, and nothing leaves the shelf until the order is confirmed. Lead time stays at 5–7
working days from clearance of payment.

**These are proposals, not agreed terms.** They require Founder confirmation before the document
is sent.

**Margin — decided 28 Nov 2026: zero.** The six totals are components at street cost plus a
visible assembly/services line and nothing else. The Founder reviewed the split and chose to hold
cost-plus, with no markup and no hidden build fee, on the grounds that this quotation is a
relationship entry point rather than a profit event.

| Config | Component cost | Services line | Total | Margin |
|---|---|---|---|---|
| 01·A | ₹1,93,800 | ₹5,000 | ₹1,98,800 | ₹0 |
| 01·B | ₹1,99,290 | ₹4,000 | ₹2,03,290 | ₹0 |
| 02·A | ₹3,39,800 | ₹7,000 | ₹3,46,800 | ₹0 |
| 02·B | ₹3,88,439 | ₹7,000 | ₹3,95,439 | ₹0 |
| 03·A | ₹4,29,800 | ₹8,000 | ₹4,37,800 | ₹0 |
| 03·B | ₹4,88,889 | ₹8,000 | ₹4,96,889 | ₹0 |

The services line is 1.6–2.5% of the total and must absorb assembly, a 48-hour stress test,
BIOS/OS/driver setup, RGB profiling, Chennai delivery and installation, and twelve months of
support. **It is at or below cost.** The consequence is accepted deliberately and recorded here so
it is not mistaken for an oversight later.

Two notes that follow from it. The Founder's stated preference was to keep any fee folded into
component prices rather than itemised; at zero margin there is no fee to fold, and the services
line is left visible because absorbing it would lift component prices above verifiable street
price — the fastest way to lose a quote comparison. Second, the 7-day validity protects the
*quote* against component movement but leaves no cushion in the *position*: any price rise between
quotation and payment is absorbed at a loss, not passed through.

## §7 — Risks carried into the client document

- **Price volatility.** RAM, NAND and GPUs are moving weekly. The 7-day validity and the
  substitution clause ("equal or better, with approval") are the protections.
- **GTA VI.** Still console-only as at 28 November 2026; PC version unannounced with unconfirmed
  Q1 2027 reporting. The quotation does not promise GTA VI performance and does not name it.
  This must be raised verbally before signing — see [[Gaming-PC-Build-Quotation-Options-v1.0]] §12.
- **16GB VRAM ceiling** on all three models. Disclosed as the platform-level limit; the builds are
  future-proofed on socket, PSU headroom and free M.2 slots instead.
- **₹2L bundle fragility.** Bundle 2 has almost no cushion. Any movement in memory pricing breaks
  the ceiling; the lever is the controller, then the display.

## §8 — Decisions held by the Founder

1. ~~Confirm or amend the payment terms, lead time and support period in §6.~~
   **Resolved 28 Nov 2026:** payment is 100% on order; lead time 5–7 working days from clearance;
   support 1 year. See §6.
2. ~~Confirm the commercial model — cost-plus as drafted, or add margin and state it.~~
   **Resolved 28 Nov 2026:** cost-plus at zero margin, no itemised or hidden fee, services line
   left visible. See §6. Revisit if this engagement is expected to carry delivery cost beyond
   standard.
3. ~~Confirm the client name for the cover ("Prepared for") and rename the engagement folder.~~
   **Resolved 28 Nov 2026:** client is **Anu**; the cover now reads "Prepared for · Anu" and the
   configurator's name field is pre-filled. The engagement folder stays `Gaming-PC-Build` until a
   surname or company is known.
4. ~~Confirm branding: the document uses **Quintuple**. Correct if the client-facing identity
   differs.~~ **Resolved 28 Nov 2026:** "Quintuple Technology" confirmed as the client-facing
   identity; the official logo lockup is in use on the PDF cover and the configurator header.
5. Decide whether the "Draft · v1.0" chip on the cover is removed before issue.
6. ~~Decide whether the Model 01 entry price is presented as ₹2,03,290 (complete) or held at
   ₹1,97,300 by dropping the controller.~~ **Resolved 28 Nov 2026:** stays at **₹2,03,290** with
   the controller included — a build sold as streaming-ready should not ship without a way to play
   from the sofa.

## §9 — Client-facing deliverables (v1.1)

Two artifacts, one message. The PDF is the document the client reads and keeps; the configurator
is the thing they play with when they want to change something.

| Artifact | Path (local, git-ignored) | Size | What it is |
|---|---|---|---|
| Quotation PDF | `03_Client-Facing/Gaming-PC-Build-Quotation-v1.3.pdf` | 7 pp, 413 KB | Branded A4 document — cover, method, three model pages, customisation page, terms + FAQ |
| Configurator | `03_Client-Facing/Gaming-PC-Build-Configurator-v1.0.html` | 193 KB | Self-contained HTML/JS form: pick model, package and add-ons, watch the price recalculate |

The earlier `Gaming-PC-Build-Quotation-v1.0.html` is superseded by the PDF and is retained only as
the build input; do not send it.

### 9.1 — Brand assets

Source of truth is `03_Client-Facing/assets/quintuple-logo.png` (2000 × 2000 RGBA) — the official
knot mark with the rainbow-gradient wordmark. Derivatives cut for the documents:

| Derivative | Size | Used for |
|---|---|---|
| `logo-lockup.png` | 1244 × 1410 | PDF cover and signature block |
| `logo-mark.png` | 1244 × 1027 | PDF page headers and footer rule |
| `logo-wordmark.png` / `brand-gradient.png` | full width | Rules and the closing rainbow bar |
| `logo-lockup-web.png` / `logo-mark-web.png` | 459 × 520 / 140 × 116 | Base64-embedded in the configurator |

**The logo must sit on light backgrounds.** The purple half of the wordmark disappears on dark
ground; every placement in both artifacts is on white or the `#F6F3FC` tint.

### 9.2 — Hosting (Google Drive)

Both files live in a public, view-only Drive folder so links can be forwarded to the client:

- Folder: https://drive.google.com/drive/folders/1riKU36kJYxpCWPA2fCXmwo9_BCO80TwR
- PDF (six builds): https://drive.google.com/file/d/1SXziIN9nXlv9sYre1bzVAKPXeG9065Nz/view
- PDF (Anu's spec): https://drive.google.com/file/d/1SrSSOEUp4o3pY99YqAgc7AkKyeowUNED/view
- Configurator: https://drive.google.com/file/d/1bK5IHlSd6Fc4QuPfe9Rk8iS44qO7wRSS/view

Drive file names are deliberately version-free (`Quintuple-Gaming-PC-Quotation-QTN-GPC-2026-11.pdf`,
`Quintuple-Build-Configurator.html`): a revision replaces the file rather than accumulating
`v1.0`/`v1.1` copies in a folder the client can see. The earlier unnamed-client uploads are in the
bin.

Drive previews the PDF in-browser, but it **will not run the configurator** — Drive serves HTML as
a download. To give the client a clickable form, host the single file on any static host (Netlify
Drop is the fastest: drag the file onto `app.netlify.com/drop`, get an HTTPS URL in seconds; the
file is fully self-contained — no external requests, no build step, works offline). Until then,
send the PDF and open the configurator yourself while talking to the client.

### 9.2a — Contact details carried in both artifacts

The engagement has no other contact surface, so the number is printed rather than assumed:

| Where | Text |
|---|---|
| PDF cover, footer line | `Prepared by Quintuple Technology · WhatsApp +91 99520 87547` |
| PDF page 7, closing note | `…answered directly on WhatsApp — +91 99520 87547, quintupletechnology` |
| Configurator footer | `WhatsApp +91 99520 87547` |
| Configurator WhatsApp button | routes to `wa.me/919952087547` with the quote pre-filled |

WhatsApp Business identity: username **quintupletechnology**, number **9952087547** (+91). Country
code must stay in the deep link — without it the link resolves to nothing.

### 9.3 — Configurator behaviour

- Three model cards (02 carries a "Recommended" pill) × two packages (A system unit / B complete setup).
- Twelve add-ons, **gated by configuration** — memory and display upgrades only appear where they
  are physically valid (e.g. the 16 → 32 GB step only on 01·B); switching model or package prunes
  selections that no longer apply rather than silently carrying them.
- Sticky summary: line items, running total, client name field, and three actions — WhatsApp
  (pre-filled message), copy plain-text quote to clipboard, and print-to-PDF with browser chrome
  hidden by print CSS.
- **The WhatsApp button is routed to Quintuple, not to a blank share sheet.** It opens
  `https://wa.me/919952087547?text=…` — the business number belonging to *quintupletechnology* —
  so the client's Send lands in Quintuple's WhatsApp with the full configuration already written
  out. The mobile bottom bar carries a duplicate WhatsApp button, because that is the action a
  client reaches for on a phone.
- Pricing is verified against the PDF by executing the page's own JavaScript against the six
  headline totals: 01·A ₹1,98,800 · 01·B ₹2,03,290 · 02·A ₹3,46,800 · 02·B ₹3,95,439 ·
  03·A ₹4,37,800 · 03·B ₹4,96,889.

## §10 — Client specification revision (v2.0)

On 28 November, after reading the six-build quotation, Anu sent his own specification. It is now the
operative document; the six builds remain available for comparison.

**Issued 30 November 2026, valid to 7 December 2026.** The first build of this document was dated
28 November (the date the six-build pack was assembled) and was corrected before issue — a quotation
that is two days old on the day it arrives reads as a template.

**His list:** Ryzen 7 9700X · B850 WiFi · RX 9070 XT 16GB · 32GB 6000 CL30 · 360mm AIO with digital
display · 750W Gold · 2TB Gen4 · Deepcool CG530 4F.

**Priced as written, no substitutions** — `03_Client-Facing/Gaming-PC-Build-Quotation-Anu-Spec-v2.0.pdf`,
six A4 pages, ref `QTN-GPC-2026-12`:

| Part | Street | Observed range |
|---|---|---|
| Ryzen 7 9700X | ₹28,000 | ₹27,000–29,200 |
| B850 WiFi, ATX | ₹21,000 | ₹19,700–24,200 |
| RX 9070 XT 16GB | ₹1,02,000 | ₹94,000–1,10,500 |
| 32GB DDR5-6000 CL30 | ₹53,000 | ₹40,000–67,500 |
| 360mm AIO, digital display | ₹13,200 | ₹12,400–13,600 |
| 750W Gold ATX 3.1 | ₹11,000 | ₹10,000–12,500 |
| 2TB Gen4 NVMe | ₹27,000 | ₹25,000–29,000 |
| CG530 4F ARGB | ₹6,500 | ₹5,800–7,000 |
| Windows 11 Home | ₹8,500 | — |
| Services | ₹7,000 | — |
| **System unit (Option A)** | **₹2,77,200** | |
| Desk, 8 items (§3 set) | ₹57,439 | |
| **Complete setup (Option B)** | **₹3,34,639** | |

His spec is ₹69,600 below Model 02·Option A and ₹60,800 below Model 02·Option B, for roughly
10–18% less gaming performance. It is a well-judged build, not a downgrade.

### 10.1 — The five changes we put to him (none applied to his price)

| # | Change | Delta | Our position |
|---|---|---|---|
| 01 | 750W → 850W | + ₹3,500 | **Recommended.** 750W is AMD's stated minimum, not a comfortable margin; the card's burst draw leaves no headroom and forecloses a larger GPU |
| 02 | 9700X → 9800X3D | + ₹17,000 | Worth it — biggest gaming gain available on AM5; the GPU is not the limit at 1440p |
| 03 | CL30 → CL36 memory | − ₹13,000 | His call; 1–3% in real games |
| 04 | 360mm AIO → tower air | − ₹10,000 | His call; a 65W CPU does not need it — the display is being bought as aesthetics |
| 05 | 9070 XT → RTX 5070 Ti | + ₹46,000 | Only if streaming quality leads; NVENC is still ahead at real bitrates |

**The net of it** — the two upgrades worth having cost ₹7,500 if the display stays (₹2,84,700), and
nothing at all if it goes (₹2,74,700, which is ₹2,500 *below* his own spec).

### 10.2 — Structure of the revision

1. Cover — two prices, A and B, prepared for Anu.
2. What you specified, priced — his BOM with observed market ranges, Option B additions, comparison
   against the earlier quote, and what is not included.
3. Where we would do it differently — the five cards above with reasoning and the net-of-it panel.
4. Options, priced — 8 hardware upgrades and 8 streaming add-ons, three ways to order (as specified
   ₹2,77,200 / balanced ₹2,97,700 / everything ₹3,41,999, and their Option B equivalents), plus how
   add-ons are handled and a note on the relationship to `QTN-GPC-2026-11`.
5. Option B — the desk, item by item with why-this-one, plus a two-stage path (play now ₹40,000,
   stream later ₹17,439) and what is deliberately not on the page.
6. Terms, questions, next steps — 100% on order with the reason, warranty matrix, six FAQs (AMD vs
   NVIDIA, the 750W question, upgrades, streaming, GTA VI, memory pricing).

**Open:** none technical. Awaiting his choice on 01 and 02 — both are his to make, and the document
is written so it works either way.

## Changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-28 | Initial record: six bundles, aesthetic specification, streaming bundle, add-ons, draft commercial terms, risks and open decisions. |
| v1.1 | 2026-11-28 | Official logo adopted; PDF quotation (7 pp, branded) replaces the HTML; interactive configurator added; Drive hosting and share links recorded in §9. |
| v1.2 | 2026-11-28 | Margin decision recorded: zero, cost-plus, services line visible; per-config cost split added to §6; decision 2 in §8 closed. |
| v2.1 | 2026-11-30 | Client-specification quotation reissued with the correct issue date (30 Nov) and validity (7 Dec); cover footnote date aligned; Drive link refreshed. |
| v2.0 | 2026-11-28 | Client sent his own specification; priced as written (₹2,77,200 / ₹3,34,639) and issued as `QTN-GPC-2026-12` with five recommended changes. New §10. |
| v1.5 | 2026-11-28 | WhatsApp button routed to the business number (+91 99520 87547) instead of a blank share sheet; contact details added to the PDF cover, page 7 and the configurator footer; PDF v1.3 issued. |
| v1.4 | 2026-11-28 | Payment terms corrected to 100% on order with the reasoning recorded; 50/50 withdrawn as unofferable; PDF v1.2 issued; configurator summary text matched. |
| v1.3 | 2026-11-28 | Issued to Anu; PDF re-rendered as v1.1 with the client name on the cover; configurator name field pre-filled; Drive links refreshed and stale uploads trashed; decisions 3, 4 and 6 in §8 closed. |
