# B-03 v3.5b + v3.5c — card elevation and audit closure

Closes v3.5. Two things: the card depth pass (b), and a **finite** audit standard (c) that replaces "verify everything".

---

## Part A — v3.5b: card elevation (L1, decided)

Founder asked for depth. `DESIGN.md §1.5` says cards have no fill, which was the fix for five neutrals. Both survive: the card takes a **step** of rice, not a new hue.

### A1. The elevation

```css
.card{
  background:#FCF3E6;                       /* rice lifted ~4% toward white — a step, not a 4th colour */
  border:1px solid rgba(61,18,25,.09);
  border-radius:16px;
  padding:32px;
  box-shadow:
    0 1px 1px rgba(61,18,25,.03),
    0 10px 28px -12px rgba(61,18,25,.13),
    inset 0 1px 0 rgba(255,255,255,.75);    /* the light-catching top edge — this is the depth */
  transition:transform .32s cubic-bezier(.16,.84,.44,1),
             box-shadow .32s cubic-bezier(.16,.84,.44,1);
}
.card:hover{
  transform:translateY(-2px);
  box-shadow:
    0 1px 1px rgba(61,18,25,.03),
    0 18px 40px -14px rgba(61,18,25,.20),
    inset 0 1px 0 rgba(255,255,255,.80);
}
```

### A2. On plum — depth inverts

```css
.card--dark{
  background:rgba(247,233,215,.06);
  border:1px solid rgba(247,233,215,.13);
  border-radius:16px;
  padding:32px;
  box-shadow:0 12px 28px -14px rgba(0,0,0,.45), inset 0 1px 0 rgba(247,233,215,.07);
}
```
Shadows do almost nothing on dark; the film and the top hairline carry it.

### A3. Where it applies

| Element | Treatment |
|---|---|
| Bento cells, product cards, note cell | `.card` on rice · `.card--dark` on plum |
| Governance layer cards over the veil | `.card--dark` (keeps the near-opaque plum, gains the top highlight and soft shadow) |
| Stat / evidence cells | `.card`, padding 24 not 32 — they hold two lines, not a paragraph |
| Inputs, selects, textarea | `background:#FCF3E6`, `border:1px solid rgba(61,18,25,.12)`, `radius:10px`, no shadow |
| Limits rows | **unchanged** — they stay a ledger, not cards |
| Header bar | **unchanged** — translucency already reads as layer 1 |
| Footer panel | **unchanged** — plum2 is already a filled surface |

**One elevation only.** A page with cards at two different depths reads as an accident. Radius 16 everywhere, padding 32 everywhere (24 on stat cells), one shadow recipe.

**Typography:** card titles stay **Instrument Serif**, `d3` role. Depth was the missing thing, not the typeface.

### A4. Contradiction to record in `DESIGN.md`

Replace the sentence in §1.5 that reads "Cards have no fill: `background: transparent` …" with:

```md
Cards carry one elevation: surface #FCF3E6 (rice lifted toward white — a step of the approved
colour, not a fourth neutral), border rgba(61,18,25,.09), radius 16, padding 32,
and a top inset highlight rgba(255,255,255,.75) that reads as light catching a raised edge.
On plum: rgba(247,233,215,.06) film, border rgba(247,233,215,.13), top highlight
rgba(247,233,215,.07). One elevation for the whole site; never two depths on one page.
Static surfaces (header bar, footer panel, limits ledger) take no elevation.
```

---

## Part B — v3.5c: closure criteria

### B1. Why the last audit could not close

The instruction "verify every conditional state / every video frame / every intermediate width" describes an unbounded set. A finite audit is not a weaker audit — it is the only kind that can pass. The three FAILs below are re-scoped, not waved through.

### B2. Card surfaces — the complete list

Audit exactly these ten components and no others. Anything not on the list is **out of scope for v3.5** and inherits its surface from the list.

| # | Component | States to record |
|---|---|---|
| 1 | Bento cell | default, hover |
| 2 | Product card | default, hover |
| 3 | Note cell (dashed) | default |
| 4 | Governance card over veil | default, hover |
| 5 | Stat / evidence cell | default |
| 6 | Input / select / textarea | default, focus |
| 7 | Accordion / disclosure item | collapsed, expanded |
| 8 | Table row | default, hover |
| 9 | Dialog / modal panel | open |
| 10 | Empty state, if any exists | empty |

**Pass test per row:** no literal colour value (token or documented constant only); `background`, `border`, `border-radius` declared; hover changes only border, shadow or transform — never layout, never colour of text. Report as `component | state | background | border | radius | pass/fail`.

A conditional state that does not exist in the build is reported as **N/A**, not FAIL. Absence is a fact.

### B3. Contrast — bounded, with a stated argument

Measure at **four widths** (390 / 768 / 1440 / 1920) × **two scroll states** (scrub start, scrub end), on **the darkest 40×40px rectangle behind each text block**.

Why two states is sufficient: the scrim is a fixed linear gradient over an image whose grade is fixed. Between the two scrubbed endpoints the background luminance moves monotonically, so the endpoints bound every intermediate value. **Intermediate widths and intermediate scroll frames are explicitly out of scope**, and this paragraph is the justification.

**Video, if any exists:** sample five timestamps — 0%, 25%, 50%, 75%, 100% of the shorter of (duration, 10s) — at the darkest rectangle. If no video is present, report N/A.

Pass: ≥ 4.5:1 for body and lead text, ≥ 3:1 for text ≥ 24px.

### B4. Uppercase labels — the ruling rule

Classify each of the six, then act:

| Class | Test | Action |
|---|---|---|
| **A — eyebrow** | an uppercase label sits above a heading and repeats information | **delete the element** |
| **B — frozen content string** | uppercase is in the content module, not CSS | set `text-transform:none` and re-case the string at render |
| **C — abbreviation** | DPDP, GST, PDF, FY27, API, SQL | **keep** — abbreviations are not labels |
| **D — button or control label** | uppercase on a button/tab/chip | convert to sentence case |

Post the six as `file:line | string | class | action taken` and act on A, B, D immediately. C needs no ruling. **Hidden and dynamic states are out of scope** — a label inside a closed menu is covered by the rule above when it opens, not by an exhaustive sweep.

### B5. The `/mindfleet` link — a real defect, not a reporting note

`/mindfleet` is not built; it redirects to `/about`. Per IA v1.3 it is intended to be a page (moonshot), and per the older architecture spec it 301s to `/about#architecture`. **The specs conflict and I am ruling for now:** until the page ships, every Home and footer reference to MindFleet links to **`/about#architecture`**, which exists and carries the method. Change the target to `/mindfleet` in the same commit that ships the page.

Report: the current `href` on Home's MindFleet card and in the footer, and confirm neither 404s or lands on a redirect for a product that does not exist yet.

### B6. Out of scope — declared

Anything not in B2, B3, B4 closes v3.5 and is not a defect of it. A defect found outside these is filed for the page that owns it, not retrofitted here.

---

## Part C — what closes v3.5

1. Card elevation applied, ten-row inventory attached (§B2).
2. Contrast table at four widths × two states, with the monotonicity argument stated (§B3).
3. Six uppercase labels classified and the A/B/D classes acted on (§B4).
4. MindFleet hrefs corrected to `/about#architecture` (§B5).
5. Everything committed per item and pushed. Five commits minimum: contract, elevation, uppercase, mindfleet, inventory.

That is the whole list. When those five are green, v3.5 closes and Home is done.
