---
title: "AI Governance Experience — from a catalogue that lists to a product that demonstrates"
type: plan
status: living
version: v1.0
last_updated: 2026-10-30
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Programme/AI-Governance-Experience-v1.0.md"
tags: [academy, frontend, design, ux, ai-governance, wow, motion]
related:
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# AI Governance Experience

> **Priority 1 product work.** AI Governance is the only live programme and the first one colleges buy. Everything here is aimed at one judgement: *does this look like a platform that understands governance, or like a course catalogue?*

## The mandate, in the founder's words

> "100+ professors and teachers, 50+ education experts interviewed — content valuable, presentation boring / no WOW. Customer oriented not company oriented."

That is the finding this document exists to answer. It is **not** a mandate to rebuild the frontend. The design system is already largely built — **31 of 32 tokens, 7 of 8 §5 principles, `tokens.css` at 38 lines.** The system is fine. What is on screen does not use it.

## What the current dashboard actually does

Reviewed 30 Oct at `learn.quint.co/dashboard`.

### Defects — these are bugs, not taste

| # | Observation | Why it is a defect |
|---|---|---|
| **D-1** | The large pale **"Q" loop watermark renders on top of the content**. It is visible across the "AI Governance Programme" card and the coming-soon tiles, washing out text. | It is an overlay above the content layer, not behind it. This is a z-index/layering fault, and it degrades contrast on the primary call to action. **Fix first — it is a one-line bug that currently makes the product look broken.** |
| **D-2** | Roughly **400px of empty space to the right** of the content column. | The layout is capped narrow while the viewport is wide. Reads as unfinished rather than as generous margins. |
| **D-3** | Three **identical** "preview only · locked" tiles occupy the largest block below the fold. | The biggest visual real estate on the page carries zero information. Three identical grey boxes is a placeholder, and placeholders signal "not ready". |
| **D-4** | "LEARNING IDENTITY / AG / Learner" occupies prime top-right space to display one letter and one word. | High-value space spent on a non-feature. |
| **D-5** | Progress is a **4px bar at 20%** with "5 of 25 lessons · 20% mastery". | No milestone, no sense of what is next, no reward. This is the learner's returning touchpoint and it is inert. |
| **D-6** | A learner sees **twelve sidebar items**, including Faculty, Escalation Queue, Review, Platform overview, Students. | Admin surfaces are exposed to the learner role. It makes the product look like an internal tool. |
| **D-7** | The page contains **no governance artefacts** — no diagram, no risk register, no policy, no data beyond a progress bar. | For a product called AI Governance, this is the most important omission on the page. |

### Judgements — these are taste, and arguable

- Cream/beige ground with a single gold accent reads *premium but passive*. It has no signal colour to show state — nothing is ever amber, nothing is ever verified-green.
- A uniform, small type scale means nothing is loud. There is no headline that carries a page.
- Card-on-card nesting at every level removes depth cues; every block has the same weight.

## The direction: an instrument panel, not a brochure

The subject is **governance** — risk, authority, accountability, audit, evidence. The visual language should borrow from instruments and policy documents, not from lifestyle edtech.

| | Current | Direction |
|---|---|---|
| Metaphor | brochure | **instrument panel** |
| Colour | one gold accent | gold (brand/action) + **signal colours for state**: verified, attention, risk |
| Density | uniformly sparse | **dense where it earns it** — registers, matrices, ladders |
| Diagrams | none | **first-class citizens**, drawn, not illustrated |
| Type | flat scale | clear hierarchy — a page has one loud element |
| Motion | none visible | **purposeful reveal** — diagrams assemble, progress counts, certificate arrives |

**Keep what already works.** The `grounded · cited · audited` pill in the header is the single most differentiated element on the screen. That is the product's actual promise. Make it a system — show the citations, show the audit trail — rather than a badge.

## The five WOW moments

Ranked by impact per day of work, and all specific to this programme rather than generic polish.

### 1. Governance diagrams (highest value — build first)

The programme teaches decision rights, risk classification, escalation, and audit. Every one of those is a **picture** before it is a paragraph.

| Diagram | Concept | Interaction |
|---|---|---|
| **Decision-rights tree** | who may decide what, and where authority stops | branching — choose a scenario, watch the path resolve |
| **Risk classification flow** | intake → assess → classify → assign owner | staged reveal, ties to the item bank's risk items |
| **Escalation ladder** | thresholds that move a case up a level | slider changes the threshold and the ladder re-renders |
| **Evidence/audit chain** | which artefact proves which claim | connected nodes, hover to trace |

**Built as hand-authored SVG in React, not images.** They must be themable by the existing tokens, accessible (real text, focusable nodes), and they must animate. An image cannot do any of those.

**Why this is first:** a dean or a government official forms their opinion in about four seconds. A diagram is what they remember and what they describe to a colleague afterwards.

### 2. Mastery map replaces the progress bar

Twenty-five lessons as a **map of states** — not started, in progress, mastered, cited. The learner sees the shape of the programme and where they are in it, plus what is next. This converts the inert 4px bar (D-5) into the reason a learner returns.

### 3. The certificate reveal

The end of the programme is currently the most anticlimactic moment in the product. It should be the opposite: a deliberate sequence, the learner's name resolving, the signature appearing, a **verifiable certificate ID** with a public verification page behind it.

Doing this well also answers a procurement question — "can a college verify a certificate?" — with a demonstration rather than a promise.

### 4. Grounded answers, made visible

The tutor's differentiator is that it cites. Show it: answer renders, citations resolve to lesson passages, the quoted span highlights in place. This is `grounded · cited · audited` becoming behaviour rather than a label. It also reuses the chain's exact-contiguity guarantee, which is now enforced by `0099`.

### 5. Motion system

Not decoration — *causality*. Elements that move should be showing what caused what: a diagram assembling in evaluation order, a progress figure counting, a lesson card lifting as it becomes available.

**Framer Motion**, with a small shared set of transitions so the product feels like one thing. Respect `prefers-reduced-motion` — it is also a procurement checkbox.

## Work sequence

Ordered so that every step is demo-visible, and so seed data arrives early enough to judge everything else against a realistic screen.

| # | Work | Days | Demo-visible | Depends on |
|---|---|---|---|---|
| B0 | Design direction sign-off against the table above | 0.25 | — | — |
| **B1** | **Shell:** fix the watermark overlay (D-1), widen the content column (D-2), role-scope the sidebar (D-6) | 1 | **yes** | B0 |
| **B7** | **Demo seed data:** 3 colleges, rosters, enrolments, 5 completed lessons, 1 issued certificate | 1 | **yes** | — |
| **B2** | **Catalogue redesign:** replace the three identical tiles (D-3), make the active programme card carry the page, use the identity space for something real (D-4), mastery map (D-5) | 1.5 | **yes** | B7 |
| **B4** | **Governance diagrams** — decision-rights tree first, then risk flow | 3 | **yes** | B0 |
| B3 | Lesson experience: type hierarchy, completion feedback, next-step affordance | 2 | yes | B2 |
| B5 | Certificate reveal + verification page | 1 | yes | B7 |
| B6 | Motion system across the above | 1.5 | yes | B2–B5 |

**≈ 11 working days** for the full sweep. **B1 + B7 + B2 ≈ 3.5 days** produces a dashboard that no longer looks like a placeholder — that is the minimum viable WOW, and it should land first.

## Explicitly not in this scope

| Item | Why |
|---|---|
| **Interactive labs** | 4–8 weeks: runtime, sandboxing, state, grading. Sequencing in `Academy-Delivery-Roadmap-2026-Q4-v1.0` Track C |
| **TTS / STT** | 2–3 weeks: provider, streaming, fallback, latency. Track C |
| **New design system** | already built; this is applying it, not rebuilding it |
| **Other programmes** | AI Governance is the only live one. Placeholders stay placeholders until the pilot signs |

## How this is judged

Not by "does it look better." By three questions a college dean or a government official will ask in the first minute:

1. *What is this?* — answered by the catalogue carrying a clear, single proposition
2. *Does it take governance seriously?* — answered by the diagrams and the citation behaviour
3. *Could I put my students on this?* — answered by populated data, a working login, and a certificate that verifies

If those three land, the design worked. Everything else is refinement.

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial plan. Records the seven defects visible in the current dashboard screenshot — including the watermark overlay rendering above content, which is a bug rather than a style choice — separates them from three arguable taste judgements, sets the "instrument panel not brochure" direction, names five WOW moments with the governance diagrams ranked first, and sequences the work so a minimum-viable dashboard lands in 3.5 days. | masterpod (Strategy & Capital) |
