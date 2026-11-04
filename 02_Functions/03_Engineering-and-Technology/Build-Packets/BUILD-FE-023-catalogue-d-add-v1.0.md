---
title: "BUILD-FE-023 — D-ADD: the catalogue and the FDE syllabus, in new files only"
version: v1.0
status: active
date: 2026-11-04
owner: Engineering
agent_scope: internal-exclude
supersedes: none
related:
  - "[[BUILD-CATALOGUE-021-two-programmes-and-pricing-v1.0]]"
  - "[[BUILD-COMMIT-022-commit-and-deploy-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
tags: [build, frontend, catalogue, fde, syllabus, d-add]
---

# BUILD-FE-023 — D-ADD

**RUNS ON: `academy-frontend` only.** **One paste. Commits. Does not deploy.**

---

## Why this and not the whole catalogue

`BUILD-CATALOGUE-021` v1.3 splits Part D at the line where a change can break a closed criterion.

| Slice | Touches | Risk to criteria 3 / 5 | Now |
|---|---|---|---|
| **D-ADD** — this packet | **new files only** | **zero** — imports nothing from the dashboard or the lesson route, adds no lesson row | ✅ |
| **D-MONEY** | existing checkout, pricing and paywall paths | **material** | after `r11` is verified |

**The reason is measured, not cautious:** the frontend `main` carries `902a904` — **pushed and never run.** **Two unverified changes in one image make a failure unattributable**, and the founder's `20% → 24%` test is the instrument that detects exactly that.

---

## What "new files only" means, and it is the packet's whole discipline

**This packet may NOT open, edit, or import from any of these:**

```
src/routes/lesson/$lessonId/index.tsx      ← B.1 renders here; do not touch
src/routes/module/$moduleId/index.tsx      ← A.2's label lives here; do not touch
src/lib/curriculum/instruments.ts          ← B.1's register; read only if needed
anything under src/routes/_authenticated/dashboard
any checkout, payment, coupon, or pricing module
```

**If the implementation appears to require touching one of those, stop and report — the answer is not to touch it.**

---

## The content, and where every number comes from

**Source:** `03_Verticals/09_FDE-Programme/01_Canon` — **36 `canon-chapter` files across 5 strands, `total_minutes` summing to exactly `7200` (120 hours), 1 capstone in `03_Capstone`.**

**Rules for the data file:**

- **36 lessons, 5 strands. Assert both in code and fail the build if either is wrong.**
- **Per-lesson minutes are NOT to be invented.** Use `null` unless the value is supplied. **`120 hours` may be displayed because the vault total is measured; per-lesson minutes may not, because only one lesson was read field-by-field.**
- **Unit titles do not exist in the vault.** Render `Unit F1.1` style — **do not invent names.**
- **The capstone is not lesson 37.** It is listed separately or not at all.
- **`F1.1.1`'s minutes are `200`** — the one value that is measured.

---

## PROMPT — paste this whole block into a chat window that sees `academy-frontend` only

```
You are working in the academy-frontend repository. Your job is to add three new surfaces — a programme catalogue, an FDE syllabus page, and an enrolment screen — using NEW FILES ONLY. You will not modify any existing route, component, hook, or payment module, and you will not deploy anything.

Why the constraint: this repository's main branch already carries work that has never been run in production. Adding changes that touch the lesson route, the dashboard, or the checkout would make a later failure impossible to attribute. If you believe one of those files must change, STOP and tell me instead of changing it.

STEP 1. Print the current branch, the last three commits, and the full output of: git status --short
Then print the route tree (the files under src/routes, at least two levels) and the contents of the pricing or programme configuration module, so you can see the palette, layout primitives and existing copy conventions. Do not modify them.

STEP 2. Create exactly one new data module: src/lib/curriculum/fde-syllabus.ts
It must export a typed constant with this exact content — five strands, thirty-six lessons, in this order:

F1 "Foundations and Core Engineering"  (Unit F1.1, Unit F1.2)
  F1.1.1 Python as an Integration Language   minutes 200
  F1.1.2 TypeScript and JSON Contracts
  F1.1.3 Git, Tests and Repeatability
  F1.2.1 HTTP Service Basics
  F1.2.2 Async and Production Hygiene
  F1.2.3 Model Internals and Selection
F2 "Applied AI and Agentic Systems"  (Unit F2.1, Unit F2.2, Unit F2.3)
  F2.1.1 Specifying the Task
  F2.1.2 Examples and Context
  F2.1.3 Structured Outputs and Rationale
  F2.2.1 Ingestion and Chunking
  F2.2.2 Embeddings and Retrieval
  F2.2.3 Grounded Generation and Citations
  F2.3.1 Retrieval Quality and Reranking
  F2.3.2 Tools, Loops and Control
  F2.3.3 ReAct, Multi-Agent Patterns and MCP
F3 "Enterprise Integration and Architecture"  (Unit F3.1, Unit F3.2)
  F3.1.1 Integration Patterns
  F3.1.2 Reliability and Contracts
  F3.1.3 Identity and Authorization
  F3.2.1 Boundaries and Deployment Shape
  F3.2.2 Cloud Landing Zones and Containers
  F3.2.3 Infrastructure as Code and Resilience
F4 "Evaluation, Safety and Observability"  (Unit F4.1, Unit F4.2)
  F4.1.1 Evaluation Starts with Intended Use
  F4.1.2 RAG and Agent Evaluation
  F4.1.3 Security, Privacy and Compliance
  F4.2.1 Logs, Metrics and Traces
  F4.2.2 Continuous Delivery and Release Gates
  F4.2.3 Incident Response
F5 "Consulting and Customer Delivery"  (Unit F5.1, Unit F5.2, Unit F5.3)
  F5.1.1 Interview for Workflow Evidence
  F5.1.2 Process Mapping and Opportunity Framing
  F5.1.3 Success Criteria and Scope
  F5.2.1 Audience-Specific Communication
  F5.2.2 Scope, Objections and Change Control
  F5.2.3 Value Realization
  F5.3.1 Validating the Integrated System
  F5.3.2 Demonstration and Executive Narrative
  F5.3.3 Handover and Retrospective

Rules for that file:
- The type must expose, per lesson: chapterId, title, and minutes (nullable).
- Minutes must be null for every lesson except F1.1.1, which is 200. Do NOT invent a per-lesson minute count.
- Programme-level totals are also exported: lessonCount 36, strandCount 5, totalMinutes 7200.
- Add a runtime assertion at module load: strands.length must be 5 and the lesson count must be 36. If either is wrong, throw with a clear message.

STEP 3. Create the programme catalogue data: src/lib/curriculum/programmes.ts
Two programmes and one bundle, with these exact figures. Do not add a fourth. Do not change a number.

  ai_governance        "AI Governance"              list price 1000000 minor units   (Rs 10,000)   GST 18%   status live
  fde                  "Forward Deployed Engineer"  list price 1500000 minor units   (Rs 15,000)   GST 18%   status locked
  bundle               "Both programmes"            list price 1500000 minor units   (Rs 15,000)   GST 18%   status locked
                       bundle note, verbatim: "AI Governance included free at the FDE price"

Each entry carries: slug, label, listMinor, gstRate, status, and a one-sentence description you write in plain English. Prices in code are MINOR UNITS; render them divided by 100 with Indian digit grouping.
Also export the stacking rule as a display string, verbatim:
"Programme discounts apply to single-programme purchases and do not stack with the bundle."

STEP 4. Create the catalogue page: src/routes/programmes/index.tsx
Three cards, one per SKU, in that order. Each card shows: label, price formatted as "Rs 10,000 + GST (Rs 1,800)" style, and exactly one primary action:
- AI Governance  -> "Start now"            (link to the existing enrolment or pricing entry point; find it, do not invent it)
- FDE            -> "View syllabus"       (link to /programmes/fde)
- Both           -> "Enquire"             (link to the FDE enrolment screen with a note that enrolment opens at launch)
Below the cards, in smaller type: the stacking rule string from STEP 3.
Also show: "2 free lessons in AI Governance. FDE opens for enrolment at launch."

STEP 5. Create the FDE syllabus page: src/routes/programmes/fde/index.tsx
Header: "Forward Deployed Engineer", then "36 lessons - 5 strands - 120 hours - 1 capstone".
Then the five strands, each with its six (or nine) lessons listed as chapterId + title. Group by unit label ("Unit F2.2") derived from the chapterId prefix — do NOT invent unit names.
Every lesson row is a link to /programmes/fde/enrol (the same destination for all of them). No lesson body is fetched, rendered, or linked anywhere.
The capstone appears once as a separate line: "Capstone - applied engagement, assessed on delivery", not as lesson 37.

STEP 6. Create the enrolment screen: src/routes/programmes/fde/enrol.tsx
This is where a lesson click lands, so it must answer five questions in this order, on one screen, above the fold:
1. What FDE is — one sentence, plain English, no jargon.
2. What it costs — "Rs 15,000 + GST (Rs 2,700)".
3. When it opens — "Enrolment opens at launch" and nothing more specific. Do NOT print a date.
4. What they get on day one — "Strand 1: Foundations and Core Engineering - six lessons", then list those six by title.
5. One action: a single "Register interest" button.
The button must NOT create a payment, call Razorpay, or create a new table. If there is an existing interest or support channel in this codebase, wire it to that; if there is not, make the button open a mailto: link to the address already used in the footer or support page and say so in a code comment.
Add one line of small print: "No payment is taken today. Enrolment and payment open at launch."

STEP 7. Wire the entry point. Find where the existing programme or pricing navigation is defined and add a "Programmes" entry that resolves to /programmes. If the navigation is generated from a config array, add one element to that array. If it requires editing more than a single config file, STOP and report — do not refactor navigation.

STEP 8. Verify, and print all four outputs:
(a) npx tsc --noEmit   — must exit 0
(b) npm run build      — must exit 0
(c) the FDE syllabus module's assertions passing, by importing it in a one-line node script and printing lessonCount and strandCount
(d) a search proving you touched nothing forbidden:
    git status --short
    and git diff --stat on the branch since its parent
The diff must contain ONLY: the four new files from steps 2, 3, 4, 5, 6, plus the single navigation config line from step 7. If any file under src/routes/lesson, src/routes/module, the dashboard, or any checkout/payment/coupon module appears in the diff, STOP and report.

STEP 9. Commit with this message:
"programmes: add the catalogue, the FDE syllabus, and the enrolment screen

Three new surfaces in new files only, so nothing that has already shipped and
not yet been verified can be affected: the dashboard's completion figure, the
lesson route's sources block, and the paywall are untouched.

FDE is listed at Rs 15,000 + GST and is not sellable: every lesson click lands
on an enrolment screen that takes no payment and quotes no launch date. The
syllabus is static data - 36 lessons, 5 strands, 7200 minutes - and adds no
lesson row, so the platform's lesson count stays at 25."

STEP 10. Push: git push origin HEAD
If the push is rejected because the remote has advanced, STOP and report. Do not force, do not rebase without telling me.

STEP 11. Print this bundle:
(a) branch, commit sha, push confirmation
(b) tsc exit code, build exit code, and the assertion output
(c) the full git diff --stat for the commit
(d) the exact rendered text of the three cards from the catalogue data, as strings
(e) confirmation that no payment code, no lesson route, and no dashboard file was modified

Rules: no new dependency. No emoji. No "up to 40%" and no discount code anywhere in the copy. Do not print any launch date. Do not create a waitlist table or a new API call. Do not deploy. If a step fails, stop and report; do not fix forward.
```

---

## After this packet

**The commit lands and stays un-deployed.** It reaches a learner only in the image that also carries `A.2` and `B.1` — **after the founder's six-step test has passed on the smaller image** (`BUILD-COMMIT-022` Prompt 4).

**Then, in this order:**

| # | Step | Gate |
|---|---|---|
| 1 | `r11` — `A.2` + `B.1` only; founder's six-step test | **SSH** |
| 2 | api redeploy from `HEAD`; `422` count | **SSH** |
| 3 | `r12` — `r11` + `D-ADD`; catalogue and syllabus visible | **1 and 2 passing** |
| 4 | `D-MONEY` — pricing rules, GST display, bundle CTA, `402` consumer | **3** |
| 5 | `0105` mastery backfill | **2, and "go backfill"** |
| 6 | strip migration in production | **a decision, not a dependency** |

**The single thing this packet cannot do is prove itself.** No deploy means no screenshot — and `D-ADD`'s acceptance is a person reading the FDE card and stating the price correctly. **That check moves to step 3, and it is the reason the split exists: it must happen on an image that cannot be blamed for anything else.**
