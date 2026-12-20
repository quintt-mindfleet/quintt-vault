# B-04 — About page

> **SUPERSEDED (section spine only) — see `B-04p-about-nine-section.md`.**
> The A1–A6 spine in §2 below was authored here; it appears in no other vault document. The approved spine is `website-content-narrative-plan-v1.0.md` **§2a** — nine sections, Founder 2026-12-14. Five of those nine were never built from this package, and A4 was built on Home's six layer glosses instead of About's five principles. `B-04p` carries the nine-section rebuild. The copy approvals in §3.1–§3.3 and the measurements in §4–§5 remain valid and are carried forward.

**Status:** plan agreed by the Founder 2026-12-17. Build after B-03 close. **Gated items marked ⛔ must be supplied before the page can ship.**

---

## 1. What this page is for

About is where the company answers *why should this institution believe you*, in its own words, once. It is not
a product page and not a team page. The method lives here in depth (`#architecture`), because Home now carries
only its summary — the Founder's call on 2026-12-17.

The page has one obligation the others don't: **the vision is the largest type on the site.** Everything else
on About is arranged to make that statement land, and to show the people who are making it.

## 2. Page plan

| # | Section | System | Image | Motion | Job |
|---|---|---|---|---|---|
| A1 | Vision | full-bleed band | yes — new render | type scales down, image counter-drifts | the statement, `C30` verbatim |
| A2 | Mission | divided band, rice | no | rule draws left → right | one sentence, `C29` |
| A3 | Values | five columns, hairlines, plum | no | stagger wipe | five names, `C31`, no definitions |
| A4 | Architecture | image band + sticky rail | yes | pin | the six layers in depth, `#architecture` |
| A5 | Founders | split, portraits per §2.2 | portraits | text rises, portraits still | Anand, Vimal |
| A6 | Close | rice band | no | wipe | one action |

Two image bands, never adjacent. Within R1's limit of three. Portraits are the §2.2 exemption and do not
count as bands.

**Section rhythm:** dark · light · dark · dark-image · light · light-plum. No two adjacent sections use the
same surface or the same motion.

## 3. Copy — every string with its register ID

| Section | String | Source | Status |
|---|---|---|---|
| A1 | "To redefine how humans and intelligent systems collaborate, creating a world where autonomy serves purpose and innovation remains accountable." | `C30` | approved, verbatim |
| A1 | "Company vision — aspirational, not a claim that it already exists." | register label | approved; render in **sentence case**, mono 11px, 50% rice |
| A2 | "To build governed AI infrastructure that institutions can adopt without being asked to trust a vendor." | `C29` | approved, verbatim |
| A2 | "Trust should be earned through what a system can demonstrate, with its limitations and conditions made clear — not assumed because of what it promises." | register | approved |
| A3 | Governance-First · Architect Mindset · Practitioner-Led · Compounding Intelligence · Built in India | `C31` | approved — **names only, no definitions** |
| A4 | "Governance built outside the model." | Home h2, approved | reuse |
| A4 | Three method paragraphs (QUINT acronym; "Every governed answer begins…"; "Every claim in the answer carries a citation…") | approved v3.1 | reuse, do not reword |
| A4 | Six layer glosses, 01–06 | approved 2026-12-17 | reuse verbatim |
| A5 | Anand Ganesan — Founder & Chief Architect, bio, LinkedIn | live site, supplied 2026-12-17 | reuse, see §3.1 |
| A5 | A. Vimal Christopher — Chief Business Officer (CBO), bio | live site, supplied 2026-12-17 | reuse, see §3.1 |
| A5 | Manoprathaban S — Engineering Architect | live site | reuse |
| A5 | Hemalatha T — Engineer | live site | reuse |
| A5 | Hariharan Rajesh — Engineer | live site | reuse |
| A5 | "The method travels beyond the founder." + lead | live site | reuse |
| A6 | closing line | ⛔ **not supplied** | **gate** |

**No unapproved string may render.** Where a gate is open, the element is omitted, not filled with
placeholder prose. A section with no copy shrinks; it does not invent.

### 3.1 The people section — five people, three parts

The live site (`quintt.co.in/about#people`) is the source. **The team is five, not two** — founders plus an
engineering group — and the framing that earns the group its place is *the method travels beyond the founder*.

**A5.1 Founders** — portrait 4 columns, bio 6 columns, hairline between rows.

- **Anand Ganesan** — Founder & Chief Architect · label *Founder / architecture*
  Bio (published): "Fifteen years structuring enterprise execution across BPO, banking, and distribution —
  100+ automation bots deployed across 20+ countries, and a Six Sigma Black Belt. That experience produced
  one conviction: execution fails not for lack of effort, but for lack of structure. Quintuple is the
  structure — and I = MC², Intelligence = Models × Context², is its thesis. We build Intelligence as a
  Governed System: intelligence designed to operate within clear boundaries."
  Text link: LinkedIn → `linkedin.com/in/anandg148`. Text, not an icon, `rel="noopener"`.
- **A. Vimal Christopher** — Chief Business Officer (CBO) · label *Business / operations*
  Bio (published): "Vimal leads business growth, sales, and operational execution at Quintuple. He brings
  broad experience in strategic planning, enterprise operations, organizational leadership, and performance
  management. His background spans financial services, business transformation, technology-enabled
  solutions, and process excellence. At Quintuple, he focuses on translating the company's governed
  technology into durable customer, commercial, and operating outcomes."

**A5.2 Engineering transfer** — no portraits; only the two founders have photographs, and §2.2 grants the
exemption to founders. Heading: *The method travels beyond the founder.* Lead: "The engineering group
carries the governed method from design through delivery." Then three hairline rows, name + role + one line:

| Name | Role | Line |
|---|---|---|
| Manoprathaban S | Engineering Architect | Leads Quintuple's core engineering function and led the team building Quintuple Distribution. |
| Hemalatha T | Engineer | Contributed to the engineering of Quintuple Distribution as part of the team applying the governed method to its build. |
| Hariharan Rajesh | Engineer | Contributed to the engineering of Quintuple Distribution, working with the team through its build and delivery. |

**Labels are sentence case.** The live site prints `FOUNDER / ARCHITECTURE` and `BUSINESS / OPERATIONS` — uppercase
tracked labelling is banned (§5). Render *Founder / architecture*, *Business / operations*.

**Three things need the Founder before they render:**
1. Anand's bio turns from third person to first person mid-paragraph — "That experience produced one
   conviction… and I = MC²… is its thesis. We build…". Either the whole bio stays third person, or the last
   two sentences become a signed statement. Not both in one block.
2. The counts — "Fifteen years", "100+ automation bots", "20+ countries", "Six Sigma Black Belt" — are
   attestable personal claims and need register IDs before they are treated as verified copy.
3. Hemalatha's and Hariharan's lines are near-identical. Either differentiate them, or collapse the group to
   one paragraph plus three names and roles, which reads stronger than three sentences saying the same thing.

### 3.2 Approved 2026-12-17, second round

**Bridge line — approved, option A.** Sits between `C46` and the six cards, in both bands (Home method,
About A4). It is the only new string on the site since the glosses, and it carries no claim `C46` does not:

> "Six layers carry it. None of them is the model."

**Anand's bio — third person throughout, approved.** Replaces the published version, which switched from
third to first person mid-paragraph. Counts are preserved and **still await confirmation**:

> "Fifteen years structuring enterprise execution across BPO, banking and distribution — 100+ automation
> bots deployed across 20+ countries, and a Six Sigma Black Belt. That experience produced one conviction:
> execution fails less from a lack of effort than from a lack of structure. Quintuple is that structure.
> Its thesis is I = MC² — Intelligence = Models × Context² — and from it the company builds Intelligence as
> a Governed System: intelligence designed to operate within clear boundaries."

**A1 image — approved.** Candidate A, 1699×926, subject at the right edge. Replaces the `fig-05`
placeholder. Grade is the shipped band grade; the subject must sit in the open zone, right of the `.90`
station at 74.4%.

**Engineer lines — differentiation requested, not yet supplied.** The two lines are held as published until
the Founder supplies one distinguishing fact each; rewriting them without a fact would be invention.

### 3.3 Approved 2026-12-17, third round — the last copy decisions

**A6 closing line — approved, option 1.** The page now ends on a sentence instead of three names:

> "Ask us the question we cannot answer yet. It is how the rest of this was built."
> Action: **Talk to us** → `/contact?cta=about_closing_talk`

**Anand's counts — confirmed current by the Founder.** Fifteen years, 100+ automation bots across 20+
countries, Six Sigma Black Belt. Carried as `C47`, a personal credential claim, never aggregated into a
company statistic.

**Engineer lines — left as published.** Differentiating them would need a fact per person that does not
exist in the record, and inventing one is the failure this pass was convened to fix. They stand, near
identical, and that is the honest state.

## 4. Layout

Grid `1348px / 12 col / 16px`. Type roles: three per section, never four.

**A1 Vision** — full-bleed band, `min-height: 78vh`, image full-bleed at 100% width, scrim `.90` from the
left edge falling to `.12` (same falloff as Home's bands). Vision statement set at
`clamp(34px, 4.4vw, 60px)`, `line-height: 1.06`, measure 900px, Instrument Serif, rice. It is the largest
type on the site; the hero's `d1` is 58px and this may exceed it. Label sits under the statement, above a
hairline, with 24px clearance.

**A2 Mission** — rice surface, ink text. `H2` role for `C29` at `d2`, measure 26ch. Supporting line at lead
size (17px), 52ch, `body` colour, separated by a hairline rule that animates its width 0 → 100%.

**A3 Values** — plum surface. Five columns, `gap:0`, vertical hairlines `rgba(247,233,215,.18)` between
columns, each name in Instrument Serif `d3` at 24–26px. No numbering, no icons, no descriptions. Below
1080px: two columns, then one, hairlines becoming horizontal.

**A4 Architecture** — image band. Rail spans 4 columns (`position:sticky; top: 96px`), cards span 5, window
of image left open at the right. Cards opaque `#1E0C11`. Above the cards, a hierarchy block: two stacked
rows, `GOVERNANCE` over `MODEL`, hairline between, label + one word each — the diagram is type, not an SVG
asset. Pin travel = rail height − card column height; if under 200px, widen the gap rather than adding copy.

**A5 Founders** — rice surface. Two rows, each a split: portrait 4 columns (max 40%), bio 6 columns. Portrait
`aspect-ratio: 4/5`, square corners, natural grade — **no matcha, no plum, no duotone, no hover**. Name in
Instrument Serif `d3`, role in mono 11px 50% ink, two lines of bio at 15px. Alt text = name + role.

**A6 Close** — rice band, one line, one CTA (plum fill, matcha inset). Nothing else.

## 5. Motion map

Every section declares and ships a scroll-linked behaviour; all reverse on scroll-up except counters (none on
this page).

| Section | Behaviour | Detail |
|---|---|---|
| A1 | scale on scroll | image `scale(1.06 → 1.0)` as the band enters; type translates `y` at 0.35× scroll so the statement drifts up slower than the image |
| A2 | rule draws | hairline `scaleX(0 → 1)` at 60% viewport entry, `600ms`, easing `cubic-bezier(.22,.61,.36,1)` |
| A3 | stagger wipe | five columns reveal in sequence, 60ms apart, translate `y` 18px + opacity, once per direction of travel |
| A4 | pin | rail pinned while cards scroll past; image counter-parallax at 0.12× |
| A5 | text rises | bio rows translate `y` 24px → 0; portraits remain **completely still** |
| A6 | wipe | the standard S7 wipe |

Reduced motion: everything resolves instantly, nothing hides. No `will-change` left on ancestors of the
sticky rail (§1.7 / sticky-killers).

## 6. Imagery

**A1 needs a new render.** Existing renders carry their subject at 38–49% of frame, which is where the type
goes — the vision statement would sit on the brightest part and force the scrim back over it.

Brief for A1: *a concept render of a threshold or aperture seen from inside a dark room, with a single
source of light crossing it — vertical composition, subject on the RIGHT third, no people, no faces, no
hands, no text, no logos, no UI, no scene narrative.* Two candidates. Founder picks. Until one is chosen,
A1 uses `fig-05` as a placeholder and the package is not shippable.

**A4** reuses an existing band render; same brief constraint — subject right of centre.

**Founder portraits — supplied 2026-12-17.** The real photographs are already in the code repo at
`public/images/team`. They are the §2.2 exemption: natural grade, square corners, `4:5`, max 40% of the
section, alt text = name + role, no hover. A landscape original is cropped with `object-fit:cover` and
`object-position:center 30%` so no head is cut; the crop is reported, not eyeballed.

**Still gated:** role titles and two lines of bio per founder (invent none), and the closing line. If the
repo carries pre-existing team copy, it is reported for approval and **not rendered** until the Founder
confirms it — pre-existing is not the same as approved.

## 7. Acceptance

1. `.90` station at the right edge of each copy block + 10px, measured at 1440 / 1200 / 1024 / 768 / 390.
2. Every image spans 0–100% of band width, one plane, no seam, no window.
3. Cards and any panel on a band are opaque. Nothing else is translucent over imagery.
4. Six sections, six distinct behaviours, all reversing. Pin travel reported.
5. Type roles: three per section. Count them.
6. Zero unapproved strings rendered. List every string with its ID in the report.
7. Portraits: natural grade, square corners, alt text present, `aspect-ratio: 4/5`, max 40% width.
8. No horizontal overflow at 320px.
9. Anchor `#architecture` exists and resolves on A4.
10. Reduced-motion pass: nothing hidden, nothing moving, layout identical.

## 8. Report

```
B-04
1. Sections built: N, with the behaviour of each
2. .90 station per band per width, and the copy edge it is measured from
3. Image spans per band per width
4. Type-role count per section
5. Strings rendered, each with its register ID   (flag anything without one)
6. Pin travel at 1440, and confirmation the rail is not inside a transformed ancestor
7. Portrait: dimensions, aspect, grade (state "natural"), alt text
8. 320px overflow, reduced-motion check
9. Screenshots: full page at 1440, each section at 390
```

---

## Appendix — the governing rules, embedded

Arena 2 works in the code repo and cannot fetch the vault. `DESIGN.md` follows verbatim; where it and this
package disagree, **this package wins for About's layout, DESIGN.md wins for the system.**


<!-- BEGIN DESIGN.md -->

# DESIGN.md — Quintuple site system

This file is normative. If code disagrees with it, the code is wrong.
Commit verbatim at repo root.

---

## 0. The direction

**World:** a room where the record is kept — paper, plum, ruled hairlines, one lamp.
**Moments:** the full-bleed image bands, and the numbers. Everything else stays quiet.
**Signature:** hairlines that run one step past the grid.
**Never:** uppercase tracked labels, pill badges above a headline, mid-dot metadata strings, image thumbnails, one layout system for a whole page.
**Template test:** substitute a competitor's name. If the page still works, it is not ours.

---

## 1. The spine — four constants

Nothing in the codebase may invent a value outside these.

### 1.1 Grid
`max-width: 1348px` · `12 columns` · `gap: 16px` · page padding `16px`.
Every system — full-bleed, band, split, bento, dark band — snaps to these columns.

### 1.2 Spacing scale
`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128`
Exposed as `--s1…--s10`. Section padding `96` (`--s9`) desktop, `64` on tablet. Cell/card padding `24` (`--s5`). Gutter `16` (`--s4`).
**No literal padding values.** A `padding: 26px` anywhere is a defect.

### 1.3 Type roles — three per section, no more
| Role | Spec |
|---|---|
| `d1` display | Instrument Serif 400, `clamp(40px,5vw,68px)/.97`, `-.02em` |
| `d2` section | Instrument Serif 400, `clamp(28px,3.2vw,42px)/1.03`, `-.014em` |
| `d3` card | Instrument Serif 400, `clamp(21px,1.9vw,26px)/1.14`, `-.006em` |
| `lead` | Inter 400 `17px/1.6`, max 48ch |
| `b` body | Inter 400 `15px/1.62` |
| `meta` | Inter 500 `12px/1.4`, sentence case, 55% ink |

**Serif is display only.** Body, meta, buttons, nav and labels are Inter.
**Mono is numerals only** (`₹10,000`, `180+`, `01`–`06`) — it is a signature, not a label style.
Italic only on an `h1`'s closing phrase. No other italics.

### 1.4 Seam
Systems change only at a `64px` paper gap (`--s8`). A full-bleed band never butts directly against a bento edge.

### 1.5 Surfaces
Radius: `12px` cells and image frames, `6px` buttons, `0` bands.
Palette: paper `#EDE7DE` · white `#FBF7F1` · plum `#3D1219` · plum-deep `#2C1016` · ink `#2A1519` · body `#4E3B3A` · line `rgba(61,18,25,.14)` · rice `#EDE7DE` · matcha `#95CA41` (signal only: live dots, one CTA moment per page).

### 1.6 Signature rule
`.oh` — a hairline that overhangs the content edge by one step (`right: calc(var(--s5) * -1)`). Used on ruled paragraph rows, band dividers and card footers. It is the only decorative device in the system.

### 1.7 Nested grids — the collapse rule
A 12-column grid may only contain **direct children that declare a span**. A child that
declares nothing falls into column 1, which is 1/12 of the page (~110px), and its own
`7fr 5fr` then resolves inside that track: headings wrap one word per line, paragraphs
wrap at eight characters.
- Any wrapper placed inside a 12-column grid must declare `grid-column: 1 / -1` (or an
  explicit span) — never nothing.
- Every grid child gets `min-width: 0`, so an unbreakable word can never force a track
  to min-content.
- A layout rule that looks like a spacing or alignment problem on a narrow column is
  almost always this. Check track width before touching type or padding.

---

## 2. R1 — imagery is a place, never an object

1. Every **generated** image is a **full-bleed section background**. No image cards, tiles, thumbnails, bento image cells, or "featured image" blocks. Ever. The only images that are not full-bleed are real photographs of named people, under §2.2.
2. **Maximum three image bands per page**, and never two adjacent.
3. Every image band uses the **veil** pattern (§2.1): overscanned 118%, directional scrim, content on the same 12-column grid.
4. Type over an image sits only where the scrim is **α ≥ 0.90** — a geometric rule, checked with a ruler, not a photometer (§2.1). Max two columns of text per band.
5. No captions with plate numbers. A short sentence only if the image carries a specific claim.
6. Alt text describes the metaphor in plain words, never the file name.
7. Never a stock, scraped or externally sourced image. No people, faces, hands, text, logos or UI in any *render*. Real photographs of the founders are governed by §2.2.

### 2.1 The veil

**The contrast guarantee.** A fixed scrim over a moving image cannot be proven by sampling
pixels: endpoints do not bound intermediate luminance, and any set of samples misses the
pixels it did not see. So the guarantee is geometric.

> Type is placed only where the scrim is **α ≥ 0.90**. Against a pure-white image that yields
> **13.3 : 1** at α .90 (11.7 at .86, 9.4 at .80). Nothing below .90 may carry text.

**Correction, 2026-12-17.** The figures `5.76 / 5.09 / 4.81` quoted in v3.5e through v3.5i were wrong —
they had been computed against the wrong backdrop. Recomputing properly: a .90 scrim over pure white
composites to `rgb(42,32,34)`, and rice on that is **13.27:1**, not 5.76. The rule was never wrong and
it stays; the number that justified it was. Anything that cites the old triple is quoting a defect.

**Scrims are square.** `90deg` or `to top`, never an angle. With an angled gradient the .90 crossing
moves with height — at `100deg` a text box spanning the band varies by 17 points of width from top to
bottom — and a ruler measured in x silently passes text sitting at α .80.

**The ruler measures text, not containers.** Project the furthest corner of *every* text box onto the
gradient axis — the `h1`/`h2`/`p`, and the text inside cards and ledgers, which is the part v3.5f forgot
— and set the .90 stop at that projection + 10 points. Never `.veil-in`: it is a full-width wrapper with
no text in its right half.

Verification is four numbers per band: furthest text projection %, .90 stop %, stop ≥ projection + 10,
and the **retention** of the exposed rectangle (§2.1.2) — composite mean light ÷ graded mean light, both
over that rectangle. Retention ≥ **75%**. It is a ratio, so a deliberately dark render passes and a
scrimmed one cannot.

Retention is only defined over the exposed rectangle. Measured over "everything right of the stop" on
Home it returns 46 / 66 / 30% — but that is measuring the card surfaces, not the picture (§2.1.2).

### 2.1.2 The exposed rectangle — the picture needs somewhere to be

On Home at 1440px there is no empty region on an image band: copy reaches 43.5%, the method cards reach
93.1%, the ledger 95.3%. The right side of those bands is not open image — it is cards. Opening the scrim
there changes nothing the reader sees, and it *lowers* contrast, because the cards are not opaque.

So every image band declares **one exposed rectangle**: contiguous, no type, no card, no ledger, no control,
at least **12% of the band area**. Retention is measured only there. A band that cannot name its exposed
rectangle fails the picture test whatever the scrim does — the layout is hiding the image, and no alpha
value repairs a layout.

That was the other half of the defect: not only was the scrim too heavy, the band had nowhere for a picture
to be.

### 2.1.4 Why no brightness metric survives — retire them all

Four metrics were tried on Home's bands in one week. All four were wrong, and each was wrong in a way
that a screenshot would have caught immediately:

| Metric | What it did | Why it failed |
|---|---|---|
| Rightmost-20% mean ≥ 70 | fixed pixel floor | the right edge is the emptiest part of these renders |
| Retention ≥ 75% | ratio, composite ÷ graded | 88% of near-black is near-black — passes an empty window |
| Window p95 ≥ 70 | absolute, inside the window | correct, but the window was aimed at floor |
| Right-third p95 ≥ 70 | absolute, right of centre | the subject sits at 38–49% of the frame, not at 70% |

The last one is the instructive failure: the subject of every render is near the middle of the frame,
which is *where the copy goes*. So the bright part of the picture is always under the heaviest part of
the scrim. That is not a defect to be measured away — **it is the definition of a full-bleed image with
text on it.** Dimming where the words are is the whole mechanism.

So the band's acceptance is **geometric and nothing else**:

1. The image spans 0–100% of band width, one continuous plane, no window, no strip, no seam.
2. The scrim reaches .90 at the copy's right edge and falls away monotonically after it.
3. Anything that carries text and is not the copy — cards, ledger rows — carries its own opaque surface
   or film, so its contrast is independent of the image.
4. No element may sit where the scrim is below .90 unless it satisfies 3.
5. Whether the picture *reads* is the Founder's eye on a screenshot. Not a number.

Any future proposal to reintroduce a brightness threshold must first explain why it cannot be turned into
a screenshot. The answer, so far, has always been that it can be.

### 2.1.3 The window is vertical

The exposed rectangle is a **column**, not a floor. A bottom strip is a fraction of band height, and band
height belongs to the content — it came back 5.8 / 15.9 / 27.5% against a 12% floor and could not be held.
A column is a fraction of width, so it is the same number at every height.

| Band | Columns | Window |
|---|---|---|
| Hero | copy 7 | 5/12 — 41.7% |
| Method | copy 4 · cards 5 | 3/12 — 25.0% |
| Limits | copy 4 · ledger 5 | 3/12 — 25.0% |

The scrim runs `to right`: .95 → .93 at 42% → .90 at `calc(100% - var(--window) - 14px)` → .12 at
`calc(100% - var(--window))` → .10. The .90 station is a straight vertical line 14px inside the window,
so the ruler is exact and no gradient carries an angle.

**The window must contain the subject, not just the picture.** A window is a crop, and these renders
carry their subject in the middle 40% of the frame — fig-01 at x .485, fig-02 at .387, fig-05 at .438.
A side window that simply takes the last columns shows floor. So each image band declares a focal point
and the layer is scaled to `--zoom` (150%) to buy horizontal freedom; the subject is centred in the window.

**Retention cannot detect an empty window.** It is a ratio: 88% of near-black is near-black. The absolute
test is the one that bites — the window's **95th percentile luminance ≥ 70/255**. Below that the window is
a dark panel with a picture somewhere else. Both numbers are required, per band, or the band fails.

Below 900px there is no vertical room — a 25% window is 98px of 390 and reads as a sliver, not a picture.
The window lies down: full width, **300px**, placed between the copy and the cards. That is the only
horizontal window in the system, and it exists because the constraint does, not because the treatment varies.

### 2.3 A surface over an image is opaque

A card, ledger panel or input floating on a band may not be translucent. At 84% opacity, 16% of whatever the
image is doing arrives under the type, so contrast becomes a function of the photograph — the defect class
§8 exists to prevent. Over an image, card surfaces are **opaque** (§7 dark surface, solid), and the scrim
then only has to protect the copy column.

### 2.4 Backdrop-filter — one exception, and it must not be load-bearing

`backdrop-filter` is permitted **only in the sticky header**, where it is chrome rather than a text surface.
It sits on a film of `rgba(20,8,12,.92)` so that deleting the blur changes nothing about legibility. Everywhere
else — cards, panels, modals, in-page sections — it is removed and replaced with an opaque surface.

### 2.1.1 Why α is a value and an extent, not just a value

At α .90 only a tenth of the image survives compositing. `fig-01`'s brightest structure is 202/255;
under .90 over `rgb(18,7,10)` it renders at **31** — against a scrim of 18. The image is not dimmed,
it is deleted. Three mechanisms were stacked and all three were global: `brightness(.95)`, a
full-surface plum multiply at .24, and the scrim. Only the scrim needs to be global.

So: the scrim carries the contrast and stops where the text stops. The grade lifts the open side
rather than dulling it. `backdrop-filter` and glass panels are never the answer — they blur a
31/255 image into a 31/255 smear, they un-prove the contrast (a panel's effective alpha depends on
what is behind it), and they turn the image back into an object.

```css
.veil{position:relative;overflow:hidden;isolation:isolate}
.veil-bg{position:absolute;inset:0;z-index:0}
.veil-bg img{width:100%;height:118%;margin-top:-9%;object-fit:cover;filter:var(--grade-hero)}
.veil-bg::after{content:"";position:absolute;inset:0;background:var(--plum);
  mix-blend-mode:multiply;opacity:.12}
.veil-bg::before{content:"";position:absolute;inset:0;background:var(--matcha);
  mix-blend-mode:overlay;opacity:var(--grade-matcha,.46)}
.veil-scrim{position:absolute;inset:0;z-index:1;pointer-events:none}
/* .90 zone runs to 46% so any text block that spans the band is still covered */
.veil-l .veil-scrim{background:linear-gradient(90deg,
  rgba(18,7,10,.95) 0%,rgba(18,7,10,.92) 30%,rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.45) 58%,rgba(18,7,10,.18) 74%,rgba(18,7,10,.12) 100%)}
.veil-b .veil-scrim{background:linear-gradient(to top,
  rgba(18,7,10,.95) 0%,rgba(18,7,10,.92) 30%,rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.45) 58%,rgba(18,7,10,.18) 74%,rgba(18,7,10,.12) 100%)}
.veil-in{position:relative;z-index:2;max-width:1348px;margin:0 auto;padding:0 16px;width:100%}
```

Below 1080px the scrim is a single directional gradient that stays at or above .90 across the
whole band (`170deg: .95 → .92 55% → .90 100%`), and the band loses its fixed `min-height`.
It stays full-bleed.

The **image grade** is one recipe, four strengths, CSS only:

```css
--grade-hero:    saturate(.46) contrast(1.18) brightness(1.06);  /* matcha .46 */
--grade-method:  saturate(.46) contrast(1.18) brightness(1.06);  /* matcha .34 */
--grade-calm:    saturate(.46) contrast(1.18) brightness(1.06);  /* matcha .22 */
/* the plum multiply is .12, not .24 — it tints the palette, it does not darken the picture */
```

---

### 2.2 Portrait exemption — founders only

Generated imagery is never a portrait (R1.7). **Real photographs of named people are the one
exception, and only on About.**

- One portrait per founder, in its own column inside a split section. Never full-bleed, never
  a background, never a card, never a bento cell, never cropped into a banner or a band.
- Max 40% of the section width. Natural grade: no matcha wash, no duotone, no plum multiply.
  A face is not a surface we tint.
- Square corners, one portrait per person, no hover effect, no overlay text.
- Alt text is the person's name and role.
- If a portrait is not available, the section is text-only. Never a placeholder silhouette,
  never a generated face, never a stand-in.

---

## 3. Six systems — one per section, never mixed inside a section

| System | Use when | Never |
|---|---|---|
| **Full-bleed image** | one decisive claim, one action | putting two messages in it |
| **Divided band** | evidence, numbers, status | wrapping the items in cards |
| **Split 7/5** | an argument beside its supporting detail | equal 50/50 columns |
| **Bento** | 4–6 comparable objects | an image cell, or more than 6 objects |
| **Dark full-bleed** | confrontation: limits, security, warnings | using it for ordinary content |
| **Sticky rail + column** | long reading with a fixed anchor | more than one rail per page |

A page uses at least three different systems. A page using one system throughout is a defect.

### 3.1 Cards over a veil
Allowed only when the cards are the *content* of an image section (e.g. the governance
layers over the field image), never to decorate text.
Recipe: `background: rgba(30,12,17,.84)` · `border: 1px solid rgba(237,231,222,.16)` ·
`border-radius: 12px` · `padding: 16px 16px 20px` · hover border `rgba(237,231,222,.34)`.
**No `backdrop-filter`** — frosted glass is the trend-swap the banned list forbids. The
card is a machined panel, near-opaque, with a hairline edge.
Layout: the image section becomes a split — copy in columns 1–5, cards in columns 7–12,
two abreast. Two supporting cards (`Upstream`, `Downstream`) sit under the copy.

---

## 4. Motion contract — mandatory, on every section

**Rule M1.** Every section declares at least one *scroll-linked* behaviour. A section that only appears is incomplete.

**Rule M2.** Every scroll-linked behaviour is a **pure function of scroll position** (`p`), so it reverses when the user scrolls up. A class toggle on entry is banned. `toggleActions` must never be `"play none none none"`.

**Rule M3.** Three primitives only:
| Primitive | Use |
|---|---|
| **scrub** | continuous, position-linked: parallax, masks, draws, keyed opacity |
| **toggle-reverse** | enter/exit transitions that should resolve |
| **play-once** | **odometer numerals only** — see §4.1. A number rolling backwards reads as a bug |

**Rule M4.** Budget: at most **two** scroll-linked effects per viewport; no continuous or idle animation; hover motion only on interactive elements.

**Rule M5.** One owner per property. A load timeline and a scrub never animate the same property on the same element.

**Rule M6.** No two sections on a page share the same primary behaviour.

**Rule M7.** Under `prefers-reduced-motion: reduce` every scrub is skipped, every element sits at its end state, sticky/pin becomes `position: static`. Nothing is left mid-transition.

**Rule M8.** Nothing depends on JS to be readable. A `js` class on `<html>` scopes all motion CSS; without JS the page is final-state visible.

### 4.1 Odometer numerals
Numbers roll, they do not fade or count.
- Each digit is a 1em window over a column of `0–9`; the column translates to `-Nem`.
- Duration `1.15s`, easing `cubic-bezier(.16,.84,.44,1)`, `70ms` stagger per digit,
  left to right. Prefix (`₹`) and suffix (`+`) are static.
- **Forward only.** No reverse, ever — this is the one exception to M2.
- It may **replay only after the element has left the viewport entirely**. It never
  replays on a small upward scroll.
- Reduced motion: set the final transform with no transition.
- No JS: the final number must already be in the HTML.
- Accessibility: the digits are `aria-hidden`; a visually hidden text node carries the
  real value (`180+`). A screen reader must never receive a column of 0–9.

**Rule M9.** Only `transform` and `opacity` animate, plus `clip-path` for wipes. `will-change` on at most four elements. `ScrollTrigger.refresh()` after fonts and image decode.

---

## 5. Banned tells (audit list)

Uppercase tracked labels · pill badges above a headline · mid-dot metadata strings · plate numbers and captions · chapter numerals (`04 /`) · drop shadows on cards · gradient text · glass panels on text (§2.4 for the header exception) · emoji · more than one accent colour per screen · centring a composition to hide an empty column · an empty grid cell · any literal spacing value · a competitor's name fitting the layout.

---

## 6. Definition of done for any page

1. At least three of the six systems, each justified by its content.
2. Every section carries a declared motion behaviour in its build package's motion map.
3. Scroll down then up: everything reverses except count-ups.
4. Reduced motion: everything resolves instantly, nothing hides.
5. Imagery: full-bleed only, ≤3 bands, never adjacent. Only About carries portraits (§2.2).
6. No literal spacing values; no uppercase labels; no pills above headlines.
7. Substituting a competitor's name breaks the page.
8. Every component is one from §7. A page does not invent a second card, a second button or a
   second footer.

---

## 7. The component register — what Home established

Home is the reference build. Every later page uses these components and **invents none of
its own.** A page that needs something new proposes it here first, so the register stays the
single source.

| Component | Where it lives | Rule |
|---|---|---|
| **Card (elevation L1)** | any card, any page | `#FCF3E6`, border `rgba(61,18,25,.09)`, radius 16, pad 32 (24 on stat cells), shadow `0 1px 1px rgba(61,18,25,.03), 0 10px 28px -12px rgba(61,18,25,.13), inset 0 1px 0 rgba(255,255,255,.75)`, hover `--lift:-2px`. Dark surface: rice film 6%, border `rgba(247,233,215,.13)`, top highlight .07. **One elevation site-wide** — nothing else is elevated |
| **Card title** | card top | Instrument Serif `d3`. Never Inter, never uppercase, never tracked |
| **Primary CTA** | one per page | plum fill + `inset 0 -3px 0 0 var(--matcha)`; rice fill on dark. Header buttons carry no inset. Matcha is never a button fill |
| **Input** | forms | `#FCF3E6`, border `rgba(61,18,25,.12)`, radius 10, no shadow |
| **Logo plate** | header, footer, over images | the unmodified PNG (SHA `df830b5…a314`) on a `--logo-bg` plate, radius 9px at 1.28× padding, rendered 72 / 44 / 32px. `--logo-bg`: plum on rice · rice on plum · `rgba(20,8,12,.72)` over an image. The artwork is never recoloured, re-cut or redrawn |
| **Image band** | ≤3 per page | §2.1. Full-bleed, veil, grade, α ≥ .90 under type |
| **Status row** | hero | sentence case, no bullets, no pills: `Academy live` · `Campus pilot` · `Distribution, one customer` · `Studio engaging` |
| **Ledger row** | limits, any list of rows | hairline `rgba(247,233,215,.2)`, label column 120px + 1fr, no table borders, no zebra |
| **Odometer numerals** | any number that counts | §4.1. Digits roll; never a fade, never a count-up |
| **Footer** | every page | five social links as **text**, never five tiles. No elevation |
| **Divided band** | values, specs | hairline rules, no boxes, no fills |

**Type roles stay three per section** (§1.3): a display line, a body, a meta. Four is a defect.

**Motion ledger** — seven sections, seven different behaviours, none repeated: S1 scale · S2 band
lines · S3 pin · S4 counter-parallax · S5 bento stagger · S6 zoom-out + row y-stagger · S7 wipe.
A new page may reuse a behaviour but not adjacent to itself, and never on the whole page.

**Page plan.** Before any page is built, its package states: the systems per section, the motion
per section, which §7 components are used, and every string with its register ID. No plan, no build.

---

## 8. One property, one writer

Three defects in one week had the same shape: two systems writing the same thing.

| Property | Writers that collided | Outcome |
|---|---|---|
| `grid-column` | page grid + section wrapper | track collapsed to 110px, headings one word per line |
| `transform` | scroll scrub + `:hover` | hover silently overwrote the scrub |
| scrim alpha | per-band grade + contrast fix | two sources of truth for the same number |

**The rule.** Any property may have exactly one writer. A second system that needs to influence
it composes through a custom property instead of writing it:

```css
.card{ --scroll-y:0px; --lift:0px; transform:translate3d(0,calc(var(--scroll-y) + var(--lift)),0) }
.card:hover{ --lift:-2px }
```
```js
el.style.setProperty('--scroll-y', `${y}px`)   // never el.style.transform = …
```

The same applies to gaps, spacing and colour: if two rules set the same value, one of them is
wrong and the other is about to be surprised. Before adding a rule, ask which existing writer
owns that property.

<!-- END DESIGN.md -->
