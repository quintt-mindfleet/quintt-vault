# B-12 · Contact — `/contact`

**Status:** issued, one work order (four blocks, no narrative).
**Source of record:** plan **§10** row (`/contact`) · **§11 rule 12** (enterprise funnel) · **§10b** visual seed · `contact-and-lead-db-requirements-v1.0.md`.
**Live page:** keep live paths, restyle. **No narrative.** Functional clarity, scene-free.

---

## 0. What this page is

The site's single convergence. Every product page ends in a CTA that lands here, carrying an intent. The page's job is to **read that intent and not waste the reader's time** — one context card, one shared core form, a few intent-relevant fields, three light self-qualification questions. No budget interrogation. No "tell us about your challenges."

**Ten intents, one dialect:** `enrol` · `fqp` · `cohort` · `campus-briefing` · `studio-requirement` · `studio-agency` · `distribution-operation` · `security-review` · `talk` · `evidence`.

---

## 1. The mapping nobody has written down

Every page shipped so far carries a **legacy `?cta=` parameter**, and `§11` rule 12 requires them to map **1:1** to intents at implementation. If that map is missing, the context card is blank on every arriving reader — the whole feature fails silently.

**This table is the map.** Unknown parameters fall back to `talk`.

| Shipped CTA parameter | Intent | Context card line |
|---|---|---|
| `distribution_hero_operation` | `distribution-operation` | You're here from Distribution — a distribution operation. |
| `distribution_closing_operation` | `distribution-operation` | You're here from Distribution — a distribution operation. |
| `security_hero_discuss` | `security-review` | You're here from Security — a security review. |
| `security_closing_discuss` | `security-review` | You're here from Security — a security review. |
| `campus_closing_briefing` | `campus-briefing` | You're here from Campus — an institutional briefing. |
| `studio_closing_requirement` | `studio-requirement` | You're here from Studio — a build requirement. |
| `about_working_talk` | `talk` | You're here from About — a conversation about working together. |
| *(any studio agency CTA)* | `studio-agency` | You're here from Studio — an agency partnership. |
| `/academy/programme` enrol | `enrol` | You're here to enrol. |
| `?intent=fqp` | `fqp` | You're here about the Faculty Qualification Programme. |
| institutional cohort link | `cohort` | You're here about an institutional cohort. |
| evidence / procurement link | `evidence` | You're here for evidence and assurance. |

**Acceptance is behavioural:** arriving from **every** shipped CTA must produce a context card naming the right origin. A blank card is a fail.

---

## 2. The four blocks

### 1 · Header — rice, minimal
- h1: **Tell us what you're trying to move forward.**
- text: **One form, and it changes with why you arrived. Pick the journey that fits — we'll ask only what's relevant to it.**

### 2 · Context card + form — the page's whole substance
- **Context card** — driven by intent, dismissible, restated above the form: the origin line from §1 plus a **Change** control that exposes all ten journeys as a select.
- **Core form, all intents:** name · email · organisation · role · free-text *"what you're trying to move forward"* · hidden: intent · source page · original param.
- **Selection-based, not typing:** role and organisation use the approved taxonomies (industry, designation, institution type, size band). Company name is the one intentional typing field.
- **Intent-relevant extras** — the approved table, verbatim from `contact-and-lead-db-requirements-v1.0.md` §1:
  - `fqp` / `cohort` — institution type (college/organisation), cohort size band
  - `studio-requirement` / `studio-agency` — requirement text (free text)
  - `distribution-operation` — operation description (free text)
  - `security-review` — questionnaire-handoff flag (link or file reference)
  - `campus-briefing` — briefing topic (free text)
  - `talk` / `evidence` / `enrol` — none beyond core
- **Do not invent extras.** An earlier draft of this package asked for vehicle counts, student numbers and "what your procurement needs to see". None of those are in the approved table and all three are now removed.
- **Light self-qualification:** organisation · role · intent. No budget field. No "how did you hear about us."

### 3 · What happens next — the honest block
- h2: **What happens next.**
- text: **Your message is routed by journey, so it reaches the person who handles that kind of work rather than a general inbox.**
- **W-13 is open: no response SLA is published.** So the page **must not promise a reply time**. It says what it can: *"We'll come back to you — we're not going to publish a response time we can't hold to."*
- No instant-reply promise on submit. Confirmation only.

### 4 · Other ways in
- h2: **Not a sales conversation?**
- **Grievance redressal** → the legal page, for anyone with a complaint about data or conduct.
- **Privacy** → the Privacy Notice, for a data question.
- These are the two paths `§10a` rule 4 names as the human handoff. Nothing else.

---

## 3. The backend gate — do not fake success

`W-14` (form/lead backend, infra) is **parked**, and `W-13` (notification channel + SLA) is **open**.

That produces one hard rule: **the submit button must never show a success state that isn't backed by a stored record.**

- If a submission store is live: store, then confirm — *"Received. We'll come back to you."*
- If no store is live: the form **fails loudly and honestly** — *"This form isn't connected yet. Email us and we'll pick it up from there."* — with a real address, not a stub.
- **Banned:** a green tick, a spinner that resolves to nothing, or "Thanks, we'll be in touch" written over a dead endpoint.

This is the same discipline as the Kaniyan line: a control that doesn't work cannot be presented as working.

**Founder-blocked, needed before this page can ship live:** the notification channel (an inbox or CRM) and a reply expectation in plain words. Without a channel, every submission is lost.

---

## 4. Treatment

Rice, minimal, scene-free — per `§10b`. This is the one page in the build with **no imagery at all**, deliberately: the reader has already decided to act.

| Block | Treatment |
|---|---|
| 1 | Type only; a hairline rule draws under the h1 |
| 2 | The context card slides in from the intent side, 40px, 320ms — and **re-animates on intent change**, which is a real state change, not a scroll effect. Reverses on scroll-up like everything else |
| 3 | A two-line passage, quiet — no card, no chrome |
| 4 | Two plain links, set as text |

Mono: **never**. There are no numerals on this page that aren't in an input. A numeral in a field is not a display numeral.

---

## 5. Acceptance

Scope: this route's authored copy.

| # | Row | Pass condition |
|---|---|---|
| 1 | Blocks | four blocks, no narrative section added |
| 2 | Intents | all ten journeys selectable; the map in §1 resolves every shipped CTA |
| 3 | Context card | arriving from each shipped CTA yields the correct origin line — test all |
| 4 | Fallback | an unknown or absent parameter shows `talk`, never a blank card |
| 5 | Fields | core fields present for every intent; extras only for their intent |
| 6 | Typing | organisation and role are selections, not free text; company name is the only optional typing field |
| 7 | Budget | no budget field anywhere |
| 8 | SLA | no response time promised; "within 24 hours", "shortly", "promptly" all absent |
| 9 | Submit | success state only when a record is stored; otherwise the honest failure text |
| 10 | Handoff | grievance and privacy links present, pointing at the real legal pages |
| 11 | Imagery | zero images on the route |
| 12 | No-JS | four blocks in SSR; form remains usable or fails honestly — never a dead button |
| 13 | Reduced motion | static |
| 14 | Motion | ≤600ms, reverses |

---

## 6. Where the lists live — and one correction to this package

Arena 2 correctly refused to guess the Contact taxonomies. They are approved and already on disk:

**`02_Functions/.../02_Requirements/contact-and-lead-db-requirements-v1.0.md` §1** — header reads *"v1.1 field taxonomy APPROVED by Founder 2026-12-14"*.

Population required, straight from that document: every taxonomy **ends with "Other (type)"** so it never traps a user. Selection-based over typing. Conditional display — student fields OR professional fields, never both. Every field carries a stated use or it does not enter the form.

**Corrected in this package:** §2's intent extras asked for vehicle/outlet counts, student numbers and a procurement description. The approved table asks for far less — free text for three journeys, a size band for two, a file reference for one, and nothing for three. The build follows the approved table, not this package's earlier prose.

---

## 7. Process correction + blocked state

**Arena 2 has no access to this vault or this repository.** Every work order must be pasted in chat, complete — copy, rows, field lists, all of it. Pointing at a path is not a delivery. This package is the *brain's* record; the chat prompt is the *build's* input, and they must carry the same content.

Two consequences of that rule:

1. `B-09`–`B-12` were issued partly by path. Those prompts are superseded by the inline text pasted in chat this turn, which is authoritative for the build.
2. Arena 2's refusal was correct on both counts: no verifiable store, no verified fallback address. Nothing was built. **Contact is blocked at one row, not at the page.**

### The blocked row

`§5` row 9 says success only over a stored record; otherwise the honest failure plus **a real address**. Neither exists yet:

- **Submission store** — `W-14` parked; last rollout record says deployment was not executed. Unverified.
- **Fallback address** — `info@quintt.co.in` is published, but is **not confirmed as the Founder-approved address for this flow**. Do not use it.

**Therefore the page builds to a pre-launch state:** four blocks, all copy, all ten cards, the full form with validation — and submission blocked with the honest failure text and **no address invented**. That state is **not deployable**. It becomes deployable the moment the Founder supplies a channel and an address.

Never substitute a plausible address. A wrong inbox is worse than an honest "not connected yet".
