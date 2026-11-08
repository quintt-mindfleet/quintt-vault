---
title: "Home Page — Approved Narrative and Hero Specification"
type: content-specification
status: approved
version: v1.0
last_updated: 2026-11-08
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[website-copy-standard-hv1-conformance-v1.0]]"
  - "[[website-content-and-claim-register-v1.0]]"
  - "[[website-archetype-and-component-specs-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/home-page-narrative-v1.0.md
tags: [website-program, copy, home-page, approved]
---

# Home Page — Approved Narrative

Founder-approved 8 November 2026. This supersedes the home page copy in `BUILD-FE-036` §2.

Seven sections. The order carries the argument: what we are → why this role exists now → why governance must come first → what the programme is → what else we sell → what we cannot prove → one action.

---

## Two corrections that govern the whole page

### Programme duration

| | |
|---|---|
| **Whole programme** | **180+ hours** |
| Stage 1 — AI Governance | 25 sessions, 75 hours, 3 blocks, 3 capstones |
| Stage 2 — FDE | 5 modules, remainder of the 180+ |

**"25 sessions, 75 hours" is Stage 1, not the programme.** Any page that presents it as the whole thing is wrong — including `brand-architecture-and-service-positioning-v0.2` line 132 and claim-register row C10, which are accurate about Stage 1 but read as though they describe the whole.

`D-PROD-04` locks 75 hours / 4,500 minutes for the AI Governance Programme and remains correct on that point. It does not describe the two-stage total.

### Pricing

| | | |
|---|---|---|
| Stage 1 — AI Governance | ₹10,000 | |
| Stage 2 — Forward Deployed Engineer | **₹15,000** | |
| Both stages | **₹17,500** | against ₹25,000 — saves ₹7,500 |

**₹7,500 is a saving, not a price.** The earlier framing ("Stage 2 is ₹7,500 incremental") was arithmetic published as the value of FDE, and it made a ₹15,000 programme look like an add-on. Institutional cohorts are quoted on request.

---

## §1 · Hero

![Hero artwork](/media/hero/01-home-hero.webp)

**Surface** — inverse (dark). The only dark surface above the fold; §3 becomes light as a consequence.

**Eyebrow** — `QUINTUPLE TECHNOLOGY`, mono 12px, with a 6px `--accent-on-dark` dot.

**Headline** — two authored lines, never left to wrapping:

> AI infrastructure
> your institution can defend.

Display, Hanken Grotesk 300, `clamp(2.75rem, 5vw, 4.75rem)`, lh 1.04, −0.03em.

**Dek** — Every answer cited, every access controlled, every decision reconstructable by someone who was not in the room when it was made. (19px, max 46ch, `--on-inverse-muted`.)

**Primary** — Enrol → `/academy/programme`. White-filled, never teal: `#0F5F54` on `--inverse` fails contrast.
**Secondary** — See the proof → `/proof`, ghost white.

**Status line** — `Academy live · Campus pilot · Distribution — one deployment`. Occupies the credibility slot the reference design fills with customer counts, which we cannot claim.

**Evidence rail** — `180+ hours` Whole programme · `25` Audit sessions, Stage 1 · `5` FDE modules, Stage 2 · `₹10,000` Stage 1.

`ap-south-1` is deliberately absent. Residency belongs on `/security` and `/proof` where it is an argument, not on a first-screen glance where it reads as infrastructure trivia.

### Layout

- 12 columns, 1200px container, 80px margins
- Text column cols 1–5, **max 620px, hard cap 44%** — the artwork's bright panel begins at ~45%
- Artwork `object-fit: cover`, anchored right, bleeds past the viewport edge; never boxed
- Height `min(92vh, 820px)`, floor 680px

### Artwork

`public/media/hero/01-home-hero.webp`, supplied manually. Dark navy chamber; a framed glass-and-metal membrane on the right; hundreds of pale teal threads arriving, nearly all stopping at the surface, one passing through.

The image depicts the proposition: **the boundary refuses, and the refusal is the product.** A portal would have said the opposite.

- 2560w primary, 1280w variant, under **180 KB at 1280w** — this is the LCP element
- `<img fetchpriority="high">`, never lazy, never a CSS background
- Explicit `width`/`height` to prevent CLS

### Scrim

```
linear-gradient(90deg,
  rgba(19,24,42,.97) 0%,
  rgba(19,24,42,.88) 38%,
  rgba(19,24,42,.40) 62%,
  rgba(19,24,42,0) 78%)
```

Plus a flat 72% overlay below 768px, and a bottom gradient behind the rail. Without the left scrim, text drifts across the threads and contrast becomes unpredictable.

### Tokens added

`--accent-on-dark: #6fbfae` — 8.2:1 on `--inverse`. For small accents only; never for a filled button.

### Motion

**None.** No parallax, no slow zoom. A drifting hero image is one of the tells that separates a considered site from a template, and the reveal budget is better spent elsewhere.

---

## §2 · The Forward Deployed Engineer

*Light surface, tall. Evidence rail beneath.*

**Eyebrow** — THE FORWARD DEPLOYED ENGINEER

**Heading** — The job the AI industry cannot fill fast enough.

Job postings for forward deployed engineers rose 729% between April 2025 and April 2026, from 643 to 5,330. OpenAI and Anthropic opened dedicated forward-deployed units in the same month. Google is hiring hundreds. AWS committed a billion dollars to a unit built around the role.

When a job grows that fast, something upstream has moved. Building a capable model stopped being the hardest part of the problem. Getting one to work inside an organisation that already has a data model, a compliance team and a deadline became the hardest part instead.

An FDE does that work on site. Palantir built the role twenty years ago, and the rest of the industry has spent two years copying it — because a frontier model does not close an enterprise deal, and an engineer in the customer's building does.

**Governance is the part that gets skipped.**

An engineer who ships quickly and cannot explain what the system did is a liability inside an institution that gets audited, and every institution that matters gets audited. That is why the programme teaches governance before it teaches deployment, and why Stage 2 cannot be bought without Stage 1.

**Evidence rail** — `729%` postings growth · `643 → 5,330` Apr 2025 → Apr 2026 · `May 2026` OpenAI and Anthropic units · `$220K` median US compensation

---

## §3 · The Distinction

*Light or panel surface. The dark band moves to the hero, so this section must not be inverse.*

**Eyebrow** — WHY GOVERNANCE COMES FIRST

**Heading** — Watching AI is not the same as governing it.

A governance product, in this market, usually means a dashboard that observes a system somebody else built and reports on what it did afterwards. That is useful work. It is also downstream of the decision, and it cannot make a badly built system defensible after the fact.

We build the other kind. Policy is enforced at the data layer rather than in the application, so a query that should be refused is refused by the database, not filtered out by code somebody may adjust later. When an auditor asks what your system did last Tuesday and why, the answer is a record rather than a reconstruction.

We are upstream of the vendors who observe. The system is built so that it is observable from the first commit, which is a different job and a harder one.

*The sentence characterising the Gartner quadrant's vendors was removed. Naming a quadrant and then characterising everyone in it invites a contest we would lose more than the sentence earns.*

---

## §4 · The Programme

*Light surface, standard. Split — copy left, pricing table right.*

**Eyebrow** — THE PROGRAMME

**Heading** — Two stages. One requirement.

Stage 1 is AI governance: grounded retrieval, citation, evaluation, audit and access control, each assessed on a running system rather than described in a submission. Twenty-five sessions across seventy-five hours, three blocks and three capstones.

Stage 2 is the Forward Deployed Engineer track, five modules on taking a governed system into an institution that already has one.

Stage 2 requires Stage 1. A deployment engineer who has never personally built a governed system cannot diagnose one failing inside a client's building, and the failure mode of pretending otherwise is a credential that means nothing in the room where it matters.

**Pricing**

| | | |
|---|---|---|
| Stage 1 — AI Governance | ₹10,000 | 25 sessions, 75 hours |
| Stage 2 — Forward Deployed Engineer | ₹15,000 | 5 modules, requires Stage 1 |
| **Both stages** | **₹17,500** | against ₹25,000 — saves ₹7,500 |
| Institutional cohorts | On request | Quoted per deployment |
| Refunds | Per the refund policy | Reviewed case by case |

---

## §5 · What else we do

*Light surface, line weight — deliberately short after the pricing block.*

**Eyebrow** — ALSO

**Heading** — Three more, with their status attached.

| | | | |
|---|---|---|---|
| **Campus** | Institutional deployment, aggregate-only data access | Pilot-ready | On request |
| **Distribution** | Order, credit and route for field operations | One prior customer, zero live tenants | On request |
| **Studio** | Build, rescue and extend engagements | Engaging | On request |

MindFleet, the substrate all of it runs on, is architecture rather than a product. It is described on the About page.

---

## §6 · The other column

*Panel surface. Deliberately not inverse — a dark panel reads confident, and this block is the opposite.*

**Eyebrow** — EVIDENCE AND LIMITS

**Heading** — What we cannot show you yet.

No institution has run a Quintuple system in production for a year. We have no outcome data, no renewal data and no reference customer who will take your call.

Two of the six institutional functions are live. Four are designed or in build, and the pages say which.

We have not been through a third-party security audit, and we have not been assessed by an external DPDP auditor.

If your procurement needs a case study and a SOC 2 report, we are not that vendor yet. You should learn that in the first meeting rather than the third.

---

## §7 · Closing

*Inverse band. One action.*

**Heading** — Start with the work that fits.

**Body** — If the programme is wrong for you, you will be told so in the first conversation.

**Action** — Enrol → `/academy/programme`

---

## Removed from the previous home page

| Removed | Reason |
|---|---|
| "Consent is required by the active Edge Function and RPC; the live HTTP path is not yet independently verified" | Engineering commentary published to customers |
| Architecture layer/role table | About-page material; buyers do not want the org taxonomy on the landing page |
| Four product blocks, four CTAs | Four calls to action on one page is four exits |
| "Stage 2 is ₹7,500 incremental" | Wrong, and it positioned FDE as an add-on |
| `ap-south-1` in the hero | Infrastructure trivia in the first-screen glance |

## Claims carried

H-1 FDE postings +729% (Livemint, May 2026) · H-2 OpenAI/Anthropic units May 2026 · H-3 AWS $1B · H-4 Google hiring hundreds (Kurian) · H-5 $220K median US (Levels.fyi, Oct 2026) · H-6 Palantir pioneered · H-8 two of six functions live.

**H-2 and H-3 rest on trade coverage and need a primary source before publication.** H-5 is global context and must not be read as an Indian salary claim.
