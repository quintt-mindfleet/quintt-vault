---
title: "MindFleet Academy — Lesson Module Architecture"
type: vertical-kb
status: living
version: v1.1
last_updated: 2026-08-14
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
related:
  - "[[Academy-Platform-Frontend-Design-Thinking-AP-S6-2026-08-14]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/01_Architecture-Archive/Legacy-Reference/Lesson-Module-Architecture-v1.0.md"
tags: [academy-platform, lesson-module, architecture, time-lock, content-protection, pacing, vertical-kb]
---

> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# MindFleet Academy — Lesson Module Architecture
## Version: 1.1 (Living — amended 2026-08-14)
## Document type: Architectural Specification — Founder Review Required
## Status: Living
## Vault path: 03_Verticals/02_Academy/Archive/Legacy-Reference/01_Architecture-Archive/Legacy-Reference/Lesson-Module-Architecture-v1.0.md
## Author: AG (Anand Ganesan) via Claude
## Date: 2026-06-16

---

## DOCUMENT PURPOSE

This document specifies the complete architecture of the MindFleet Academy Lesson Module — the primary learning surface of the platform and its deepest IP moat. It governs:

1. How curriculum content moves from vault to the student's screen
2. The component system that renders that content
3. The time-lock pedagogy enforcement layer
4. The content protection and anti-piracy layer
5. The three-stage evolution path (document → animated → cinematic)
6. The SOP for curriculum authoring that connects vault to renderer

This document is the single source of truth for all frontend, backend, and curriculum decisions affecting the lesson experience. It takes precedence over any component-level design decision made in individual sessions.

---

## PART 1 — STRATEGIC CONTEXT

### 1.1 The IP Moat Argument

Traditional edtech platforms monetise content as a delivery artefact:
- Record video → upload → host → charge access
- Every course update = re-record = high recurring cost
- Platform is a container; content is the value; neither compounds

MindFleet's model is structurally different:

- **The vault is the master source.** Curriculum is authored once in Markdown with structured frontmatter. The vault is versioned, citable, governance-tagged, and layer-classified (Layer A / B / C per the IP provenance system).
- **The renderer is the product.** The platform does not host content — it renders it. Upgrade the renderer and every existing chapter gains the new capability without re-authoring.
- **The canon/delivery split is the moat.** Canon files (`agent_scope: tutor`) are the teaching surface. Delivery files (`agent_scope: internal-exclude`) hold answer keys, trainer guidance, and assessment apparatus. These are physically separated at index-build time. A student interacting with the platform — however adversarially — cannot surface answer keys because they do not exist in any index the platform can reach.

This architecture makes MindFleet the only edtech platform where:
- Content quality compounds (vault grows richer over time)
- Delivery cost decreases (renderer handles presentation, not authoring)
- IP is structurally protected (canon/delivery physical split, not a policy)

### 1.2 The Competitive Frame

| Edtech model | Content format | Update cost | Platform dependency |
|-------------|----------------|-------------|---------------------|
| Traditional (Coursera, Udemy) | Video | High — re-record | Low — content portable |
| PDF/PPT LMS | Document | Medium — redesign | Low — content portable |
| MindFleet | Vault MD + renderer | Near-zero — edit MD | High — renderer is the value |

The platform dependency is the moat. Switching platforms means losing the renderer, the governance tagging, the citation layer, the time-lock pedagogy, and the content protection infrastructure. The content stays in the vault — the experience is irreplaceable.

---

## PART 2 — CONTENT PIPELINE ARCHITECTURE

### 2.1 The Pipeline (Current State → Future State)

```
CURRENT STATE (Phase 1):
Vault (Obsidian MD)
  → academy-api (proxies content, applies enrollment gate)
  → Frontend renderer (parses MD, routes to block components)
  → Student screen

FUTURE STATE (Phase 2):
Vault (Obsidian MD)
  → Vault Server (dedicated content API layer)
       ↓ serves raw MD + frontmatter
  → academy-api (auth gate, enrollment check, logging)
  → Frontend renderer (parses MD, routes to block components)
  → Student screen
  
  Separately:
  Vault → Ingest Pipeline (agent_scope: tutor filter)
       → pgvector index (C3 corpus)
       → Academy Tutor (RAG grounding)
```

### 2.2 Canon/Delivery Split — Renderer Implications

The vault's locked canon/delivery split (per CAS v1.2, ratified RF-004) has direct implications for the renderer:

| Vault file type | agent_scope | Renderer access | What it contains |
|----------------|------------|-----------------|-----------------|
| Canon chapter file | `tutor` | YES — this is lesson content | Framing, concepts, frameworks, citations, learning outcomes |
| Delivery file | `internal-exclude` | NO — never reaches student | Trainer guidance, answer keys, MCQ bank with answers, rubrics |

**The renderer ONLY ever receives canon file content.** The delivery file exists in the vault and is accessible to the assessment engine via a separate non-RAG path — never via the renderer, never via the Tutor, never via any student-facing endpoint.

This is a physical constraint, not a policy. The backend must enforce it at the API layer: `GET /v1/lessons/{id}` returns canon content only. If the lesson ID maps to a delivery file, the endpoint returns 403.

### 2.3 Frontmatter as Renderer Instruction Set

Every canon chapter file will carry a frontmatter block that the renderer reads as its instruction set. The SOP (see Part 5) defines the required fields.

The renderer reads:
- `segments[]` — the ordered sequence of block types and time allocations
- `layer` — determines which content protection tier applies
- `pillar` — determines visual preset (V1/V2/V3 colour system)
- `tier` — determines component density (Tier 1 lighter, Tier 2 deeper)
- `chapter_id` — used in watermark and citation display

Everything else is derived from the MD body, parsed by the segment router.

### 2.4 Vault Server (Future State — Phase 2)

When the vault server is implemented, it replaces direct DB lesson storage:
- Vault server watches the vault directory for MD file changes
- On change: parses frontmatter, validates against SOP schema, emits update event
- academy-api queries vault server instead of lessons table
- Postgres lessons table retains: chapter_id, enrollment gate, progress state, metadata
- Postgres does NOT store: lesson content (that lives in vault)

The renderer is vault-server-agnostic. It receives a raw MD string via the API response and parses it locally. When the source changes from stub → DB → vault server, the renderer behaviour is unchanged.

---

## PART 3 — THE COMPONENT SYSTEM

### 3.1 Design Philosophy

The renderer is a **component router**, not a document viewer. It does not render MD as HTML. It parses MD into structured sections, identifies the block type of each section from frontmatter tags, and routes each section to the correct React component. Each component is independently designed and can be upgraded without affecting others.

This is the architectural decision that enables the three-stage evolution:
- Stage 1: Components render document-style (flat, readable, structured)
- Stage 2: Components gain animation props (entrance, scroll-trigger, motion)
- Stage 3: Components gain video generation hooks (section → scene)

The MD source never changes. The components evolve.

### 3.2 The Five Components

#### Component 1: `HookBlock`
**Teaching method:** Cognitive disruption before content delivery.
**Vault marker:** `## Opening hook` or `layout: hook` frontmatter tag on section.
**Structure:**
```
[Question display]
  ↓ Student reads, 30-second minimum before input appears
[Free text input]
  ↓ Student types any response (any length accepted — Option A launch)
  ↓ Submit button activates
[Explanation reveal]
  ↓ Animated reveal of the canonical explanation
  ↓ Side-by-side comparison: student response / canonical explanation
[Transition to Block 1]
```
**Time enforcement:** Minimum 3 minutes total. Input appears at 30s. Explanation unlocks after any submission. No visible countdown.
**Stage 2 addition:** Explanation reveal gains entrance animation.
**Stage 3 addition:** Hook question becomes a video scene with narration.

#### Component 2: `ContentBlock`
**Teaching method:** Structured exposition — story → point → evidence → governance connection.
**Vault marker:** `## Block:` heading prefix, or `layout: content` frontmatter tag.
**Structure:**
```
[Block title]
[Content paragraphs — progressive reveal at reading pace]
  Each paragraph: ~200 words/min stream rate
  Paragraphs unlock sequentially — student cannot skip ahead
[Optional: QuintupleCallout inline]
  Triggered by "> **Quintuple connection:**" blockquote in MD
[Optional: KeyTakeaway inline]
  Triggered by "> **Key concept:**" blockquote in MD
[End of block: optional reflection prompt]
  If present in MD: brief free-text input, 30s minimum, any response continues
```
**Time enforcement:** Content streams at reading pace. Each paragraph waits for previous to complete streaming before next begins. No visible progress bar — immersion, not friction.
**Stage 2 addition:** Paragraph entrance animations (fade up).
**Stage 3 addition:** Each paragraph becomes a narrated slide.

#### Component 3: `ActivityBlock`
**Teaching method:** Application under constraints — students produce output, not consume it.
**Vault marker:** `## Activity:` heading prefix, or `layout: activity` frontmatter tag.
**Structure:**
```
[Activity title + type indicator (gap exercise / risk register / case analysis / expectation mapping)]
[Task description — full visibility immediately]
[Context panel — relevant facts/data needed to complete the task]
[Response area — appropriate to activity type:]
  gap_exercise: checklist with tick/cross toggles
  risk_register: structured table with rows the student fills
  expectation_mapping: free text with structured prompts
  reflection: free text
[Submit button — activates after minimum time AND response has content]
[Feedback reveal]
  Stub: "Your response has been recorded. Review the model answer below."
  Phase 2: Tutor validates and gives personalised feedback
[Transition to next segment]
```
**Time enforcement:** Submit disabled until (a) minimum time elapsed AND (b) response has meaningful content (>20 characters). No visible countdown.
**Stage 2 addition:** Activity type-specific UI animations.
**Stage 3 addition:** Activity becomes an interactive scene with the tutor as narrator.

#### Component 4: `SessionCloser`
**Teaching method:** Synthesis and forward bridge.
**Vault marker:** `## Session close` or `## Comprehension check` heading, or `layout: closer` frontmatter tag.
**Structure:**
```
[What you covered — auto-generated from segment titles]
[3 comprehension questions — drawn from MD closer section]
  Student answers verbally (no input required — honour system)
  "I understood this" / "I need to revisit" toggles per question
[XP award animation]
  XP calculated from: segments completed + minimum times honoured + activities submitted
[Bridge to next session]
  "Next: [chapter title]" with brief teaser
[Complete button]
  Triggers: progress update to backend, certificate eligibility check
```
**Time enforcement:** Minimum 2 minutes. XP animation runs for ~8 seconds (unskippable).
**Stage 2 addition:** XP award sequence becomes a cinematic moment.
**Stage 3 addition:** Closer becomes a produced "summary episode."

#### Inline Component: `QuintupleCallout`
**Not a block — an inline element within `ContentBlock`.**
**Vault trigger:** `> **Quintuple connection:**` blockquote.
**Render:** Amber/gold inset box within the content stream.
```
┌─────────────────────────────────────┐
│ ⬡ QUINTUPLE IN PRODUCTION           │  ← amber left border, gold icon
│                                     │
│ [callout text from MD]              │
│                                     │
│ MindFleet · Live · Chennai          │  ← persistent footer
└─────────────────────────────────────┘
```
This callout appears in every session (mandated by `WS-T1-DT-00 Part 1`). The renderer must surface it — it is the live proof-of-concept that differentiates MindFleet curriculum from every other AI governance course.

### 3.3 The Segment Router

The `LessonRenderer` component is the router. It:

1. Receives `lesson.content` (raw MD string) and `lesson.frontmatter` (parsed YAML)
2. Reads `frontmatter.segments[]` for the ordered sequence
3. Parses MD body into sections by heading level (`##` = segment boundary)
4. Matches each section to its segment definition by heading text
5. Maintains `activeSegmentIndex` in state
6. Renders only the active segment's component
7. Advances `activeSegmentIndex` only when the current component signals completion

```typescript
interface SegmentDefinition {
  type: 'hook' | 'content' | 'activity' | 'closer'
  title: string
  minutes: number
  content: string        // MD content of this section
}

interface LessonRendererProps {
  chapterId: string
  content: string        // raw MD body
  frontmatter: {
    chapter_id: string
    title: string
    layer: 'A' | 'B' | 'C'
    pillar: 'V1' | 'V2' | 'V3'
    tier: 1 | 2
    total_minutes: number
    segments: Array<{
      type: string
      title: string
      minutes: number
    }>
  }
  studentPseudonym: string    // for watermark
  onComplete: () => void      // called when SessionCloser completes
}
```

### 3.4 Segment Progress UI

Persistent across all segments (not part of any individual block):

```
[Chapter 1.2.1]  Block 2 of 6  ·  45 min remaining  [▓▓▓░░░░░░░]
```

- Chapter ID (left, mono, small)
- Current segment label and total (centre)
- Estimated remaining time (derived from segment time allocations minus elapsed)
- Progress bar (10 segments → 10 segments shown as filled/active/empty)
- Z-index: above content, below tour overlay
- Does NOT show a countdown clock — remaining time updates on segment completion, not live

---

## PART 4 — TIME-LOCK PEDAGOGY LAYER

### 4.1 Design Principle

Time enforcement is achieved through **immersive sequencing**, not visible restriction.

The student should feel engaged, not policed. The mechanism:
- Content streams progressively (paragraphs appear one at a time at reading pace)
- Actions are required before progression (response submission, toggle confirmation)
- Continue button appears only when conditions are met
- No countdown timers are ever displayed to the student

This is Option A (soft gate) as locked in the design session. Option B (hard gate with visible countdown) is explicitly not the approach.

### 4.2 Time Enforcement per Component

| Component | Minimum time | Enforcement mechanism | Student experience |
|-----------|-------------|----------------------|-------------------|
| HookBlock | 3 minutes | Input appears at 30s; explanation unlocks after submission | Reads question, thinks, types response |
| ContentBlock | Derived from word count at 150 WPM baseline (Comfortable preset); 110/150/200 WPM three-preset range, learner-selectable in Preferences; soft minimum = 65–75% of estimate, not 100% | Paragraphs stream sequentially; end-of-block button appears after last paragraph | Reads content at natural pace |
| ActivityBlock | Per segment.minutes in frontmatter | Submit disabled until time elapsed AND response has content | Completes task |
| SessionCloser | 2 minutes | XP animation is unskippable (8s); minimum display before Complete appears | Reviews synthesis |

**Accessibility override (mandatory, all components):** an unbounded "need more time" control is always available to the learner, exempting them from every minimum-time enforcement above. This satisfies WCAG 2.2 SC 2.2.1 (timing adjustable — Level A, non-optional); no minimum time is enforced against a learner who invokes it.

### 4.3 Time Tracking

For backend progress reporting:
- `time_entered`: timestamp when segment becomes active
- `time_exited`: timestamp when student advances to next segment
- `time_spent_seconds`: `time_exited - time_entered` per segment
- These are sent to `PATCH /v1/progress/:moduleId` on segment completion

This data is the evidence base for mastery calibration. A student who spends 45 seconds on a 20-minute ContentBlock has not engaged. The backend can flag this for tutor intervention (Phase 2).

### 4.4 Crash Course Adaptation

Crash courses (3–5 chapters, ₹200–500) use the same components but:
- `total_minutes` is lower (30–60 min per chapter, not 180)
- `segments` array is shorter (3–4 segments instead of 6–8)
- No pillar section grouping in module listing (flat list)
- Same time-lock mechanics — minimum times scale with `segment.minutes`

The renderer is preset-aware but pedagogy-agnostic. The same enforcement logic applies regardless of course depth.

---

## PART 5 — CONTENT PROTECTION LAYER

### 5.1 Protection Hierarchy

From strongest to weakest:

| Layer | Mechanism | Strength | Defeats |
|-------|-----------|----------|---------|
| 1 | Auth + enrollment gate (backend) | Strongest | Anonymous access, link sharing |
| 2 | Session-scoped JWT on content API | Strong | Replay attacks |
| 3 | Canon/delivery physical split | Strong | Answer key leakage via tutor |
| 4 | Pseudonym watermark (frontend) | Medium | Screenshot sharing (traceable) |
| 5 | Text selection + right-click disabled | Weak-Medium | Casual copy-paste |
| 6 | Print CSS blocking | Weak | Screen recording |
| 7 | DevTools detection + blur | Deterrent | Advanced users |

Layers 1–3 are backend/architectural. Layers 4–7 are frontend.

**Critical understanding:** Layers 5–7 are deterrents, not locks. A determined bad actor with a phone camera can always capture screen content. The real protection is Layers 1–3 — content that requires authentication, is session-scoped, and never exposes answer keys.

### 5.2 Pseudonym Watermark Specification

```
Implementation: fixed position div, inset: 0, pointer-events: none, z-index: 30
Content: student pseudonym repeated diagonally across the viewport
Text: "{pseudonym} · MindFleet Academy · {date}"
Font: var(--font-mono), 11px
Opacity: 0.035 (visible on screenshot capture, invisible during normal reading)
Rotation: -30deg
Repeat pattern: 200px × 80px grid
Color: var(--ink) (adapts to light/dark mode)
```

The pseudonym is the gamification pseudonym from the Trophy.so integration — already pseudonymised, DPDPA-compliant, traceable back to the student via the pseudonym table (held by Quintuple, not exposed in any student-facing surface).

If a student shares a screenshot of lesson content, the watermark identifies which account captured it. This is the enforcement mechanism, not the prevention mechanism.

### 5.3 Frontend Protection Implementation

Applied to the `LessonRenderer` wrapper div:

```typescript
// On mount:
useEffect(() => {
  const el = rendererRef.current
  if (!el) return

  // Disable right-click
  const noContext = (e: MouseEvent) => e.preventDefault()
  el.addEventListener('contextmenu', noContext)

  // Intercept copy shortcut (Cmd/Ctrl+C)
  const noCopy = (e: KeyboardEvent) => {
    if ((e.metaKey || e.ctrlKey) && e.key === 'c') e.preventDefault()
  }
  el.addEventListener('keydown', noCopy)

  // Blur on visibility change (tab switch, window blur)
  const onVisChange = () => {
    if (document.hidden) setContentBlurred(true)
    else setTimeout(() => setContentBlurred(false), 500)
  }
  document.addEventListener('visibilitychange', onVisChange)

  return () => {
    el.removeEventListener('contextmenu', noContext)
    el.removeEventListener('keydown', noCopy)
    document.removeEventListener('visibilitychange', onVisChange)
  }
}, [])
```

CSS on all text-rendering elements within the renderer:
```css
.lesson-renderer * {
  user-select: none;
  -webkit-user-select: none;
  -webkit-user-drag: none;
}

@media print {
  .lesson-renderer {
    display: none !important;
  }
  .print-blocked-message {
    display: block !important;
  }
}
```

### 5.4 What Is NOT Implemented (Acknowledged Gaps)

- Screen recording: no browser API can block it
- Phone camera: no technical solution
- Browser extension that strips CSS and re-enables selection
- View-source on the raw API response (mitigated by session-scoped JWT)

These are acknowledged gaps documented here so they are not re-debated in implementation sessions. The risk is accepted. The watermark is the mitigation.

---

## PART 6 — THE THREE-STAGE EVOLUTION

### Stage 1: Document Renderer (Launch — Current Scope)

**Capability:** Clean, structured, typographically precise prose rendering.

**What each component renders:**
- HookBlock: question card → input field → explanation reveal (CSS transition)
- ContentBlock: paragraph-by-paragraph text streaming
- ActivityBlock: task description + response input + feedback reveal
- SessionCloser: synthesis text + XP counter + bridge card

**Visual system:** Lavender Signature design system (var(--paper), var(--surface), var(--gold), var(--accent)). Pillar-coloured accents (V1: verdant, V2: amethyst, V3: verdant-deep). Layer badges (A: blue, B: green, C: amethyst).

**Effort to publish a new chapter:** Author MD → add frontmatter → push to vault → rendered automatically. Zero design work per chapter.

### Stage 2: Animated Renderer (Phase 2)

**Capability:** Entrance animations, scroll-triggered reveals, motion on block transitions.

**Additions to each component:**
- HookBlock: question appears with dramatic entrance (scale up from 95%)
- ContentBlock: paragraph entrance (fade up, 200ms stagger between paragraphs)
- ActivityBlock: task reveal with motion
- SessionCloser: XP counter animates (count-up effect, particle burst at award)
- Transitions between segments: crossfade or slide

**Vault change required:** None. Optional `animation:` frontmatter field for per-chapter overrides (e.g., `animation: entrance` vs `animation: none`). Renderer falls back to Stage 2 defaults if absent.

**Effort to upgrade existing chapters:** Zero re-authoring. All existing MD chapters gain Stage 2 rendering on renderer upgrade.

### Stage 3: Cinematic Renderer (Future)

**Capability:** MD sections become video scenes. The vault file drives automated video production.

**Architecture:** Each segment maps to a "scene script." A scene generator reads the MD section, identifies: narrator text (body paragraphs), visual cue (Quintuple connection → show MindFleet dashboard), on-screen text (key concepts → text cards), timing (from segment.minutes). A render pipeline converts scene scripts to video frames. The student watches, not reads.

**Vault change required:** Optional `scene:` frontmatter tags for visual cue hints. Renderer falls back gracefully if absent.

**The Netflix analogy:** The MD file is the screenplay. Stage 3 is the film. The same screenplay produces both the readable version (Stage 1/2) and the cinematic version (Stage 3) without being rewritten.

**Competitive implication:** At Stage 3, MindFleet produces video-quality curriculum at the cost of text authoring. The gross margin on content production inverts entirely.

---

## PART 7 — CURRICULUM AUTHORING SOP

### 7.1 Frontmatter Template (Lesson Files)

Every canon chapter file that will be served to the lesson renderer must carry this frontmatter:

```yaml
---
chapter_id: "V1.2.1"
title: "OWASP Top 10 for LLM Applications"
layer: "A"
pillar: "V1"
tier: 1
agent_scope: tutor
type: canon-chapter
total_minutes: 180
segments:
  - type: hook
    title: "The Question That Changes Everything"
    minutes: 15
  - type: content
    title: "LLM01 — Prompt Injection"
    minutes: 25
  - type: content
    title: "LLM02–04 — Output, Poisoning, DoS"
    minutes: 25
  - type: activity
    title: "Risk Classification Exercise"
    minutes: 20
  - type: content
    title: "LLM05–10 — Supply Chain to Consumption"
    minutes: 30
  - type: activity
    title: "Governance Mapping Exercise"
    minutes: 20
  - type: closer
    title: "What You Now Know"
    minutes: 10
status: locked
version: "1.0"
---
```

### 7.2 MD Body Conventions

Section boundaries are `##` headings. The renderer uses heading text to match sections to segment definitions.

```markdown
## Opening hook

[Hook question text here]

[Blank line — renderer waits here for student input]

> **Explanation:** [Explanation text revealed after student submits]

---

## Block: LLM01 — Prompt Injection

[Content paragraphs here — each paragraph separated by blank line]

> **Quintuple connection:** [How MindFleet addresses this risk in production]

> **Key concept:** [Callout for most important takeaway]

---

## Activity: Risk Classification Exercise

**Activity type:** risk_register

**Task:** [Task description here]

**Context:** [Facts/data the student needs]

**Model answer:** [This section is EXCLUDED by the delivery-file split — it lives in the delivery file, not here]

---

## Session close

[Synthesis text]

**Comprehension check:**
1. [Question 1]
2. [Question 2]
3. [Question 3]

**Next session:** [Bridge text]
```

### 7.3 The Routing Rule (from CAS v1.2)

The canon/delivery routing rule applies here exactly:

- **Told to students → canon file** (rendered by lesson renderer, indexed by tutor RAG)
- **How to teach or grade → delivery file** (internal-exclude, never reaches student or renderer)

For the renderer specifically:
- Task descriptions → canon (student needs to see them)
- Model answers → delivery (student must NOT see them)
- Quintuple connections → canon (student learning)
- Trainer facilitation notes → delivery (irrelevant to renderer)
- Comprehension check questions → canon (student sees the questions)
- Comprehension check answers → delivery (never rendered)

### 7.4 Crash Course Authoring

Crash courses follow the same SOP with these differences:
- `tier: 0` (new tier value for crash courses — renderer applies crash course preset)
- `total_minutes: 45` (or 60 or 90 — per crash course design)
- `segments` array has 3–4 entries, not 6–8
- `pillar` field is optional (crash courses are not pillar-structured)

The crash course preset applies a flatter visual treatment — no pillar colour accents, single accent colour throughout, slightly more compact component density.

---

## PART 8 — BACKEND ENDPOINT SPECIFICATION

These endpoints are required to serve the lesson renderer. They are specified here for the backend team.

### 8.1 Current Phase (Phase 1 — DB-backed)

```
GET /v1/lessons/{lessonId}
  Auth: JWT required
  Enrollment check: user must be enrolled in the course containing this lesson
  Returns:
    {
      id: string,
      chapter_id: string,
      title: string,
      content: string,        // raw MD body (canon file content only)
      frontmatter: {          // parsed YAML from canon file frontmatter
        layer: 'A' | 'B' | 'C',
        pillar: 'V1' | 'V2' | 'V3',
        tier: number,
        total_minutes: number,
        segments: SegmentDefinition[]
      },
      student_pseudonym: string   // from gamification pseudonym table
    }
  Errors:
    401 — not authenticated
    403 — not enrolled OR lesson is a delivery file (never expose delivery content)
    404 — lesson not found

PATCH /v1/progress/{moduleId}/segments
  Auth: JWT required
  Body:
    {
      segment_index: number,
      segment_type: string,
      time_entered: string,     // ISO timestamp
      time_exited: string,      // ISO timestamp
      response_submitted: boolean,
      response_length: number   // character count, not content (privacy)
    }
  Returns: { ok: true, mastery_state: string }
```

### 8.2 Future Phase (Phase 2 — Vault Server)

```
GET /v1/lessons/{lessonId}
  Same interface as Phase 1 — renderer is unchanged
  Backend implementation changes:
    - Fetches content from vault server instead of lessons table
    - Postgres retains: id, chapter_id, enrollment gate, progress
    - Vault server provides: content, frontmatter

Vault server (internal):
  GET /vault/chapters/{chapter_id}
    Returns: { content: string, frontmatter: object }
    Only accessible from academy-api (not student-facing)
    Requires: chapter file must have agent_scope: tutor
    Rejects: any file with agent_scope: internal-exclude
```

---

## PART 9 — OPEN QUESTIONS (Require Founder Ruling)

### Q1 — Delivery file model answer exclusion
The Activity component's "model answer" (the canonical correct response shown after submission) must come from the canon file, not the delivery file. Currently the delivery file holds answer keys (per CAS §10). For the self-paced digital renderer, a student-facing "model answer" (not the full marking rubric or trainer notes) needs to exist in the canon file.

**Ruling needed:** Should the canon file include a `> **Model answer:**` blockquote in Activity sections, kept deliberately at the level "a student could reasonably have produced this" — distinct from the full answer key in the delivery file? Or does the stub approach (Phase 1: "Your response has been recorded") suffice through launch?

**Recommendation:** Stub for launch. Add `> **Model answer:**` convention to canon file SOP before Phase 2 tutor validation is implemented.

### Q2 — Crash course tier value
The frontmatter SOP above introduces `tier: 0` for crash courses. This is not currently a valid value in the vault's Chapter Authoring Standard (CAS v1.2 recognises `tier: 1` and `tier: 2`). A CAS amendment is needed before crash course content is authored.

**Ruling needed:** Is `tier: 0` the right convention, or should crash courses use `tier: 1` with a `course_type: crash` field?

### Q3 — Delivery file timing data
The session facilitation guides (`WS-T1-S01` through `WS-T1-S10`) contain Time Plan tables that specify segment durations. These tables are in delivery files (trainer facilitation guides), not canon files. The renderer needs segment timing from frontmatter. This requires manually transcribing the Time Plan data from delivery files into canon file frontmatter.

**Ruling needed:** This transcription is a one-time authoring task. Should it be done as part of the canon file authoring SOP (AG adds the `segments[]` array when authoring each canon file), or as a separate pass after canon files are complete?

**Recommendation:** Inline — add `segments[]` array to canon file frontmatter during canon file authoring, not as a separate pass. The Time Plan is derived from the teaching design and belongs in the instructional spec.

---

## PART 10 — WHAT THIS DOCUMENT LOCKS

The following decisions are locked by this document and require explicit founder approval to change:

1. The renderer is a component router, not a document viewer
2. Five components: HookBlock, ContentBlock, ActivityBlock, SessionCloser, QuintupleCallout
3. Soft gate time enforcement (no visible countdown timers)
4. Option A Hook response for launch (any response unlocks explanation)
5. Pseudonym watermark (not email, not name)
6. Canon files only ever reach the renderer (delivery files are physically excluded)
7. Frontmatter `segments[]` array is the renderer's instruction set
8. Three-stage evolution: document → animated → cinematic (same MD source)
9. `GET /v1/lessons/{id}` is enrollment-gated and returns only canon content
10. Crash courses use the same component system with a flat-list preset

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.1 | 2026-08-14 | WPM baseline revised 200→150 (three-preset range 110/150/200) + accessibility override added, per AP-S6 research (pacing-equity study) and Founder ruling 2026-08-14. | ctopod (Engineering) |
| v1.0 | 2026-06-16 | Initial architecture. Based on curriculum vault analysis (WS-T1-S01 through S10, DT-00, CAS v1.2, ADR P-001/002/003), design session decisions, and content pipeline design. | AG via Claude |

---

*Ratification required from AG before this document is committed to vault or any implementation begins.*
