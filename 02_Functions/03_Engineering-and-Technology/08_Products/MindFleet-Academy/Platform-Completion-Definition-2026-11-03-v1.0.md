---
title: "Platform Completion — the definition of done for AI Governance"
type: plan
status: active
version: v1.1
date: 2026-11-03
owner: Founder
classification: internal
agent_scope: internal-exclude
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/Platform-Completion-Definition-2026-11-03-v1.0.md"
tags: [plan, completion, definition-of-done, ai-governance, audit]
related:
  - "[[Demo-Completion-Plan-2026-11-02-v1.0]]"
  - "[[BUILD-AWS-013-event-deploy-v1.0]]"
  - "[[AI-Governance-Experience-v1.0]]"
  - "[[academy-platform-completion-tracker]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


# Platform Completion — what "finished" means for AI Governance

**Priority, 3 November: the AI Governance programme must be complete and fully working. Demo polish is secondary.**

That instruction is accepted. This document exists because **"complete to the fullest" has no natural stopping point**, and a programme with no definition of done does not finish — it stops being funded. So the first job is to write the definition down and then measure against it.

---

## 1 — The one constraint that does not move

**The founder event is still on 5–6 November.** A priority change does not cancel a booked event, and the platform is already live and working on AWS.

**So this is not a choice between "demo" and "completion".** The correct sequence is:

1. **Keep Thursday safe.** It is, as of now, genuinely safe — the app is deployed, certified, and has decision labs, visuals and a lesson header. That happened before this priority change.
2. **Stop optimising for the demo.** No more "what will a buyer notice in ten minutes". From here, work is judged by the definition in §3.
3. **Continue after the event.** Completion is a multi-week effort (§6). The event is a checkpoint inside it, not the finish line.

**What changes today:** the *criterion* for accepting work. Not the calendar.

---

## 2 — The measure I do not have, and will not invent

I can describe what the product claims. **I cannot currently tell you which of those claims are real**, because nobody has audited the surface as a whole — every check so far has been narrow: does this route return 200, does this bundle contain this string.

**That audit is the first deliverable**, and it is read-only. Everything after it depends on the answer. Writing a completion plan before measuring would repeat the exact error this session has made nine times: asserting from memory, then building to the assertion.

---

## 3 — Definition of done — the AI Governance programme is complete when all eight hold

Each criterion is **demonstrable by a non-engineer in under five minutes**, on the live URL, without reading a log. If a criterion needs an engineer to interpret it, it is not a completion criterion.

| # | Criterion | What "demonstrable" means |
|---|---|---|
| **1** | **All 25 lessons are authored to the same standard** | Every lesson has body content, an activity, a session closer, and at least one callout or visual. None is a stub. |
| **2** | **A learner can complete the programme end to end** | New account → enrol → 25 lessons → activities submitted → progress reaches 100% → certificate issued. No dead end, no 402, no spinner that never resolves |
| **3** | **Progress and completion are real** | The 20% mastery shown on the dashboard reflects actual work. Completing a lesson changes it. Refreshing does not lose it. |
| **4** | **Assessment produces feedback** | An activity submission returns something meaningful — a verdict, a model answer, or a reviewer note. Not a silent save. |
| **5** | **The governance claim is true on screen** | Every lesson that makes a claim shows its citation. Grounded · Cited · Audited is a fact, not a badge. |
| **6** | **The tutor answers from the corpus, with citations** | Ask a governance question, get an answer grounded in the programme's own material, with sources. Not a mock (§7). |
| **7** | **A college can be onboarded without an engineer** | Create an institution, a cohort, and 20 learner accounts; assign the programme; they can log in. |
| **8** | **Nothing in the navigation is a lie** | Every sidebar item either works or is visibly marked as not-yet. No item leads to an empty page. |

**Criterion 8 is the one most likely to fail today**, and it is the one buyers notice instantly.

---

## 4 — The surface inventory to be audited

The sidebar claims eleven learner surfaces and five administrative ones. **Every one is either real, partial, or a facade, and nobody currently knows which.**

**Learner:** Dashboard · My Learning · Progress · Certificates · Capstone · Viva · Support
**Faculty:** Faculty · Escalation Queue · Review
**Administration:** Platform overview · Students

For each, the audit records exactly one of:

| State | Meaning |
|---|---|
| **REAL** | a learner can use it and something persists |
| **PARTIAL** | it renders and does something, but a step is missing |
| **FACADE** | it renders and does nothing — placeholder content, no persistence |
| **ABSENT** | the route does not exist |

**No estimates, no intuition.** The audit answers by using the product.

---

## 4a — AUDIT RESULT, 3 November: measured, not estimated

**The audit ran. These are counts, not impressions.**

| Measure | Result |
|---|---|
| Lessons | **25** — Tier 1 = **10**, Tier 2 = **15** |
| Have body content | **25 / 25** |
| Have session closer | **25 / 25** |
| Have hook content | **9 / 25** |
| **Have activity content** | **9 / 25** |
| **Empty activity** | **16 lessons — S10 of Tier 1, and *all fifteen* Tier 2 lessons** |
| Lessons with callout markers | 3 (S01–S03), 9 marker lines |

**My §5 estimate said 5 of 25. The real number is 9 — and it does not help.** The distribution is the problem, not the total: **Tier 1 is nine-tenths complete and Tier 2 is not started.** A learner finishing Tier 1 at lesson 10 hits a wall and reads fifteen lessons with no activity at all.

**So the authoring job is 16 lessons, and it is entirely concentrated in the second half of the programme** — which is also the half that carries the frameworks buyers will ask about (NIST, EU AI Act, DPDPA, RBI, IRDAI).

### The finding that matters more than the count

**No activity-submission table exists.** Activity content is authored in nine lessons, and **activity responses are not persisted anywhere.** The `progress` table records completion, not what the learner wrote.

**That is criterion 4 failing outright** — assessment produces no feedback and stores nothing. It is a schema gap, not a UI gap, and it is invisible from the front end because the activity form submits and the lesson advances regardless.

### Navigation audit — 18 unique routes, 19 menu rows

| Classification | Count | Which |
|---|---|---|
| **REAL** | **8** | Dashboard, My Learning, Progress, Certificates, Capstone, Viva, Support, Profile |
| **PARTIAL** | **8** | Escalation Queue, Review-adjacent admin ×5, Preferences, Billing |
| **FACADE** | **2** | Faculty (*"review queue is not yet connected"*), Review (*"not yet available"*) |

**`/faculty/escalation-queue` appears twice** — as *"Escalation Queue"* and *"Support queue"*. One route, two menu entries.

**Six of the eight REAL surfaces are learner-facing and working.** That is a materially better product than this document assumed when it was written an hour ago. **Criterion 8 fails on exactly two rows, and both are honestly labelled as not-yet rather than pretending** — which is the better failure.

**Limitation to record:** admin surfaces were classified as *"PARTIAL / role-gated"* because **no admin demo credential exists**, and the assessor account is stuck at `/onboarding`. Those five are unverified, not verified-working.

---

## 5 — What is already known to be incomplete

Not speculation — these are established by evidence already in this session:

| Gap | Evidence | Criterion it fails |
|---|---|---|
| **Callout markers are in no lesson content** | codify agent: *"No existing DB lesson content uses these markers yet"* | 1, 5 |
| **Tutor disabled** | `VITE_TUTOR_ENABLED=false`; `R-17` key unextractable from Fly | 6 |
| **No narration, no Tamil** | not built; Polly has no Tamil at all | (not in the eight — see §7) |
| **Only 5 of 25 lessons have activity content** | decision labs could only be attached to two lessons that already had `activity_content` | 1, 4 |
| **Certificate issuance unverified** | never exercised end to end | 2 |
| **No institution/cohort onboarding tested** | 10–20 preview users expected but no onboarding flow exercised | 7 |
| **Content provenance** | 25 lessons bound and quoted per migration `0099`, but *authored to a consistent standard* is a different claim | 1 |

**The line that matters: 5 of 25 lessons have activities.** If that is right, **80% of the programme is reading-only** — which fails criterion 1 and 4 for twenty lessons, and no amount of frontend work fixes it, because it is an authoring problem.

---

## 6 — What "to the fullest" actually costs

Stated plainly, because this is the number that decides whether "complete" is a weeks-long commitment or a wish:

- **20 lessons needing activities authored** — each is a judgement scenario with a defensible answer. **This is subject-matter work, not engineering.** It cannot be generated; a governance exercise with an invented answer is worse than none.
- **Audio for 25 lessons** — English only, one API, ~$2.40 in Polly. **A week of integration, not a day.**
- **Tutor in production** — one IAM key, one container, one test call. **Half a day, and it is the cheapest of the four.**
- **Institution/cohort onboarding** — a real flow, currently unexercised. **Days, not hours.**
- **Anything the audit returns as FACADE** — unknown until measured.

**The honest summary: criteria 2, 6 and 7 are days. Criteria 1 and 4 are weeks, and the weeks are authoring, not code.**

**This is the single most important thing in this document.** Engineering velocity is not the constraint on completeness. **Content authoring is.** Adding more engineers does not make twenty governance exercises exist.

---

## 7 — Two things I will keep arguing against

**1. Never enable mock retrieval to make the tutor appear complete.** `R-16`. A confident, uncited answer is the one failure here that damages the product rather than the uptime. **Criterion 6 says "with citations" precisely so that a mock cannot pass it.**

**2. Do not build a Tamil voice that mispronounces the subject matter.** A weak machine voice reads as *"this product was not made for us"* — the opposite of the intent for a Tamil Nadu market. **Better to state it as roadmap than to ship it badly.** If it matters, the provider decision must come before the work, not during it.

---

## 8 — Sequence, and what blocks what

| Order | Work | Blocked by |
|---|---|---|
| **1** | **The audit** (§4) — read-only, one pass | nothing |
| **2** | Content: activities for the remaining lessons | the audit (to know which lessons are stubs) |
| **3** | End-to-end learner journey: enrol → 25 → certificate | the audit |
| **4** | Institution and cohort onboarding | the audit |
| **5** | Tutor, for real, with citations | `R-17` — one IAM key |
| **6** | Narration, English | nothing, but after 1–3 |
| **7** | Tamil | a provider decision |

**Nothing starts at step 2 until step 1 returns.** A completion plan written over an unmeasured surface is the tenth repetition of the same mistake.

---

## 9 — What this document is not

It is not a promise that the programme completes by a date. **No date is set here, deliberately** — the audit sizes the work, and a date chosen before the audit is a guess wearing a calendar.

What it is: **a fixed definition of done, a measurable inventory, and an honest statement that the binding constraint is authored content rather than code.**

That is the difference between "we will make it complete" and "we will know when it is."
