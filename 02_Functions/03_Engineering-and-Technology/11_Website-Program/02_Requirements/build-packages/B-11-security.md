# B-11 · Security — `/security`

**Status:** issued, one work order (eleven sections).
**Source of record:** `website-content-narrative-plan-v1.0.md` **§9a** — APPROVED (Founder 2026-12-14).
**Live page:** exists — H1 kept, four sections kept verbatim, five new or extended.

---

## 0. Locked facts — these are the only security facts permitted

| Fact | Status |
|---|---|
| Customer data **never** used to train models | Founder-confirmed |
| **AWS Bedrock models only** | Founder-confirmed |
| Applications hosted in **AWS ap-south-1 (Mumbai)** | `C20` |
| DPDP roles current — institution = Data Fiduciary, Quintuple = Data Processor | `C18` |
| Release gate — all security, privacy and accessibility tests pass before launch | running now |
| Incident notice **within 72 hours of confirmation** | register row |
| Kaniyan answers from published claims, hands to humans what it can't settle | Q&A layer |

**Permanently blocked:** DPDP **penalty figures** (`B9`). Never published, in any phrasing.
**Never claimed:** SOC 2 · ISO 42001 · any certification Quintuple does not hold.

---

## 1. The distinction this page must not blur

`§9a` §5 carries a build gate: *"Bedrock inference called in-region from ap-south-1 — do not claim in-region inference until verified."*

Two sentences that look interchangeable and are not:

- ✅ **"Our applications are hosted in AWS ap-south-1 (Mumbai)."** — true, `C20`.
- ❌ **"Your data never leaves Mumbai."** — not verified. Inference region is a separate fact from hosting region.

§8 states residency at exactly the level `C20` supports, and §5 adds the model path without a region claim attached to it. If in-region inference is later verified, one clause is added to §5. Until then the page says **hosted** and **through Bedrock**, and stops.

**Language law for the whole route: "reduce" and "limit" — never "prevent."**

---

## 2. Copy — eleven sections

### 1 · Hero
- kicker `SECURITY AT QUINTUPLE`
- h1 (live, kept): **Security is part of the responsibility we take on.**
- dek: **Security cannot be an afterthought. Quintuple approaches it as part of how its products and the platform they're built on — QUINT, and the systems built on it — are designed, operated and improved.**
- two CTAs: **Explore our approach** → `#commitment` · **Discuss security** → `contact?cta=security_hero_discuss`

### 2 · The commitments — answer-first strip (NEW)
- h2: **The answers, before the questions.**
- five rows, claim + status:
  1. **Never trained on your data** — Founder-confirmed
  2. **AWS Bedrock models only** — confirmed
  3. **Hosted in AWS ap-south-1, Mumbai** — `C20`
  4. **DPDP roles current** — institution = Data Fiduciary, Quintuple = Data Processor
  5. **Incident notice within 72 hours of confirmation**
- this strip is Kaniyan's citation surface — same five claims, same wording

### 3 · Purpose (live, verbatim)
- h2: **Protect what matters. Make responsibility clear.**

### 4 · Access and authority (live, verbatim)
- h2: **The right access for the right responsibility.**

### 5 · Data stewardship (structure kept, facts added)
- h2 (live kept)
- facts: never trained — **never, not even to improve the service** · model inference runs through **AWS Bedrock** · marketing and product data are deliberately separated — the site database never touches learner records (`C21`) · all applications hosted in `ap-south-1` (`C20`) · DPDP roles (`C18`).
- **no in-region inference claim** (§1 above)

### 6 · Accountability in practice (live, verbatim)
- h2: **Important actions should be open to review.**

### 7 · The AI-specific threats (NEW)
- h2: **The threats that are specific to AI — named, and treated.**
- four risks, each mapped to shipped governance:
  - **Prompt injection** (`LLM01`) — inputs treated as untrusted; content instructions never outrank contracts; an adversarial test set runs before releases
  - **Excessive agency** — contracts and consequence levels; consequential actions require human approval
  - **Improper output handling** — output validated before it reaches a record or a screen; an answer without a source does not ship
  - **Cross-context leakage** — data separation (`C21`) plus permission-aware access
- note: **OWASP LLM Top 10, NIST AI RMF and the EU AI Act are in our curriculum — we teach them, so they're built into how we work.**
- `LLM01` and any standard number rendering as a numeral uses mono

### 8 · Trusted infrastructure (structure kept)
- three-part shared responsibility: **AWS / Quintuple / your organisation**
- `C20` stated plainly: **Applications are hosted in AWS ap-south-1 (Mumbai).**
- residency is claimed at hosting level only

### 9 · Operating discipline + incidents
- h2 (live kept): **Dependability is built through ongoing work.**
- operate / review / improve; **"not a promise that systems can never fail"**
- new line: **If an incident affects your data — including one that begins at our model provider — you will be notified within 72 hours of confirmation.**

### 10 · Evidence and assurance
- three distinctions kept: **design principle ≠ implemented control ≠ independent assurance**; **"AWS's certifications are not ours."**
- **CURRENT TODAY:** never-trained · Bedrock only · `ap-south-1` · data separation (`C21`) · DPDP roles current (`C18`) · release-gate testing
- **NOT YET:** SOC 2 · ISO 42001
- the approved line from Home: **"If your procurement needs a case study and a SOC 2 report, we are not that vendor yet. You should learn that in the first meeting rather than the third."**

### 11 · Limits + action
- h2: **What we cannot show you yet.**
- no SOC 2, no ISO 42001 today · launch-gate testing completes **before** Academy ships — no claimed pass before it happens
- Kaniyan, one line: **Ask Kaniyan — it answers from these published claims and hands to a human what it can't settle.**
- CTA: **Discuss security** → `contact?cta=security_closing_discuss`

---

## 3. Treatment

Not a spec sheet. The page's idea is **claim → evidence → gap**, and every section is shaped by which of the three it is carrying.

| # | Treatment |
|---|---|
| 1 | Type over a single hairline grid that draws itself once; reverses |
| 2 | Five rows settle in sequence, 70ms apart; the status column lights last |
| 3 | Slow, quiet — one line at large scale |
| 4 | A permission ladder of four stations, drawn left to right |
| 5 | Facts as a ruled column, not a card grid |
| 6 | Records land as stamps |
| 7 | Four risks open one at a time, each revealing its governance line below |
| 8 | Three columns separate 8px as they enter |
| 9 | Timeline of operate → review → improve, looping |
| 10 | Two columns, CURRENT and NOT YET, drawn as a ledger — **not** a bordered table |
| 11 | Quiet close; CTA settles last |

Mono for numerals only. No uppercase tracking except the kicker and the status column. No badge or shield iconography — no lock, no tick, no certification seal, because no certification exists.

---

## 4. Acceptance

Scope: authored copy of this route. Shared chrome and the Kaniyan widget itself exempt.

| # | Row | Pass condition |
|---|---|---|
| 1 | Order | eleven sections as listed |
| 2 | Live kept | §3, §4, §6 headings and §1 H1 verbatim from live |
| 3 | Facts | the five §2 claims appear with exactly the statuses given |
| 4 | Training | "never" present at §2 and §5; no hedged variant ("not typically") anywhere |
| 5 | Region | "ap-south-1" and "Mumbai" present at §2, §5, §8; **no claim that data or inference stays in Mumbai** |
| 6 | Penalties | no `B9` figure: search the route for "crore", "penalty", "penalties" |
| 7 | Certifications | "SOC 2" and "ISO 42001" appear **only** in §10 NOT YET and §11 as absent |
| 8 | Language | "prevent" does not appear in §7; "reduce" or "limit" does |
| 9 | Kaniyan | named once, in §11 only |
| 10 | Type roles | per section, N / 3 max |
| 11 | Motion | eleven treatments, all reverse, none above 600ms |
| 12 | No-JS | eleven sections in SSR; reduced motion static |
| 13 | CTA | exactly two destinations: `#commitment` and the two `contact?cta=` links |

---

## 5. Why the two hedges are the page

Every competitor's security page asserts. This one asserts six things, names two it cannot prove, and says **"we are not that vendor yet."** §10 and §11 are not disclaimers appended to a sales page — they are the section a procurement lead will screenshot and forward, because it's the only one that survives contact with their checklist.

---

## 6. Shipped + four rulings

Eleven sections, 216 tests, zero lint errors. Type roles 3·2·2·3·3·3·3·3·3·3·2 /3.

### Two rows were over-scoped — mine, not Arena 2's. That is now eight.

**Row 7** banned "SOC 2" outside the NOT YET column. But §10's mandatory procurement quote — *"we are not that vendor yet"* — **contains "SOC 2" and must**. The quote is the most honest sentence on the page; the row was wrong to constrain it. **Rescoped:** the strings may appear only as absences, in the NOT YET column or inside the approved quote.

**Row 11** demanded all eleven treatments reverse, while §3 is authored as *"deliberately still"* and §9 as a loop. **Rescoped:** nine reverse; §3 has no scroll effect by design; **§9 must still be scroll-driven and reverse** — a self-running loop is not motion, it's a decoration that plays at the reader.

### A word ban changed approved copy for no reason

§6's live copy said **"may be required"**; the build changed it to **"could be required"** to satisfy "no hedged variant (may)". The ban was aimed at hedging the **never-trained** claim, not at the English word. **Revert to live wording.**

### The Kaniyan line is a promise the site cannot keep

§11 instructs the reader: *"Ask Kaniyan — it answers from these published claims and hands to a human what it can't settle."* The launcher is an **unmounted stub**. Asking Kaniyan currently does nothing.

A page whose thesis is *"a design principle is not an implemented control"* cannot ship a CTA to a control that isn't implemented.

> **Until the launcher is mounted and verified, §11 carries:**
> *"If your question isn't answered here, ask us directly — we'd rather answer it than have you guess."* → `/contact?cta=security_closing_discuss`
>
> The approved Kaniyan sentence returns the moment the launcher answers from these five claims and hands off. Not before.

### "Before Academy ships" is stale

§11 warns that launch-gate testing completes *before Academy ships*. Home's approved copy calls Academy **live**. Both cannot stand. **Corrected:** *"Launch-gate testing completes as part of Academy's launch gate, and we will not claim a pass before it happens."* — true whether or not Academy has shipped.

Both corrections go into the reconciliation order.
