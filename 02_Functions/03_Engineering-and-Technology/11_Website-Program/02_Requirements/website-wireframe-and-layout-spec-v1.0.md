# Website Wireframe and Layout Spec

- file: `website-website-program/website-wireframe-and-layout-spec-v1.0.md`
- version: v1.6 (**wireframe batch COMPLETE 10/10 · art FINAL = code-art only · BUILD PHASE OPEN — RECON-0 done, B-01 next**)
- status: DRAFT — opened 2026-12-14 · v0.3 chat-first process · v0.4–v1.2 Home→Security · v1.3 Contact approved, batch closed · v1.4 art rulings · v1.5 code-art confirmed · v1.6 build-phase rulings (2026-12-15)
- owner: Founder · depends-on: narrative plan v2.9 · IA spec v1.2 (§3 to be amended per §2 below) · register v1.1 · Trial-4 palette
- governing rule (Founder 2026-12-14): **design first, assets after** — the wireframes define what imagery/motion assets the site needs; not the reverse.

## 1. Design language (hybrid — APPROVED 2026-12-14)

**Direction:** full cinematic website — great motions and scroll effects. Format = textual grid spec in the vault (confirmed), visual mockups after via the Figma→Studio pipeline if wanted.

**Source templates (all six checked):**

| Template | Role in the hybrid |
|---|---|
| **AI Lab (Solemn)** — ws-1083 *(primary candidate)* | **Tonal anchor.** What the Founder loves: **motion + UI component placement** — component-placement discipline is the standard every section must meet |
| **AI Company (Monochromatic)** — ws-1018 | **Scroll rhythm** — alternating background contrast so long pages breathe ("a colorful experience with just black and white") |
| **AI Studio** (marketplace) | **Section patterns** — stats band (count-ups over register-backed numbers), stages/process, honesty lists (= our limits sections) |
| **Fintech Company (Dark)** — ws-1069 | Trust surfaces (Security page) |
| **Business Consulting Firm** — ws-1029 | Services → proof → contact rhythm |
| **Tech Company (Business)** — ws-1054 | Structural IA discipline |

**Palette mapping (Trial-4 locked):** rhythm engine = **deep plum `#3D1219` ↔ rice white `#F7E9D7`** alternation; single accent = **matcha `#95CA41`** (CTAs, chips, count-up numbers) — monochrome discipline with one neon pop, in our colors.

**Motion stack (approved shortlist):**
- **Base layer (every page):** alternating-contrast scroll rhythm · reveal-on-scroll per section · **sticky scrollytelling** on big narrative moments (serves "one action per screen") · **count-ups** (register-backed numbers only) · text masks (plum gradient / abstract fills — **no photography**) · hover states
- **Optional signatures (design-phase calls):** marquee strips · custom cursor · page-transition wipes
- **Mandatory guardrails:** reduced-motion = full static fallback (release gate, C27) · mobile motion simplified · anti-split-layout (full-bleed sticky, never text-beside-image) · one action per screen (max 2 CTAs) · **visuals = code-art only** — no photography, no stock, no AI-generated imagery (Founder final, 2026-12-15; portraits = sole standing exception)

## 2. Navigation architecture (APPROVED 2026-12-14 — IA amended to v1.3)

**Rule:** 10 pages including Home cannot sit flat in the menu — **3–4 top-level items max**, categories expand via **mega menu / dropdown**.

**Proposed taxonomy (10 pages, 4 top-level):**

| Top-level | Expands to | Pattern |
|---|---|---|
| **Home** | — (direct) | no dropdown |
| **Academy** | Academy overview · Programme | simple dropdown |
| **Products** *(name pending)* | Campus · Distribution · Studio · MindFleet (moonshot, FY27) | **mega menu** — 4 cards, each with the footer one-liner |
| **Company** | About · Security · Contact | simple dropdown |

- Right cluster: **Enrol (primary) + Brochure (secondary)** per §3b · ghost "Sign in" → learn.quintt.co.in (treated as utility, not a nav item — final placement at wireframe)
- Mobile: hamburger → same 4 categories as accordions (mega = expanded section)
- Supersedes IA §3 "Primary nav (5 items) + right cluster" model — **IA → v1.3 on Founder nod** (Proof entry already dead: no proof page)
- Footer unchanged (IA v1.2): category one-liner · Academy · Campus · Distribution · Studio · MindFleet · About `#architecture` · legal set · `legal@` · office · copyright

## 3. Global chrome (applies to every wireframe)

- **Topbar:** logo · 4 nav items (above) · Enrol (primary, matcha) · Brochure (secondary) · sign-in utility
- **Kaniyan:** global chatbox launcher every page — never covers primary CTA on mobile (IA §3)
- **Breakpoints:** desktop (≥1200) = cinematic reference · tablet (768–1199) = grid simplifies to 2-col, motion reduced · mobile (<768) = single column, motion minimal
- **Consent:** cookie preferences footer control (C29); forms carry consent line (DB doc §4)

## 4. Wireframe index (batch order — confirmed)

Home (reference implementation) → About → Academy → Programme → Campus → Studio → Distribution → MindFleet → Security → Contact (+ brochure modal, legal set = restyle-only wireframes).

Per-page wireframe format: section-by-section — **grid columns · content block (bound to approved §Xa copy) · motion annotation · CTA placement · scene slot (asset hook) · breakpoint behavior.**

## 5. Page wireframes — approval process (Founder 2026-12-14)

**Wireframes are presented visually for Founder verification first (HTML wireframe viewer); they are authored into this vault only after approval.** On approval the page's wireframe lands here in the §4 batch order.

| Page | State |
|---|---|
| Home | **APPROVED 2026-12-14** (visual review, "exactly how i expect") — authored as §6 |
| About | **APPROVED 2026-12-14** (portraits ruling: Anand featured + Vimal photo; team bio-only) — authored as §7 |
| Academy | **APPROVED 2026-12-14** — authored as §8 |
| Programme | **APPROVED 2026-12-14** — authored as §9 |
| Campus | **APPROVED 2026-12-14** — authored as §10 |
| Studio | **APPROVED 2026-12-14** — authored as §11 |
| Distribution | **APPROVED 2026-12-14** — authored as §12 |
| MindFleet | **APPROVED 2026-12-14** — authored as §13 |
| Security | **APPROVED 2026-12-14** — authored as §14 |
| Contact | **APPROVED 2026-12-14** — authored as §15 — **BATCH COMPLETE: 10/10** |

**Wireframe stage closed 2026-12-14.** Next stage = art/assets per §16 manifest (design defines the needs; generation and integration follow Founder picks).

## 6. Home wireframe — `/` (APPROVED 2026-12-14)

Bound to approved §1b copy + §1a visual directions. Chrome on every section: topbar (transparent over hero → solid plum after scroll) · Kaniyan launcher (never over CTAs) · footer continues plum.

### S1 · Hero — full viewport (100vh), plum field, centered stack
- **Grid:** single centered column (content ~1100px), full-bleed background layer
- **Blocks:** kicker `QUINTUPLE TECHNOLOGY` (mono-caps, matcha) → H1 "AI infrastructure your institution can defend." (Bricolage, rice, clamp 72–120px) → dek (rice/75%, max 720px) → CTA row: **Enrol** (matcha pill) + secondary ghost → chips ×4 (ACADEMY LIVE · CAMPUS PILOT · DISTRIBUTION ONE CUSTOMER · STUDIO ENGAGING, hairline mono) → evidence rail (180+ hours · 25 guided sessions · 5 modules · ₹10,000 — mono numerals, matcha dots)
- **Motion:** orbital weave continuous slow counter-rotation; type reveal on load, staggered kicker→H1→dek→CTAs→chips→rail; reduced-motion = static weave frame
- **Scene slot:** none — the weave motif *is* the image (§1a.1)
- ✅ **[RULED — Founder 2026-12-15]:** secondary CTA **REMOVED**. Hero carries **one action only** (Enrol → `learn.quintt.co.in`); `/proof` stays dead. The evidence rail does the proof job — proof is shown, not navigated to.
- **Breakpoints:** tablet — H1 scales, rail 2×2 · mobile — full stack, chips wrap, rail 2×2, weave opacity −40%

### S2 · `#why-now` — full-bleed scene band, min 100vh
- **Grid:** overlay text block (max 720px) **over** the scene — copy overlays, never sits beside (anti-split)
- **Blocks:** [SCENE-1] bg → overlay line "When the answer is challenged, the record simply holds." → headline "One model will not do everything." → four paragraphs (pattern story · "The model was never the hard part. Ownership was." · DPDP 13 May 2027 **[C45]** · governance para) → **vision line closes the section** (pull-quote, weighty)
- **Motion:** scene slow parallax/scrub; paragraphs reveal on scroll; vision line = final, slowest reveal
- **Scene slot: [SCENE-1 — generate, art-direction phase:** institutional office at dusk, one calm lit screen where a reconstruction holds (sources, access, decision), plum-graded, no faces**]**
- **Breakpoints:** mobile — scene static top image, text stacks below (still full-bleed)

### S3 · `#method` — rice field, diagrammatic
- **Grid:** centered diagram (max 900px) + stacked text modules (max 720px) — never beside-imagery
- **Blocks:** headline "Governance built outside the model." → inside/outside para → policy-at-data-layer para → QUINT naming para **[C46]** → **[DIAGRAM-1]** → upstream/downstream panels (2-col) → GEO definition block (mono, hairline box, plum on rice)
- **Motion:** SVG stroke draw-in on scroll; panels stagger-reveal; GEO block fade
- **Scene slot: [DIAGRAM-1 — vector blueprint:** five-loop architecture line-art, plum lines on rice, matcha node accents, numbered**]**
- **Breakpoints:** panels 2-col → 1-col; diagram scales, labels simplify on mobile

### S4 · `#products` — rice field
- **Grid:** Academy = full-width flagship band (12-col) · cards = 3-col equal · substrate line full-width
- **Blocks:** headline "Where it runs today." + kicker → Academy band (chip LIVE, copy, CTAs: Enrol → programme · For institutions → contact) → cards **01 CAMPUS/PILOT · 02 DISTRIBUTION/ONE CUSTOMER · 03 STUDIO/ENGAGING** (matcha index, chip = matcha dot + mono label, "On request →") → substrate line (MindFleet — architecture, About page)
- **Motion:** card stagger-reveal; hover border → matcha; chip dots subtle pulse
- **Scene slot: [CAPTURE-1 — Academy platform screenshot, Academy-gated (release gate C27)]**
- **Breakpoints:** 3-col → 1-col; band CTAs stack

### S5 · `#limits` — rice field, type-as-image
- **Grid:** full-width single column, hairline-divided rows
- **Blocks:** headline "What we cannot show you yet." → rows PRODUCTION / OUTCOME DATA / COVERAGE / ASSURANCE (mono labels + matcha dots) → closing procurement line → anti-persona = plum inset panel → citation chips
- **Motion:** rows reveal in sequence (slow, weighty easing); inset panel slide-in
- **Scene slot:** none — the honesty *is* the visual
- **Breakpoints:** rows full-width at all sizes; type clamp scales

### S6 · `#action` — plum band → footer
- **Grid:** centered stack, generous vertical air
- **Blocks:** headline "Start with the work that fits." → live line → provocation "What does six more months of un-auditable answers cost?" (approved) → CTA pair: **Enrol** (matcha pill) + **Talk to us** (ghost pill) → footer continues plum
- **Motion:** weave dimmed to 20% behind; CTA reveal; smooth handoff into footer
- **Scene slot:** weave reuse (dimmed)
- **Breakpoints:** pills stack full-width on mobile

## 7. About wireframe — `/about` (APPROVED 2026-12-14)

Bound to approved §2a (nine sections, agreed order). Chrome as §6.

### S1 · Hero — plum field, centered stack
- **Grid:** single centered column (~1100px), weave bg
- **Blocks:** kicker `ABOUT QUINTUPLE` → H1 (live) "Building technology with purpose, structure and responsibility." → dek (light-tightened) → CTAs: **Explore what we build → `#portfolio`** (primary) + **Meet the people → `#people`** (ghost)
- **Motion:** weave reuse; staggered type reveal

### S2 · The vision — centerpiece (rice field)
- **Grid:** centered pull-quote (max 960px), oversized Bricolage
- **Blocks:** kicker `OUR VISION` → **pull-quote (locked verbatim)** "To redefine how humans and intelligent systems collaborate…" → supporting line ("Trust should be earned through what a system can demonstrate…") → **mission line (ratified) [C29]** → status label `COMPANY VISION — ASPIRATIONAL, NOT A CLAIM THAT IT ALREADY EXISTS`
- **Motion:** weightiest reveal on the page; mission follows; status label fades last

### S3 · Why we exist — keep live (rice)
- **Grid:** text module (max 720) + scene
- **Blocks:** headline "Technology should do more than add capability." → purpose paras (live) → scene + honest caption (live)
- **Slot:** live scene restyled plum-grade (no new photography)
- **Motion:** caption reveals after scene settles

### S4 · The name — set-of-five (rice)
- **Grid:** centered line-art centerpiece + meanings row (5-col) + values strip
- **Blocks:** headline "Why we named it Quintuple." → **[DIAGRAM-2: set-of-five line-art]** → five meanings (foundation, not claim) → **values strip names only [C31]**
- **Motion:** line-art draws in · meanings stagger · values settle last

### S5 · The method — `#architecture` (rice)
- **Grid:** text modules (max 720) · principles 5-col · stack full-width
- **Blocks:** headline "Governance is a system property." → **IaaGS full phrase** → five principles (Purpose/Context/Authority/Accountability/Learning) → **stack line** (IaaGS the system · QUINT the layer today · MindFleet by FY27) → guard line verbatim
- **Slot:** [DIAGRAM-3: stack blueprint plate]
- **Motion:** principles stagger · stack assembles left→right · guard line fades

### S6 · What we build — keep live (rice)
- **Grid:** 4 offering cards + honesty line
- **Blocks:** headline "One company. Different contexts. A shared discipline." → Academy/Campus/Distribution/Studio cards (live, → links) → maturity honesty line
- **Motion:** cards stagger; hover border → matcha · anchor `#portfolio`

### S7 · What comes next — TODAY → BY FY27 (plum-tint)
- **Grid:** centered timeline (max 900)
- **Blocks:** headline "A method today. A product ambition for tomorrow." → Today box (method + four offerings) → **BY FY27** box (MindFleet direction → `/mindfleet`; "not a product available for purchase today" kept) [C42]
- **Motion:** timeline draws left→right

### S8 · The people — `#people` (rice) — **portraits ruling applied**
- **Grid:** founder feature band (full-width, unique layout) · Vimal photo card · team bios 3-col
- **Blocks:** headline (live) → **the one approved Anand quote** (pull-quote + attribution) → **FOUNDER FEATURE BAND** (dark plum panel: large 3:4 portrait `[PORTRAIT-1]` + name at feature scale + identity chips 15 yrs · 100+ bots · 20+ countries · Six Sigma · MC² [C3/C4] + bio) → **Vimal photo card** `[PORTRAIT-2]` → **team bio-only, no photos** (Manoprathaban · Hemalatha · Hariharan; facts under W-1)
- **Ruling (Founder 2026-12-14):** photos = Anand (featured, unique layout) + Vimal only; all others bio-only
- **Motion:** quote reveal → founder band slides up (weighty) → Vimal → team stagger
- **Slots:** [PORTRAIT-1] Anand real photo · [PORTRAIT-2] Vimal real photo — plum-graded at art direction (only photography on the site)

### S9 · Limit + action — close (plum)
- **Grid:** centered stack, single action
- **Blocks:** headline "How we can help you." → Minto limit line (live) → **Talk to Quintuple → `contact?cta=about_working_talk`** (legacy param maps to `?intent=talk`, rule 12)
- **Motion:** dimmed weave · CTA reveal · footer handoff

## 8. Academy wireframe — `/academy` (APPROVED 2026-12-14)

Bound to approved §3a (eleven sections). Chrome as §6.

### S1 · Hero — plum field
- **Grid:** text stack + lesson-screen cell
- **Blocks:** eyebrow `QUINTUPLE ACADEMY` + **LIVE chip [C5]** → H1 (live) "Learning, assessment and support—in one place." → dek (live) → **GEO definition block** (locked §1 verbatim) → CTAs **Enrol → /academy/programme** + **For institutions → /contact** → **[CAPTURE: real lesson screen]**
- **Motion:** type stagger · GEO fade · capture reveal · release-gated (C27)

### S2 · For the learner — keep live (rice)
- **Blocks:** headline "Know where you are. Know what comes next." → body (live) → 3 screenshot cells: My Learning · assessment performance · programme catalogue `[CAPTURE-gated]`
- **Motion:** stagger-reveal, hover lift · 3→1 col mobile

### S3 · Your tutor — keep live (rice)
- **Blocks:** headline → body (voice/text/mentor) → chips: Voice Mentor 4:30–6:30 PM Mon–Sat ⚠ verify-at-publish · English · தமிழ் · हिन्दी · identified as AI

### S4 · Your AI partners — NEW, text-first (rice)
- **Grid:** 4 equal cards + pinch line
- **Blocks:** headline "AI-native partners. Different strengths. One purpose." → intro → **NEX** (clarity in decisions) · **LUMI** (insight in complexity) · **ORBI** (support at every step) · **PRIS** (precision in execution) → pinch: "The same identities are planned to operate across Campus later."
- **Rulings:** text cards this release (portraits after K-1) · QUINT absent (row-separation)

### S5 · For the assessor — keep live (rice)
- **Blocks:** headline → body → escalation queue visual · faculty-view slot *"ships only when real"*

### S6 · For the institution — keep live (rice)
- **Blocks:** headline → body → `[CAPTURE-gated]` administration overview

### S7 · Governed learning — keep live (plum)
- **Blocks:** headline "Help should have boundaries." → 3 points (live) → close "Helpful guidance. Clear boundaries. People who remain responsible."
- **Motion:** points stagger · close settles weightily

### S8 · Curricula — NEW (rice)
- **Blocks:** headline "Custom curriculum, by design." → body (AG · FDE · FQP by selection; as many programmes as the work asks for) → chips AG/FDE/FQP → CTA **Explore the programme → /academy/programme**

### S9 · Platform vs programme — keep live (rice)
- **Blocks:** headline (live) → 2-col split panels → CTA (live) · panels reveal left→right

### S10 · The road ahead — the single Campus pinch (thin rice strip)
- **Grid:** full-width strip, mono label — one sentence + **Campus → /campus**
- **Ruling:** one roadmap pinch only, no dedicated band · quietest motion on page

### S11 · Limit + action — close (plum)
- **Blocks:** headline "What this is—and isn't." → rows: **STAGE** (live and young; outcomes [W-1 pending]) · **QUALIFICATION** (locked §1: attests demonstrated capability, not employment) · **PEOPLE** (locked: tutors are AI, identified as AI; human assessors decide) → CTAs **Enrol** + **Institutional cohorts — on request → /contact**
- **Motion:** rows reveal in sequence · pills stack mobile

## 9. Programme wireframe — `/academy/programme` (APPROVED 2026-12-14)

Bound to approved §4a (ten sections) + W-11 pricing. Chrome as §6.

### S1 · Hero — plum field
- **Grid:** centered stack + full-width offer bar
- **Blocks:** eyebrow `ACADEMY PROGRAMME` → H1 (approved) "From foundation to FDE practice." → dek (draft) → **offer bar** (3 cells, ex-GST): AG ₹10,000 standalone · AG+FDE bundle ₹17,500 launch (~~₹25,000~~ · 30% off · FDE only here) · FQP by selection → CTAs **Enrol** + **Talk to us → /contact**
- **Motion:** offer cells assemble left→right · type stagger · GST footnote at build

### S2 · Why AG (rice)
- **Blocks:** headline "Not the theory of AI. The governance mindset." → body → **4-stat row** (register-only: +150% [C38] · +1,807% [C36] · +729% [C37] · 60% Forrester [C39]) → destination line ("…the person an organisation turns to when the regulator, the auditor, or the board asks why.") → access note (no technical background required)
- **Motion:** stat count-up on scroll · destination reveals weightily

### S3 · Why FDE (rice)
- **Blocks:** headline "The role every organisation wants to hire." → body (India ~19×; zero programming → coding agents) → stat row (+1,807% · +729% · ~19× · employer row) → employers (Palantir · OpenAI · Anthropic · Google · Databricks — register check at build) → destination line
- **Motion:** count-up · employer row marquee-optional

### S4 · How it fits together (plum)
- **Grid:** path flow full-width + FQP side lane
- **Blocks:** headline "One path. Buy it once." → **path: AG (standalone) → Bundle (₹17,500 launch) → FDE unlocks after AG → FQP side lane (selection, faculty)** → first-two-FDE-lessons free-preview line
- **Motion:** path draws left→right on scroll (signature moment) · FQP lane drops last · stacks vertical mobile

### S5 · AG detail (rice)
- **Blocks:** headline "The foundation." → 🔒 promise (AG purpose v1.1 §3 verbatim) → **8 module rows M1–M8** (vault titles) → facts: 8 modules · 25 lessons · ≈60 hours · any discipline · ₹10,000 ex-GST · 6 months to complete → CTA **Enrol in AG** [C32]

### S6 · FDE detail (rice)
- **Blocks:** headline "The role." → 🔒 promise (FDE purpose v0.2 §2 verbatim) → **5 stage rows F1–F5** (one project through all five) → facts: 5 modules · 12 units · 36 lessons · ≈120 hours · little/no programming · unlocks after AG · bundle only · 1 year → CTA **Get the bundle** [C33, B6]

### S7 · FQP (plum)
- **Blocks:** headline "The proof that faculty are never replaced." → body → by-selection chip [C35] → CTA **contact form → `?intent=fqp`**

### S8 · Assessment and credential (rice)
- **Blocks:** headline "Credential from assessment, not attendance." → 🔒 human assessors decide, AI never certifies → 🔒 qualification = capability not employment → validity chips: AG 6 months / bundle 1 year = time to complete (validity ≠ tenure, §3b)

### S9 · Institutional cohorts (rice)
- **Blocks:** live line "Institutional cohorts — on request, quoted per deployment." → self-qualify note (pricing follows cohort size and scope) → CTA `?intent=cohort`

### S10 · Limit + action — close (plum)
- **Blocks:** headline "What we cannot show you yet." → rows: outcomes [W-1 pending] · "This is education, not employment." · hours from vault → CTAs **Enrol** + **Talk to us**
- **Motion:** rows sequence (weighty) · pills stack mobile

## 10. Campus wireframe — `/campus` (APPROVED 2026-12-14)

Bound to approved §5a (eleven sections) + five Founder rulings. Chrome as §6.

### S1 · Hero — plum field
- **Blocks:** kicker `QUINTUPLE CAMPUS` + **PILOT chip** → H1 (approved) "Stop keying data. Start governing work." → dek (approved) → CTAs **Book a briefing** (`campus_hero_briefing`) + **See what we can show → `#what-we-can-show`**

### S2 · The bottleneck (rice)
- **Blocks:** headline "Someone is keying it in right now." → **TALIS stat line [C40]** (3.0 h/week · 69%) → reframe (the person types it twice, not the integration layer) → **[SCENE-2: 6-PM administrator at the desk, plum-graded]** → close "Campus removes the re-keying, not the record."
- **Motion:** stat counts · scene parallax · close settles · slot = art-direction (§10b)

### S3 · The change — keep live (rice)
- **Blocks:** live headline "From maintaining software to governing work." → diplomatic ERP body (respect existing ERP; transition one workflow at a time; never a raw replace-claim — Founder ruling)

### S4 · The operating model — keep live (plum)
- **Blocks:** live headline (agents inside boundaries; people retain authority) → IaaGS four-step row (expansion = "Intelligence as a Governed System"; live check at implementation)

### S5 · Five functions + scope matrix (rice)
- **Grid:** 5 function cards + 2-col old→new matrix on-page
- **Blocks:** headline "Five functions. One institutional system." → body (identities **Nex·Lumi·Orbi·Pris** + **Master Orchestrator**; Academy = roadmap only; never enumerate beyond four) → cards: Management Decision · Admissions & Student Lifecycle · Institutional Compliance · Student Learning · Faculty Operations → bridge caption → **matrix** (today | bottleneck removed; dash = "not mapped here, not impossible"; intended-scope honesty)
- **Ruling:** five areas = **functions**, not personas (live-site fix queued) · matrix condensed ON-PAGE

### S6 · The benchmark — interactive action map (rice)
- **Grid:** ladder full-width + safeguards dark inset · **static fallback mandatory (no-JS baseline ships complete)**
- **Blocks:** headline "An attendance record and an exam result should not carry the same authority." → ladder **01 LOW → 05 HIGHEST** (exam marks = no autonomous consequential action; bulk payment = designated approval + independent review; missing-document flag = agent within approved rules) → safeguards verbatim (no blanket pre-authorisation; out-of-authority → person; employee approval ≠ legal consent; safety escalates)
- **Motion:** levels reveal bottom-up · interactive on real build only

### S7 · Access — condensed (plum)
- **Blocks:** headline "Access should follow authority." → individual / cohort / aggregate views → "examples of possible access needs" honesty

### S8 · One system, two scopes — keep live (rice)
- **Blocks:** 2-col comparison Academy (programme-focused → /academy) vs Campus (institutional, five functions) · roadmap connection only

### S9 · The transition — keep live (rice)
- **Blocks:** live headline "Your institution already has a way of working." → live body (ERP respected; no one-step replacement)

### S10 · Limits — keep live (rice)
- **Blocks:** "What we can show you yet." → STATUS / SCOPE / BRIEFING rows · C17 faculty quote only after state-government reference check

### S11 · The action — close (plum)
- **Blocks:** live headline "Bring the work you need to govern." → pricing on request (B5 never public) → CTA **Book a briefing → `contact?cta=campus_closing_briefing`**

## 11. Studio wireframe — `/studio` (APPROVED 2026-12-14)

Bound to approved §6a (ten sections) + six Founder rulings. Chrome as §6.

### S1 · Hero — plum field
- **Blocks:** kicker `QUINTUPLE STUDIO` → H1 (option A, live kept) "Build with clarity. Deliver with confidence." → **GEO definition block as dek** (custom-build service · build/rescue/extend · IaaGS with corrected expansion · QUINT) → CTAs **Send your requirement** (`studio_hero_requirement`) + **Explore how we work → `#studio-process`**

### S2 · Who it's for (rice)
- **Grid:** 3 audience cards + complement pinch
- **Blocks:** live headline "You bring the challenge. We help find the way forward." → founders (live) · agencies (live: white-label, client relationship yours, terms-first) · **organisations & institutions (NEW, highlighted border)** (ERP/legacy/internal tools; extend, recover or build) → pinch: "…that's Campus — Studio builds what's yours."
- **Motion:** cards stagger, hover border → matcha

### S3 · The relationship — Studio ↔ MindFleet (plum)
- **Blocks:** headline "Today we build it for you. Tomorrow you build it yourself." → complement mirror (Academy↔Campus) · "Studio is MindFleet's preview" · **stack-as-architecture** (IaaGS = system · QUINT = technology · MindFleet = what it's called) · moonshot band **[B17 register-flagged]**: 13+ personas · 115+ leads · 600+ specialist AI agents · **architecture only: no product page, no pricing, no purchase path (FY27 hold)**
- **Motion:** stack assembles left→right · moonshot reveals weightily · counts static until register clears

### S4 · Build · Rescue · Extend — keep live (rice)
- **Blocks:** "Start from where you are." → 01/02/03 cards (live verbatim) → closing line reused as limits headliner

### S5 · The engagement — DARK CHAPTER (dark) · §10b signature
- **Grid:** 6-step glowing timeline full-width
- **Blocks:** "Clarity before commitment. Visibility through delivery." → **Discovery → Assessment → Scope → Build → Verify → Handover** (matcha glow nodes) → change-control line + qualitative market context (paid discovery · fortnightly visibility · priced change control) — **no stat rows (Founder ruling)**
- **Motion:** timeline draws left→right, nodes light in sequence · mobile = vertical rail

### S6 · Proof — flagship artifact (rice)
- **Blocks:** "A complex requirement. A client-reviewed demo in 6–7 days." **[B18 register-gated]** → reusable IaaGS components + project-specific engineering → honest demo-≠-production caveat

### S7 · Pricing — gated (rice)
- **Blocks:** "A starting point for the conversation." → five ranges **[B16 / W-1 refresh: MVP band]** → gates (final price after assessment; paid assessment scope+price agreed first; agencies note) → qualitative context + **ex-GST footnote at build**

### S8 · Agreement — keep live (plum)
- **Blocks:** "Know what you are agreeing to." → components licensed · ownership case-by-case · handover follows agreement

### S9 · Limits — picks 1/2/4 (rice)
- **Blocks:** headline "What we don't start with." → (1) not always a new build → fix/extend recommended · (2) not packaged software (Academy/Campus are the products) · (4) demo is not production (6–7 days = review point) → ends with one action

### S10 · Action — close (plum)
- **Blocks:** live headline "Tell us what you are trying to move forward." → CTA **Send your requirement → `contact?cta=studio_closing_requirement`**
- **Motion:** dimmed weave · CTA reveal · footer handoff

## 12. Distribution wireframe — `/distribution` (APPROVED 2026-12-14)

Bound to approved §7a (nine sections). Chrome as §6.

### S1 · Hero — plum field + C9 chip (mandatory)
- **Grid:** centered stack · dark plum chapter per §10b seed
- **Blocks:** kicker `QUINTUPLE DISTRIBUTION` → **C9 chip `PRODUCTION-READY · NO LIVE TENANT`** (register-mandatory) → problem-statement H1 (live kept verbatim) → dek (live) → CTAs: See the operation → `#operation` + `distribution_hero_operation` → /contact?intent=operation
- **Motion:** chip settles first · type stagger after

### S2 · Plan & Decide — keep live (rice) — verbatim
### S3 · A hundred decisions — keep live (rice) — verbatim
### S4 · A clearer day — keep live (rice) — verbatim · person stays in the decision
### S5 · Inventory & collections — keep live (rice) — verbatim + flow row
### S6 · Business picture — keep live (rice) — verbatim · estimates disclaimer visible
### S7 · One connected operation — keep live (rice) — verbatim · AI prepares, people decide · `#operation` anchor target
- **Page rules:** no market stats · no stack line · no sibling pinch (audience = distribution businesses)

### S8 · Proof — NEW (C7 · C8 · C9) · dark plum chapter · §10b signature
- **Grid:** mono register rows on dark plum
- **Blocks:** headline (approved) "The first product to earn." → **C7 row**: ₹1.5 lakh · January–March 2026 · one customer — first Quintuple product to generate revenue → **C8 row**: sole-rights + on-premises demand → Quintuple declined and disengaged (public phrasing "significant equity stake", never the percentage) → **C9 row**: production-ready, no live tenant today → **limit line = section's closing sentence** (rule 3 light form, no separate limits header): the first operation at scale will be the real test, and we'll say so when it arrives.
- **Ruling:** C7/C8/C9 already LIVE claims — no new register rows
- **Motion:** rows reveal top→down · mono feel · chip re-pulses

### S9 · Close — keep live (plum)
- **Blocks:** closing headline (live) → one primary CTA → `distribution_closing_operation`
- **Motion:** dimmed weave · CTA reveal · footer handoff

## 13. MindFleet wireframe — `/mindfleet` (APPROVED 2026-12-14)

Bound to approved §8a (ten sections). Placement: footer + home `#method` pinch, **not primary nav**. Chrome as §6.

### S1 · Hero — dark · richest page
- **Grid:** centered stack · dark chapter
- **Blocks:** kicker `MINDFLEET · THE MOONSHOT` → H1 (**option B**) "Everything we built was leading here." → dek (three years · QUINT = layer today · MindFleet = system by FY27) → **`LAUNCHING FY27` chip** → **one CTA "See the preview today." → /studio**
- **Rulings:** FY27 only (Q2 2027 internal, never published) · no pricing · no purchase path (D-NAME-06) · option-A sentiment reserved for internal voice

### S2 · The origin (rice)
- **Blocks:** "We were called a logistics company. Then an EdTech company. Then an IT services company." → body (labels changed, MindFleet didn't · one name now: governance-first AI infrastructure, QUINT, IaaGS)
- **Never says "vault" publicly** (vault = internal · QUINT = public)

### S3 · What it is — GEO definition (plum)
- **Blocks:** "One system. Three layers. Every action governed." → GEO: Personas (user-level interaction) · Leads (orchestrators) · Specialists (ground-level agents) · QUINT = layer today / MindFleet = system · two names because only the layer exists
- **Rule:** layers addressed by function, never backend names

### S4 · The three layers — glowing org structure (dark) · "highly decorative"
- **Grid:** 3 glowing cards + governance strip + art-direction slot
- **Blocks:** "The organisation, in three layers." → Personas ("a way in, not a chatbot") · Leads (coordination/handoffs/conflict/priority) · Specialists (one bounded purpose) → strip: contract · authority (human-in-the-loop by risk) · escalation · memory scope · cost discipline → "no layer speaks outside its contract"
- **Slot:** [ART-DIRECTION: glowing org-structure diagram, node badges] — richest visual on the site
- **Rule:** **no counts ever** (structure still moving)

### S5 · The governance DNA (rice)
- **Blocks:** "Governance isn't the tagline. It's the schema." → Campus discipline in-schema: contracts · risk-rated review · escalation in architecture · every run budgeted · every product = this DNA pointed at one problem

### S6 · The architecture (rice) — absorbed from `/platform/architecture`
- **Blocks:** "Shared foundations. Coordinated work. Context-specific applications." → perspectives 01 shared foundations · 02 coordination · 03 applications in context → authority ladder: Assisted work → Review or approval → Human judgement → contexts one line → honesty (conceptual explanation, not a technical diagram, not every capability available today)
- **Note:** `/platform/*` → 301 `/mindfleet` ships with this content

### S7 · The proof so far (plum)
- **Blocks:** "You've already met it." → Distribution (governance in revenue work) · Campus (executive functions) · Academy (teaches the method) · Studio (touch it today — MindFleet's preview) → "no numbers — claims belong to each product's own page"

### S8 · The milestone (dark)
- **Blocks:** "A method today. A product ambition for tomorrow." → **TODAY → BY FY27** timeline → disclaimer (direction, not an offer to purchase; scope/availability when confirmed)

### S9 · Limits (rice)
- **Blocks:** "What we cannot show you yet." → concept-to-structure (layer real, organisation ships FY27) · no counts published · "This page describes what is being built, not what is deployed."

### S10 · Action — close (plum)
- **Blocks:** "The rest of Quintuple was leading here." → **one CTA "See the preview today." → /studio**
- **Motion:** dimmed weave · CTA reveal · footer handoff

## 14. Security wireframe — `/security` (APPROVED 2026-12-14)

Bound to approved §9a (eleven sections). Fintech Dark treatment. Chrome as §6.

### S1 · Hero — Fintech Dark chapter
- **Blocks:** kicker `SECURITY AT QUINTUPLE` → H1 (keep live) "Security is part of the responsibility we take on." → sharpened dek (QUINT + systems built on it) → CTAs **Explore our approach → `#commitment`** + **Discuss security → `security_hero_discuss`**
- **Motion:** type stagger · no flourish (security = seriousness) · zero-trust positioning per carry

### S2 · The commitments — NEW answer-first strip
- **Grid:** 5 claim+status rows · **Kaniyan's citation surface**
- **Blocks:** "The answers, before the questions." → never-trained (Founder-confirmed) · AWS Bedrock only · ap-south-1 Mumbai [C20] · DPDP Fiduciary/Processor [C18] · incident notice 72 hours of confirmation
- **Firewall:** **B9 DPDP penalty figures permanently blocked — never publish**

### S3 · Purpose — verbatim · "Protect what matters. Make responsibility clear."
### S4 · Access and authority — verbatim · "The right access for the right responsibility."
### S5 · Data stewardship — structure + facts
- **Rows:** never-trained (never, not even to improve) · Bedrock inference · separation [C21] site DB never touches learner records · residency [C20] · DPDP roles [C18]
- **Build gate:** confirm Bedrock inference in-region from ap-south-1 before claiming it

### S6 · Accountability in practice — verbatim · "Important actions should be open to review."
### S7 · The AI-specific threats — NEW
- **Grid:** 4 threat cards (risk → shipped treatment)
- **Cards:** prompt injection (OWASP LLM01) → untrusted inputs · contracts outrank content · adversarial test set · excessive agency → contracts + consequence levels + human approval · improper output handling → validation before record/screen + citation discipline · cross-context leakage → separation [C21] + permission-aware access
- **Language:** **reduce and set limits — never "prevent"** · C13 note (we teach OWASP/NIST/EU AI Act, so we build it)
- **Motion:** cards stagger · treatments reveal after risks

### S8 · Trusted infrastructure — shared responsibility
- **Grid:** AWS / Quintuple / your organisation three columns · C20 stated plainly · residency publishable

### S9 · Operating discipline + incidents
- **Blocks:** "Dependability is built through ongoing work" (operate/review/improve; not a promise systems can never fail) → **dark 72-hour band** (register row: including one beginning at our model provider)

### S10 · Evidence and assurance
- **Blocks:** three distinctions (principle ≠ control ≠ assurance; "AWS's certifications are not ours") → **enforced-today vs not-yet table**: CURRENT = never-trained · Bedrock only · ap-south-1 · separation [C21] · DPDP [C18] · release-gate testing | NOT YET = SOC 2 · ISO 42001 → home's "not that vendor yet" line carried

### S11 · Limits + action — close (plum)
- **Blocks:** "What we cannot show you yet." → no SOC 2/ISO today · launch-gate completes before Academy ships (no claimed pass early) → ask-Kaniyan one line → CTA **Discuss security → `contact?cta=security_closing_discuss`**
- **Note:** Kaniyan = one line only on this page

## 15. Contact wireframe — `/contact` (APPROVED 2026-12-14 · batch complete)

Bound to plan §10 (restyle-only) + DB v1.1 + rule 12. **No narrative.** Visual seed: minimal rice, scene-free clarity. Chrome as §6.

### S1 · Hero — minimal rice
- **Blocks:** kicker `CONTACT` → live headline + one-line dek kept → "the funnel convergence, not a story"

### S2 · Context card — intent-aware
- **Grid:** banner + exhaustive intent map
- **Blocks:** context card renders only when `?intent=` present (carries click context into form, swaps intro line) · no param → no card · **intent map (rule 12, exhaustive):** fqp · demo · briefing · requirement · operation · discuss · talk · cohort · legacy `?cta=` values map at implementation (about_working_talk, about_closing_contact, campus_hero_briefing, campus_closing_briefing, studio_hero_requirement, studio_closing_requirement, distribution_hero_operation, distribution_closing_operation, security_hero_discuss, security_closing_discuss)
- **Motion:** card drops only with param · never animates without one

### S3 · The form — adaptive intake (DB v1.1 taxonomy)
- **Grid:** single-column form, max 760
- **Fields:** required = name · email · current state (Student/Working professional/Other (type)) · organisation **optional** · role/industry taxonomies → Other (type) on every dropdown · free-text "what you're trying to move forward" · hidden intent + source-page capture · **C29 consent line** (DPDP purpose record) · submit
- **Rules:** minimal required (unlock ceiling) · selection over typing · conditional branches show only their branch · contact adopts brochure taxonomies
- **Gates:** backend W-14 · routing/SLA W-13

### S4 · Direct paths — keep live
- **Rows:** email · Grievance Officer Karthick Saravanan → /grievance · office (form-bypass trust)

### S5 · What happens next — honesty row
- **Steps:** 01 Received (ID logged) → 02 Routed (intent decides the desk) → 03 Answered (a person replies; **SLA timing publishes only after W-13**)

### S6 · Close — minimal (plum)
- **Blocks:** one closing line (live) → one action or one reassurance, never both

## 16. Asset manifest — art-phase input (opened 2026-12-14)

Consolidated from every wireframe annotation + plan §10b seeds. **Design has defined the needs; generation/integration follow Founder picks.** No-photography rule holds except the two approved portraits.

### Art-phase rulings (Founder, 2026-12-14 → **FINAL 2026-12-15**)
- **FINAL: code-art only.** All visuals = code-art (CSS/SVG/generative) — Founder confirmed after reviewing four samples: *"the code artwork itself fine rather than using images."* Supersedes everything below-and-before: stock photography (Shutterstock-class considered, declined) · external ChatGPT/Gemini hyper-real pipeline (attempts rejected: *"clearly look AI-generated… this is our official website"*) · agent in-session generation (rejected earlier, "comical") · diagram-generation route (reverts to code/SVG like all visuals).
- **Samples approved as the visual-language basis:** `wireframes/art-samples.html` — S1 "6 PM" dusk-office abstraction (emotional center → Campus S2) · S2 breathing weave (identity field) · S3 constellation (orchestration) · S4 dawn band (chapter transitions). Mechanisms: light, absence, tempo, grain, metaphor.
- **Portraits:** standing ruling unchanged — Anand + Vimal remain the only photography (Founder-supplied) unless reversed.
- **People in scenes:** moot for now (no scene imagery); no-face rule stays in force if any raster is ever reconsidered.
- **Agent role:** author all code-art components + variants · integrate into pages (motion, breakpoints, reduced-motion) · procedural/brand elements (weave, sprites, grain, glows, form states) · diagrams all code/SVG.

### A · Photography (only two on the whole site — portraits ruling)
| ID | Asset | Placement | State |
|---|---|---|---|
| PORTRAIT-1 | Anand portrait, plum-graded | About S8 dark founder feature band | **Founder supplies photo** |
| PORTRAIT-2 | Vimal portrait, plum-graded | About S8 photo card | **Founder supplies photo** |

Team (Manoprathaban, Hemalatha, Hariharan) = bio-only, no imagery.

### B · Generated scenes `[SCENE·gen]` (plum-graded, no stock, no old imagery)
| ID | Scene | Placement | Seed |
|---|---|---|---|
| SCENE-1 | 6-PM administrator at the desk, entering the day's record by hand | Campus S2 (§0 emotional center) | §10b campus seed |
| SCENE-2 | Voice/tutor moment (4:30–6:30 PM study beat) | Academy S3 | §10b academy seed |
| SCENE-3 | optional hero texture scenes for Home/Programme if weave alone reads thin | Home/Programme | evaluate at art pass |

### C · Product captures `[CAPTURE-gated]` (real screens, hairline frames, mono captions)
| ID | Capture | Placement |
|---|---|---|
| CAP-1 | My Learning (learner home) | Academy S2 |
| CAP-2 | Assessment performance | Academy S2 |
| CAP-3 | Programme catalogue | Academy S2 |
| CAP-4 | Administration overview (ships only when real) | Academy S5 |
| CAP-5 | faculty view (ships only when real) | Academy S5 |
| CAP-6 | syllabus / rubric excerpt plates | Programme S5–S6 (§10b artifact seeds) |

### D · Diagram & art-direction pieces (code/SVG or generated, "highly decorative" where noted)
| ID | Piece | Placement | Note |
|---|---|---|---|
| ART-1 | Set-of-five **line-art diagram** centerpiece | About S2 | §10b seed |
| ART-2 | Stack diagram as **blueprint plate** | About S4 | §10b seed |
| ART-3 | **Glowing org-structure diagram** + node badges | MindFleet S4 | richest on site (Founder directive) |
| ART-4 | TODAY→FY27 glowing milestone line | MindFleet S8 | glow treatment |
| ART-5 | Engagement timeline glow (6 nodes) | Studio S5 | dark chapter, CSS-first |
| ART-6 | **Hairline data-flow diagram** | Security | §10b trust-portal seed |
| ART-7 | Action-map ladder (interactive + static fallback) | Campus S6 | JS enhancement, no-JS baseline ships |
| ART-8 | Weave backdrop pattern (procedural) | global plum fields | already procedural in wireframes |
| ART-9 | Kaniyan widget surfaces + launcher | global | never covers CTA (mobile) |

### E · System / brand
favicon · OG image · logo states (already recolored #1016) · matcha glow sprites · legal icons · empty/error states for the contact form (W-14).

### F · Deferred / conditional
AI-partner portraits (Academy S4 — text cards until K-1 re-render) · Careers refresh (W-1 facts, restyle + refresh) · faculty quote imagery for Campus (C17, reference-check first) · brochure PDF designs (AG & FDE — design phase, after wireframes) · Home hero secondary CTA — **REMOVED (Founder 2026-12-15)**, single-action hero; see §5 note.

**Sequencing:** portraits (Founder) · scenes B → generate + pick · captures C → product build dependency · diagrams D → art pass · system E → alongside build.

---

## 17. Build phase (opened 2026-12-15)

**Protocol.** This vault (quintt-mindfleet) is the **brain only** — no website development happens here. Development happens in **quintt-ai/quintt** via a relay: packages are written here (B-xx, numbered, one completable unit each, fully self-contained because the build session carries no context) → Founder relays into the build session → the session implements and reports → report is validated here against the package's acceptance checklist → approve next package or issue a fix package. Approved design source of truth = spec §6–§15 (layouts) + §16 (code-art) + narrative plan v2.9 (copy) + register v1.2 (claims).

**Founder rulings (2026-12-15):**
1. **Deploy policy:** complete **all** development first → pull the repo to the Founder's Mac → local test → **deploy on AWS**. No per-page deployment, no premature hosting decisions. Vercel/Nitro config in the repo stays untouched during the build; AWS migration is a separate, later workstream (W-14).
2. **Home hero secondary CTA: REMOVED** — hero = one action (Enrol). §5 note updated; the evidence rail replaces the proof link.
3. **Page order: as recommended** (B-01 chrome/system first, then Home, then the commercial spine, then the rest, then a global QA pass).

**RECON-0 result (build repo, read-only, 2026-12-15) — facts the packages are written against:**
- Stack: **React 18.3 + TypeScript 5.8 + Vite 7 + TanStack Start/Router (file-based routes) + Nitro**, Node 22, npm. Not Next.js, not Astro, not WordPress.
- Styling: **Tailwind CSS v3.4** + global tokens in `src/index.css` (`:root` CSS custom properties), shadcn-style `components.json`, Radix primitives, lucide-react, sonner. No CSS-in-JS.
- **The approved palette already exists**: `--plum: #3D1219`, `--rice: #F7E9D7`, `--matcha: #95CA41`, plus semantic `--canvas/--panel/--ink/--ink-muted/--hairline/--accent/--inverse` tokens. B-01 aligns and extends, does not re-invent.
- Type: `@fontsource` — **Atkinson Hyperlegible Next** (sans/body), **Bricolage Grotesque** (display), **IBM Plex Mono** (mono). Type scale tokens already named display/h1–h4/lead/body/small/eyebrow with clamps. `maxWidth.site = 75rem`, `measure = 64ch`, radii 2–3px, shadows intentionally none.
- Motion: **GSAP 3.15 + ScrollTrigger already installed and wired** — `src/lib/motion.ts` (`motionAllowed()` gate on `prefers-reduced-motion: no-preference`), `src/hooks/useSectionMotion.ts` (gsap.context, refresh on fonts/images), `src/lib/motionHelpers.ts` (revealOnEntry, heroExit, staggerChildren, maskHeadings, drawRules, arriveLift, tonalLift, depthParallax, emphasis, axisReveal). `.reveal`/`.is-visible` CSS + reduced-motion CSS already present. `framer-motion` is an unused dependency; `ogl` powers `CrystalizedBall` (legacy visual).
- Chrome: `src/layouts/MainLayout.tsx` (Header/Footer/CookiePreferences), `src/components/layout/MegaMenu.tsx`, `MobileNav.tsx`, `src/content/navigation.ts`, `src/config/`.
- Routes today (16): `/` `/about` `/academy` `/academy/programme` `/campus` `/careers` `/contact` `/distribution` `/studio` `/security` `/privacy` `/terms` `/refunds` `/cookies` `/grievance` `/accessibility`. **`/mindfleet` does not exist** (README mentions `/platform/*`; neither route is in `src/routes/` nor in `scripts/public-routes.mjs`) — B-09 creates it and adds the 301s.
- Home composes via `PageTemplate.tsx` special-case → `HomeVisionHero · HomeWhyNow · HomeMethod · HomeProducts · HomeLimitsSection · HomeAction` (≈564 lines). Several orphan `Home*.tsx` files exist unused — reusable parts, not architecture.
- Commands: `dev` (vite, port 8080, `--host`), `build` (sitemap + vite build), `preview`, `lint`, `test` (vitest). CI = GitHub Actions on `main` + PRs: `npm ci` → lint → test → build. **CI does not deploy.**
- No in-repo production-branch or Vercel-preview config beyond `vercel.json`; deployment is platform-side and out of scope for the build.

**Package sequence (each shipped only after the previous is approved):**
B-01 design system + global chrome · B-02 Home · B-03 About · B-04 Academy · B-05 Programme · B-06 Campus · B-07 Studio · B-08 Distribution · B-09 MindFleet (new route + 301s) · B-10 Security · B-11 Contact (form + DB wiring) · B-12 Careers · B-13 legal/utility pages · B-14 global QA (a11y, perf, SEO, reduced-motion, responsive sweep).
