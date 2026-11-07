---
title: "Website Copy Standard — HV-1 Conformance"
type: framework
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [cmopod, designpod, masterpod]
related:
  - "[[Human-Voice-Content-Standard-v0.1]]"
  - "[[website-content-and-claim-register-v1.0]]"
  - "[[visual-identity-and-art-direction-v0.1]]"
  - "[[website-archetype-and-component-specs-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-copy-standard-hv1-conformance-v1.0.md
tags: [copy-standard, hv-1, human-voice, content, anti-slop]
---

# Website Copy Standard — HV-1 Conformance

Version v1.0 · 7 November 2026 · **Authority: how website copy is written**

Parent standard: [[Human-Voice-Content-Standard-v0.1]] (HV-1, R1–R7). This document applies it to the website and resolves where it interacts with the claim firewall.

**Why this exists.** The first design reference was reviewed by the Founder and rejected as "usual AI slop". The layout was defensible. The copy was not — it violated five of seven HV-1 requirements. This document prevents that from recurring, because the aesthetic was never the problem: the rhythm was.

---

## 1. How this sits against the other rules

Three authorities touch website copy. They do not overlap, and nothing may satisfy one by breaking another.

| Authority | Governs | Question it answers |
|---|---|---|
| **HV-1** | How it is written | Does this read as a person with a point of view? |
| **S-63 firewall** | What may be claimed | Are we allowed to say this at all? |
| **Claim register** | Whether it is true | Where is the source, and who approved it? |

Order of application: firewall → claim register → HV-1. A sentence that is permitted and sourced but reads as machine output is still a rejection.

**Ratification note.** HV-1 carries `ratification_gate: FOUNDER-TIER3-PENDING` in its own frontmatter, i.e. formally still a draft. The Founder instructed on 7 November 2026 that the website follow it strictly. That instruction is recorded as D-COPY-01 and is sufficient to bind this programme; it does not amend HV-1's own status.

---

## 2. The audit that triggered this document

The v1 reference failed on these requirements. Kept as the worked example, because rejection without a diagnosis produces the same page again.

| Req | v1 verdict | The offending line |
|---|---|---|
| **R1** Named authorship | **Fail** | No byline, no accountability line anywhere |
| **R2** Sourced claims | Partial | Prices were sourced; nothing else was |
| **R3** Burstiness (SD > 7 words) | **Fail** | Nine consecutive sentences of 12–18 words. Uniform |
| **R4** Named specificity | **Fail** | "every AI company", "almost nobody", "the things you learn" — no numbers, no names |
| **R5** Admitted uncertainty | **Fail** | The page contained no concession of any kind |
| **R6** Structural asymmetry | **Fail** | Five body sections of near-identical weight |
| **R7** No contrast-reframe | **Fail** | "Governance without deployment is paperwork. Deployment without governance is exposure." · "not a video library with a progress bar" · "The system refuses." framed as X-not-Y |

R6 is the one that matters most for design, not just copy: a template that renders every section at equal weight **manufactures** symmetry. See §5.

---

## 3. The seven requirements, as website rules

### R1 — Named authorship

| Applies to | Rule |
|---|---|
| Long-form editorial: `/about`, `/proof`, any insight or manifesto page | Named human author + accountability line |
| Product pages (`/academy`, `/academy/programme`, `/campus`, `/distribution`, `/studio`) | No byline — a product page has no author. Instead, every page carries the site-wide accountability line in the footer |

Footer line, on every page:

> `Reviewed and verified by [name], [role] · [date]`

The date is the date of the last substantive copy change, not the launch date. A stale accountability line is worse than none.

### R2 — Sourced claims

Unchanged from the existing rule: every number, quote and citation traces to a claim-register row. HV-1 adds nothing here that S-63 does not already require. It does raise the stakes: for a verifiability brand, one fabricated figure is existential.

### R3 — Burstiness

| Rule | Detail |
|---|---|
| Variance | Sentence-length standard deviation **> 7 words** per page |
| Minimum | At least one fragment of **≤ 4 words** and one sentence of **≥ 30 words** per page |
| Test | Read aloud. If the rhythm is metronomic in the ear, it fails regardless of the numbers |

### R4 — Named specificity

Banned: "studies show", "research suggests", "industry leaders", "every AI company", "most organisations", "many institutions".

Required instead: a number, a named framework, a place, a date, or a first-hand account. Where we do not have a source, **cut the sentence** — do not soften it.

### R5 — Admitted uncertainty

Every page of 300 words or more carries **at least one concession that weakens our own position**. Not a straw-man weakness. A real one.

Worked examples in use:

- "Recruiters argue with that gate most weeks. We kept it."
- "Building it this way is slower than bolting a compliance module onto a finished system, and it costs architecture decisions we cannot take back. We took the cost."
- "That feedback made us rewrite the first version of this programme."

R5 is also a conversion mechanism for this brand specifically: a governance company that admits a cost is the only kind worth believing.

### R6 — Structural asymmetry

Copy-level rule, promoted to a **design-system rule** in §5.

### R7 — Banned syntax and vocabulary

| Banned | Example |
|---|---|
| Contrast-reframe | "It's not X, it's Y" · "That's not a feature, it's a philosophy" · "X without Y is Z" |
| Hollow hooks | "Here's the kicker" · "The best part?" · "Here's what most people miss" |
| Hedging preambles | "It's important to note" · "Generally speaking" |
| Robotic transitions | "Moreover" · "Furthermore" · "Additionally" |
| Rotating filler | "quietly [verb]" · "this matters" · "shapes the future" · "lands" · "real value" · "earn trust" · "do the work" · "built different" |

**The list is perishable** — HV-1 requires re-verification quarterly. The *category* is permanent; the words rotate.

### 3.1 Vocabulary collision — "compound"

HV-1's perishable filler list includes **"compound"**. Our brand language depends on it: "Context Compounding" is a named Quintuple principle, and *"compounding context"* appears 8 times across `corporate-brand-strategy-v0.1` and `corporate-narrative-and-messaging-framework-v0.2`.

**Resolution:**

| Context | Ruling |
|---|---|
| As a *principle name* — "Context Compounding", "the Compounding Intelligence value" | Permitted. It is a proper noun in our own system, not the filler usage |
| As a *verb in marketing prose* — "context compounds", "we compound value" | **Banned.** Use "accrues", "accumulates", or name the mechanism |

The filler tell is the verb, not the noun. If a sentence uses "compound" where "grow" would fit, delete it.

---

## 4. Page-level structure

Every page of 300+ words must satisfy all four:

1. At least one section that **runs long** — the most interesting claim, given three to five paragraphs.
2. At least one section **cut to a single sentence**.
3. No two consecutive sections of comparable paragraph count.
4. One piece of **real density** — a table, a schedule, a terms list, an error output. Generic marketing pages avoid density; documents have it.

Density is the structural cure for slop. It is also the reason the reference page now publishes its enrolment terms mid-page, before the CTA: terms are dense, checkable, and nobody expects them there.

---

## 5. The design consequence — asymmetry is not optional

R6 cannot be satisfied by a template that gives every section equal weight. Two consequences for [[website-archetype-and-component-specs-v1.0]]:

| Change | Detail |
|---|---|
| **Section weight is a variable** | Body blocks are no longer 1 unit each. Each block carries a weight — `tall` (3–5 paragraphs), `standard` (1–2), or `line` (one sentence) |
| **Vertical rhythm follows content** | Padding is set by block weight, not by a uniform 96px. A `line` block may run 56px; a `tall` block 104px |
| **Two block shapes added** | *Marginalia* — long-form text with a mono margin column carrying sources, dates and caveats. *Dense table* — full-width, as in the terms and coverage sections |
| **Component count** | 11 → 13, with the addition declared rather than invented |

A layout with uniform block heights is now a **defect**, not a preference. The visual system must be able to render asymmetry or it contradicts the copy standard it is meant to carry.

---

## 6. Enforcement

| Gate | Detail |
|---|---|
| **Writing checklist** | R3 minimums (fragment ≤ 4 words, sentence ≥ 30 words), one concession, one dense section — checked before a copy ticket moves to review |
| **Automated grep** | CI fails on: `it's not`, `that's not`, `here's the thing`, `the best part`, `studies show`, `moreover`, `furthermore`, `additionally`, `it's important to note`, `shapes the future`, `earns trust`, `built different` |
| **Human review** | Read-aloud pass by someone other than the writer. Mandatory for `/`, `/about`, `/proof` |
| **Fact audit** | Every number traced to a claim-register row by a reviewer who is not the writer — HV-1 Stage 2 |
| **Accountability line** | Present and dated on every page; checked against the last copy commit |

---

## 7. Acceptance

| # | Check |
|---|---|
| 1 | No contrast-reframe syntax anywhere in rendered output |
| 2 | Every page ≥ 300 words carries a genuine concession |
| 3 | Every page has at least one dense element (table, list, output, schedule) |
| 4 | No two consecutive sections of equal weight |
| 5 | Accountability line present, dated, and current |
| 6 | Zero hits on the CI grep list |
| 7 | Every number traces to a claim-register row |
| 8 | Read-aloud pass signed off by a second person for `/`, `/about`, `/proof` |
