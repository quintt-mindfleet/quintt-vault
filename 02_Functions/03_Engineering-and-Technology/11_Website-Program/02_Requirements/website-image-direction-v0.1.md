# Website image direction v0.1 — concept renders (metaphor, not scene)

- status: DRAFT — Founder direction 2026-12-15 ("concept images, not the actual scenes"), pending contact-sheet approval
- supersedes: "no photography" guardrail. **New rule: no *scene* imagery.** Concept renders are in.
- rule of thumb: if an image could be mistaken for a photograph of a real event, it is wrong. If it can only be read as a rendering of an idea, it is right.

## 1. Why the distinction matters

| | Scene imagery (banned) | Concept render (approved) |
|---|---|---|
| Example | "an administrator at her desk at 6 PM, entering a record" | "thirty tangled filaments pass through a pane of glass; one clean line emerges" |
| Reads as | a fake photograph of something that never happened | a rendering of an argument |
| Failure mode | uncanny faces, plastic skin, wrong hands, wrong light | none — nothing is claimed to have occurred |
| Evidential risk | implies real people/places/work | none; it is openly a figure, not a record |

A render is a **figure**, not a record. It never implies a capability or a customer. It carries no claim, so the register stays clean.

## 2. One metaphor per idea (the whole site uses six)

Each image exists to make one sentence of approved copy visible. No image without a sentence behind it.

| ID | Metaphor | The sentence it illustrates | Where |
|---|---|---|---|
| IMG-01 | **The filter** — chaotic threads enter a pane of frosted glass; one clean line leaves | "AI infrastructure your institution can defend." / QUINT enforces before data crosses a boundary | Home hero; About method |
| IMG-02 | **The field** — nodes suspended on threads in a dark room; most connections dark, a few lit | "One system. Three layers. Every action governed." | MindFleet hero |
| IMG-03 | **The conduit** — parallel channels routing through machined junctions, one path tracked | "One connected operation." | Distribution (S7 proof) |
| IMG-04 | **The archive** — a dark room of identical stone columns; one face lit and open | "the answer is a record rather than a reconstruction" | Campus (S3) |
| IMG-05 | **The threshold** — a steel doorway, light behind, nothing visible through it | "What we cannot show you yet." | Home limits; Security hero |
| IMG-06 | **The bench** — a drafting table, instruments, a single sheet under a lamp | "Build with clarity. Deliver with confidence." | Studio hero |

Six images for the whole site. Not one per section — one per argument. Repeating a metaphor is better than inventing a seventh.

## 3. The look (non-negotiable, so the set feels like one library)

**Materials:** frosted glass, brushed steel, honed dark stone, taut thread, dust, thin haze. Real surfaces, real reflections.

**Light:** one soft key, deep shadow everywhere else, one small bounce. Volumetric haze only where it explains the light.

**Palette:** near-black with a plum undertone (`#1A0E12` → `#2A1519`). Highlights are a pale **warm white**, with at most a faint green cast. No second hue. The page supplies the accent colour, not the image.

**Camera:** medium-format look, 85mm, shallow depth of field, high dynamic range, restrained grade, fine grain.

**Banned in every prompt:** people · faces · hands · text · logos · UI · neon · purple-blue sci-fi · lens flare · glowing orbs/blobs · circuit-board patterns · holograms · sparkle particles · oversharpening · plastic CGI sheen.

**Why the bans matter:** every banned item is a tell. Neon + blobs + circuits is the "AI image" fingerprint — that's what made the earlier attempts read as generated.

## 4. Prompt template

Copy this and change only the `SUBJECT` line. The rest is what keeps the set coherent.

```
Cinematic architectural render, no people, no faces, no hands, no text, no logos, no UI.
SUBJECT: <one sentence — objects, scale, arrangement, and the single idea it carries>
Materials: real frosted glass / brushed steel / honed dark stone / taut fine thread, with visible
depth, weight and faint reflection.
Light: one soft key from <direction>, deep shadow elsewhere, one small bounce, thin volumetric haze,
fine airborne dust.
Palette: near-black charcoal with a plum undertone (#1A0E12 to #3D1219); pale warm-white highlights,
at most a faint green cast; no second hue.
Camera: medium format, 85mm, shallow depth of field, high dynamic range, restrained cinematic grade,
fine grain.
Explicitly avoid: neon, blue-purple gradients, lens flare, glowing blobs, holograms, circuit boards,
particles, oversharpening, plastic CGI sheen.
```

## 5. The six prompts

**IMG-01 · The filter** — 21:9 for the hero, 4:5 crop for About
```
SUBJECT: A tall vertical pane of thick frosted glass in a heavy brushed-steel frame stands upright
on a polished dark stone floor in a vast near-black room. Twelve to fifteen fine, restless filaments
of pale light enter from the left, bunch in front of the glass, pass into the pane; on the right a
single filament leaves alone, curving very slightly downward as if it has weight.
```

**IMG-02 · The field** — 16:9
```
SUBJECT: A dark monolithic wall of honed stone; in front of it a sparse three-dimensional field of
small spheres suspended at different depths on near-invisible vertical threads — some matte black,
some polished steel, a few softly lit. A handful of taut filaments connect them; the rest of the
connections are dark. Composition reads as ordered coordination, not a diagram: human scale,
precise spacing, focus falling off at the back.
```

**IMG-03 · The conduit** — 16:9
```
SUBJECT: A dark machine hall seen from a low three-quarter angle; six parallel channels of brushed
metal run away from the camera through machined junction blocks, most of them empty and in shadow.
One channel carries a thin line of pale light that stops at a junction and resumes beyond it.
```

**IMG-04 · The archive** — 4:5 or 3:2
```
SUBJECT: A dark room of identical square stone columns receding in a grid; every face is closed and
shadowed except one, which is lit from within and slightly open, revealing pale light and the edge
of a flat surface inside.
```

**IMG-05 · The threshold** — 21:9 and 4:5
```
SUBJECT: A tall steel doorway set into a dark concrete wall, seen straight on; pale light spills out
around the frame and across the floor, but nothing is visible through the opening — it reads as
brightness without an interior.
```

**IMG-06 · The bench** — 3:2
```
SUBJECT: A dark drafting bench under a single low lamp: one sheet of heavy paper, a straight edge,
a pair of dividers, a scalpel, a small stack of finished sheets squared to the corner. Everything
worn and used, nothing new; the rest of the room is black.
```

## 6. After generation (this is what stops it looking AI)

1. **Grade to one palette in CSS, not in Photoshop.** Every image gets the same wrapper: `filter: saturate(.62) contrast(1.06) brightness(.94)` plus an inner overlay of `--plum` at 12% in `multiply` — so six images made weeks apart feel like one library.
2. **Always caption.** Every image sits in a plate frame with a mono caption: `FIG. 01 — CAPABILITY PASSING THROUGH THE GOVERNANCE LAYER`. The caption is what converts a render into a *technical figure*. It is also the honest move: it declares the metaphor instead of pretending.
3. **Never behind body copy.** Images are their own band, or half the width with type beside them. Type on top only in the hero, over a scrim, and only for the H1.
4. **One image per viewport.** Maximum.
5. **Ship as WebP**, three widths (960 / 1600 / 2560), lazy below the fold, hero preloaded. Target ≤220 KB each at 1600.
6. **Alt text is the caption**, not "abstract image".

## 7. Register note

Concept renders carry no claims and need no register row. Their **captions** must stay metaphor-only: never "FIG. 01 — QUINT filters unsafe data" (a capability claim) — always "capability passing through the governance layer" (a description of the figure).

## 8. Open

- Palette: images are neutral warm-white on plum; the current live hero is cyan-teal. Decide whether the emissive runs **neutral/green** (sits with matcha) or **mint-teal** (cooler, more software). One or the other, site-wide.
- Logo: the live mark is orchid/purple. Either the mark is re-drawn in plum/rice, or the UI accent shifts toward the mark. Cannot stay both.

## 9. Hero prompt — issued 2026-12-15 (IMG-01, for Gemini)

Approved direction: plate 03 (`wireframes/plate-03-image.html`). Image must carry the metaphor *and* hold type — therefore the **left third is empty and dark by construction**, not by scrim.

### 9.1 Primary prompt (copy whole block)

```
A wide cinematic architectural photograph, 16:9, of a solitary installation in a vast empty
near-black gallery. In the RIGHT half of the frame stands a tall rectangular pane of thick cast
glass — visibly deep like a block of ice, with faint milky striations inside — held in a heavy dark
brushed-steel frame resting on a polished charcoal stone floor with a dim reflection.

Through the dark air on the LEFT, a bundle of about fourteen fine, restless filaments of pale
warm-white light converges and passes into the glass. On the right, a SINGLE filament emerges
alone, thin, slightly sagging in a shallow downward curve, and it ends a short distance from the
frame rather than running to the edge of the picture.

The LEFT THIRD of the image is empty near-black space falling into deep shadow, reserved for text.

Light: one soft key source raking from behind the glass so the pane glows softly from within, as a
lamp behind frosted glass; deep unlit shadow at the edges; one faint warm bounce on the floor; thin
atmospheric haze and fine dust suspended in the air.

Palette: near-black charcoal with a deep plum-brown undertone; pale warm-white highlights; the
faintest green note in the glass glow; everything else desaturated.

Camera: medium-format quality, 85mm, shallow depth of field with the glass in sharp focus, high
dynamic range, fine natural grain, restrained editorial colour grade. Quiet, engineered, expensive,
institutional — a technical plate, not a sci-fi illustration.

Avoid: people, hands, faces, text, watermarks, logos, neon, cyan or purple-blue colour, saturated
gradients, lens flare, glowing orbs, holograms, circuit-board patterns, sparks, particle confetti,
HDR halos, oversharpening, plastic CGI sheen, symmetrical product-shot lighting, movie-poster drama.
```

Settings: aspect ratio **16:9** (21:9 if offered) · highest resolution available (2K/4K) · no style preset · generate 3–4 variations, keep the seed/composition of the best one.

### 9.2 Vertical variant (mobile crop of the same scene)

```
The same installation photographed vertically, 4:5: the glass pane centred and filling most of the
frame, the tangle of filaments entering from the left edge, the single filament leaving to the
right, deep near-black at the top and bottom of the frame for text. Same materials, same single key
light behind the glass, same near-black charcoal with plum undertone, same 85mm medium-format
character, fine grain. Avoid: people, text, neon, cyan, purple, glow bloom, lens flare.
```

### 9.3 Regeneration fixes

| Symptom | Change this line |
|---|---|
| Glass looks like cheap plastic | "thick CAST glass with visible internal striations and milky depth, cut edges catching light" |
| Filaments read as spaghetti | "about ten filaments, flowing calmly and parallel, only lightly crossing" |
| Too dark, subject lost | "raise the key light behind the pane by one stop, keep the left third in shadow" |
| Reads sci-fi | delete "glows", add "the light behaves like a domestic lamp behind frosted glass, no bloom" |
| Left side busy | "clear the left third to pure near-black, no highlights, no dust" |
| Any text appears | add at the front: "no text of any kind anywhere in the image" |

### 9.4 Acceptance before handing back

1. Left third empty and dark enough for a 96px serif headline to sit at 7:1+.
2. Exactly one filament leaves the pane; it does not run to the frame edge.
3. No cyan, no purple, no bloom; light reads as a lamp, not a neon tube.
4. Glass has visible depth — you can see *into* it.
5. No text, watermark, signature, or people. Delivered as **PNG** (no re-compression).
