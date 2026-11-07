---
title: "Website Archetype and Component Specifications"
type: system-document
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [designpod, ctopod, cmopod]
related:
  - "[[visual-identity-and-art-direction-v0.1]]"
  - "[[website-site-architecture-and-page-specs-v1.1]]"
  - "[[website-media-asset-spec-v1.0]]"
  - "[[website-build-backlog-and-acceptance-criteria-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-archetype-and-component-specs-v1.0.md
tags: [design-system, archetypes, components, layout, motion]
---

# Website Archetype and Component Specifications

Version v1.0 · 7 November 2026 · **Authority: how each archetype is built**
Parent: [[website-site-architecture-and-page-specs-v1.1]] (what each page contains) · [[visual-identity-and-art-direction-v0.1]] (register and tokens)

**The principle: 21 routes, 6 archetypes.** No route receives a bespoke design. Variation happens inside a slot, never by inventing a new one.

---

## 1. The six archetypes

| ID | Archetype | Routes | Count | Weight |
|---|---|---|---|---|
| **A** | Narrative spine | `/` | 1 | W5 |
| **B** | Product page | `/academy`, `/academy/programme`, `/campus`, `/distribution`, `/studio` | 5 | W5→W2 |
| **C** | Evidence page | `/proof`, `/security` | 2 | W4, inverted |
| **D** | Company page | `/about` | 1 | W3 |
| **E** | Conversion page | `/contact` | 1 | W1 |
| **F** | Document page | 6 legal + `404` + `500` | 8 | W0 |

`/kaniyan`, `/careers`, `/status` are P1 and out of scope until launch.

---

## 2. The weight scale

Weight is the only variable an archetype exposes. It controls block count, proof presence and inverse-band count.

| Weight | Body blocks | Proof block | Inverse surfaces |
|---|---|---|---|
| **W5** | 5–7 | Yes | 2, non-adjacent |
| **W4** | 5 | No | 1 |
| **W3** | 3–4 | No | 1 |
| **W2** | 3 | No | 1 (CTA only) |
| **W1** | 1 | No | 0 |
| **W0** | 0 | No | 0 |

**Global rule: never more than two inverse surfaces per page, never adjacent, never a full-black page.** Dark is punctuation.

---

## 3. Archetype B — the six slots

Invariant order. Every B page is these six slots; only the contents change.

| Slot | Contents |
|---|---|
| 1. **Hero** | eyebrow · display headline · dek · CTA pair · optional right column |
| 2. **Evidence rail** | 3–4 mono facts in hairline cells |
| 3. **Body blocks** | text + panel, or full-width text + spec table |
| 4. **Spec panel** | what it is / what it is not |
| 5. **Proof block** | product surface, or the refusal, or the story |
| 6. **CTA band** | inverse, one action |

### 3.1 Hero

| Element | Spec |
|---|---|
| Eyebrow | IBM Plex Mono 12px, uppercase, +0.06em, `--ink-muted`, preceded by a 1px 24px rule |
| Display | Hanken Grotesk 300, 72px desktop / 40px mobile, lh 1.05, −0.03em, max 3 lines, **max 12 words** |
| Dek | 19px, lh 1.6, `--ink-muted`, max 55ch |
| CTA pair | Filled `--accent` + outlined 1px `--ink` |
| Right column (≥1024px) | 5 of 12 columns — holds a surface at W4–W5, **stays empty at W2–W3** |

An empty right column is a signal, not an omission.

### 3.2 Evidence rail — the replacement for a logo strip

Full-bleed, 1px `--hairline` top and bottom, four equal cells divided by vertical hairlines. Each cell: mono value (14px) above a sans description (15px, `--ink-muted`).

**No logos. We have one NDA'd customer and piloting colleges; a logo strip would be the first false statement on the site.**

| Page | Rail contents |
|---|---|
| `/academy/programme` | `₹10,000` Stage 1 · `₹17,500` both stages · `25` sessions · `5` FDE modules |
| `/academy` | `2 of 6` functions · `DPDP-native` · `ap-south-1` · `v1.4` live instance |
| `/campus` | `6` institutional functions · `Aggregate-only` · `Demonstrated` · `DPDP` processor |
| `/distribution` | `Production-ready` · `1` prior customer · `0` live tenants · `₹1.5L` earned |
| `/studio` | *(none — W2)* |

Distribution's `0 live tenants` is the most credible element on the site. It renders in the **same weight and colour as every other fact** — never amber, never apologetic, never smaller.

Every rail value must exist in [[website-content-and-claim-register-v1.0]]. An unsourced rail is a defect.

### 3.3 Body blocks — two shapes only

**(a) Text + panel** — 6 columns text, 1 gutter, 5 columns panel. Panel: `--panel` fill, 1px `--hairline`, 2px radius, 32px padding.

**(b) Full-width text + spec table** — text at 6 columns, table spanning 10. Hairline rows, mono keys, sans values, no zebra striping.

**(c) Marginalia** — long-form text at 7 columns, 1px-ruled margin notes at 4 columns carrying sources, dates and caveats. Required wherever a claim needs its evidence visible beside it.

**(d) Dense table** — full-width terms, coverage or schedule table. The structural cure for symmetry.

**Block weight is a variable, not a constant.** Each block carries `tall` (3–5 paragraphs), `standard` (1–2), or `line` (one sentence). Padding follows weight — `tall` 104px, `standard` 88px, `line` 56px. **Two consecutive blocks of equal weight is a defect** (R6, [[website-copy-standard-hv1-conformance-v1.0]] §5).

### 3.4 Pricing — a spec table, not cards

Two rows, mono numerals at 32px, hairline borders. **No badges, no "most popular", no strikethrough, no countdowns.** A price is a fact, so it renders in the evidence register. The CTA sits immediately adjacent; the enrolment line follows in sans.

This single decision removes discount energy from the page.

### 3.5 Proof block

- **`/academy/programme`, `/academy`** — real screenshots in a bordered frame with a mono caption: `Learner record — live instance, 7 Nov 2026`. Never a mockup, never a stylised render.
- **`/academy/programme`** additionally carries the refusal in an inverse band.
- **`/distribution`** substitutes the story block — there is no live surface to show.

### 3.6 Per-page stacks

| Page | Weight | Body blocks, in order |
|---|---|---|
| `/academy/programme` | **W5** | The outcome → One programme, two stages → Stage 1 capabilities → Stage 2 FDE → Why Stage 2 requires Stage 1 → Pricing → Assessment and integrity |
| `/academy` | **W5** | What the platform does → Capabilities (6, as spec table) → Institution vs learner → Deployment model (2-of-6, ladder to Campus) → Framework coverage |
| `/campus` | **W4** | Six institutional functions → Department vs institution → Compliance readiness (NEP/NAAC/UGC) → Aggregate-only, never an individual → DPDP posture |
| `/distribution` | **W3** | The problem → What it does → The story → Status, stated plainly |
| `/studio` | **W2** | Positioning → Build / Rescue / Extend → IP and payment discipline |

---

## 4. Archetype C — evidence pages

`/proof` and `/security`. Character: **the page is itself the proof**, so the evidence density is highest and the inverse surface may carry the hero.

Special rules for C:

1. **One dark surface may be the hero** — the only archetype permitted to invert its opening.
2. Mono density is roughly double every other archetype.
3. **Every row carries a date.** Evidence without a timestamp is a claim.
4. **The "not proven" block is mandatory** and must be at least as prominent as what is proven.

### 4.1 `/proof` — W4, inverted hero

| # | Block | Surface |
|---|---|---|
| 1 | Hero — "The evidence" | **Inverse** |
| 2 | **The refusal, demonstrated** — the query runs, the boundary holds; mono caption naming the date and instance | Inverse |
| 3 | Evidence rail — `354` tests · `0` anon reads on `enquiries` · `ap-south-1` · last verified | White |
| 4 | What is proven — spec table: claim / how it is verified / date | White |
| 5 | **What is not yet proven** — limits stated plainly, including "proof by mechanism, not yet outcome-validated" | White, `--panel` block |
| 6 | Framework coverage — DPDP, RBI, IRDAI, EU AI Act, NIST, OWASP as a spec table | White |
| 7 | CTA | Inverse |

Blocks 2 and 3 are contiguous by design: the demonstration and its measurement sit together.

### 4.2 `/security` — W4

| # | Block | Surface |
|---|---|---|
| 1 | Hero — AWS-anchored posture | White |
| 2 | Controls table — region, encryption at rest and in transit, WAF, monitoring, backup, access control | White |
| 3 | **Data separation** — "the marketing database holds prospect data only; learner records never touch it" + the anon-key denial | **Inverse** |
| 4 | DPDP posture — processor position, sub-processors register, residency | White |
| 5 | Responsible disclosure | White |
| 6 | CTA | Inverse |

No security claim may appear here that is not verifiable in the AWS account today. See [[website-content-and-claim-register-v1.0]].

---

## 5. Archetype D — company page

`/about` — W3, editorial. The only page with long-form prose.

| # | Block | Surface |
|---|---|---|
| 1 | Hero — "Quintuple is the set of five" | White |
| 2 | The story — 4–5 paragraphs at 62ch, one pull quote | White |
| 3 | **The name** — the five: five principles, five values, five stakeholder groups; mono numerals | White |
| 4 | **`#architecture`** — MindFleet as the substrate. **Never a product, never a CTA, never priced** (D-NAME-06) | `--panel` |
| 5 | Team — **no photography**, typographic masthead: name, role, one line | White |
| 6 | Company facts — incorporation, location, funding discipline, as a spec table | White |
| 7 | CTA | Inverse |

**The team block is typographic by design.** Portraits would require a shoot we do not have and would read as stock. A hairline masthead is more credible and costs nothing.

---

## 6. Archetypes E and F

**E — `/contact`** (W1). Hero, the form, and nothing else. No decoration, no illustration, no testimonial. Form fields: intent (institutional / individual / media), name, email, institution, message, consent checkbox. Every submission writes to `enquiries` with consent, SLA and source stamped.

**F — legal set, 404, 500** (W0). One template: constrained measure (72ch), generous leading, mono for version and effective date, a contents rail on desktop. `/accessibility` is the only F page permitted visual opinion — a WCAG claim on an inaccessible page would be absurd.

---

## 7. Component inventory — 13, no more

| # | Component | Notes |
|---|---|---|
| 1 | Header | Sticky, transparent, backdrop blur, 1px hairline fades in on scroll |
| 2 | Footer | Category line, 4 products, Studio, legal set, `legal@quintt.co.in`, registered office |
| 3 | Eyebrow | Mono, uppercase, rule prefix |
| 4 | Display heading | Hanken 300, responsive scale |
| 5 | Dek | 19px, `--ink-muted`, 55ch |
| 6 | Button | filled · outlined · ghost |
| 7 | Evidence rail + cell | Hairline divided, mono value + sans description |
| 8 | Spec table | Hairline rows, mono keys, sans values |
| 9 | Feature block | Text + panel, and full-width + table variants |
| 10 | Surface frame | Screenshot container, caption slot, fixed aspect ratio |
| 11 | Inverse CTA band | Full-bleed, one action |
| 12 | Marginalia | Text + mono margin notes, for evidence-bearing long form |
| 13 | Dense table | Terms, coverage, schedule — the anti-symmetry element |

**If a page needs a fourteenth component, the page is doing something the system was not designed for — escalate before building it.**

Components 12 and 13 were added on 7 Nov 2026 under R6 (structural asymmetry). They are not decoration: without them the template can only render equal-weight sections, which the copy standard forbids.

---

## 8. Motion

Governed by [[visual-identity-and-art-direction-v0.1]] §7. No component may define its own animation. All motion is reveal-on-enter and plays once.

---

## 9. Acceptance

| # | Check |
|---|---|
| 1 | Every B page uses the six slots in order |
| 2 | No page exceeds its weight's block count |
| 3 | No page carries more than two inverse surfaces, or two adjacent |
| 4 | Every evidence-rail value traces to a claim-register row |
| 5 | No component outside the inventory of 11 |
| 6 | No photography, no gradient orbs, no particles, no 3D |
| 7 | Radii are 2px / 3px / 0 only |
| 8 | Provenance: no palette value from any reference document |
| 9 | No two consecutive blocks of equal weight |
| 10 | At least one dense element (component 12 or 13) per page of 300+ words |
| 11 | Accountability line present in the footer and dated |
