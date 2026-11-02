---
title: "Demo Completion Plan — 5 November triage, AI Governance only"
type: plan
status: active
version: v1.1
date: 2026-11-02
owner: Engineering
classification: internal
agent_scope: internal-exclude
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/Demo-Completion-Plan-2026-11-02-v1.0.md"
tags: [plan, demo, triage, event, frontend, tutor, audio, labs]
related:
  - "[[BUILD-AWS-013-event-deploy-v1.0]]"
  - "[[BUILD-FE-011-shell-and-palette-v1.0]]"
  - "[[AI-Governance-Experience-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# Demo Completion Plan — 5 November

**Scope: the AI Governance programme only. FDE curriculum is out of scope and stays out.**

---

## 0 — Two corrections to my own working assumptions

Both were wrong, both came from session memory rather than the live system, and both made this look safer than it is:

| I said | Reality |
|---|---|
| "Fly is dark, the demo URL is broken" | **`learn.quintt.co.in` is serving a working dashboard.** Fly is alive. |
| "`BUILD-FE-011` is zero percent started, the demo shows only what exists" | **The shell, navigation, catalogue, progress and identity are all built.** The product surface is real |

**Consequence of the second one, and it changes the whole argument.** The founders' complaint that the UI is "boring" is not a complaint about a missing shell — the shell is clean, warm and competently typeset. **It is a complaint about what a learner stares at for 25 lessons.** That is a much smaller target than "redesign the frontend", and targeting it correctly is the difference between three days of work and three weeks.

**Consequence of the first one:** the migration is a **choice**, not a rescue. Fly has been "deactivating in three to five days" for several weeks and is still serving. That does not make AWS unnecessary — it means the deadline pressure is commercial (a real buyer event), not existential (a dying host). Which is also why the tutor can stay on Fly for the demo without risk.

---

## 1 — The arithmetic, stated plainly

Three working days remain: **2, 3, 4 November.** The requested list, at realistic agent-relay throughput:

| Item | Realistic effort | Can it land by the 4th? |
|---|---|---|
| Whole-frontend redesign | 3–4 weeks | **no** |
| Design system + card lesson template | 3–5 days | **partially** |
| 3–5 interactive labs | 5–8 days | **2–3 of them, in reduced form** |
| Pyodide sandbox | 3–5 days | **no — and should not** |
| Narrated audio, English | 1–2 days | **yes** |
| Narrated audio, Tamil | 1–2 days **plus a provider decision** | **at risk — see §4** |
| Read-along player | 2–3 days | **yes, in reduced form** |
| 8–10 animated visuals | 3–5 days | **yes, if built as SVG/CSS** |
| Tutor deployment | 1 day **plus R-17** | **yes, via the Fly route — see §5** |

**Everything on the list, as written, is roughly four to five weeks.** That is not pessimism, it is the sum.

**But the demo does not need everything on the list.** It needs to not be boring. Those are different requirements, and the gap between them is where this plan lives.

---

## 2 — Where the "boring" actually comes from

Judged from the screenshot and the lesson corpus:

**The shell is not the problem.** Sidebar, catalogue, progress bar, identity block — all good. A buyer calling it boring while looking at a dashboard of cards is really saying: *the dashboard is nice, so where is the product?*

**A learner spends 95% of their time on one screen: the lesson.** If that screen is a column of prose with a heading, the platform is boring no matter how good the dashboard is. **That is the entire complaint, and it is one surface.**

### The three things that make a lesson feel alive

1. **Motion** — a diagram that draws itself while you read the paragraph it explains. This is the single highest-impact item and among the cheapest: SVG + CSS, no library, no video.
2. **Voice** — the text highlighting as it is read. Instant "this is a real product" signal, and it makes the Tamil story possible.
3. **Interaction** — a decision, made by the learner, with a consequence shown. Not a code sandbox. A judgement.

**Note what is absent from that list: a redesigned navigation, a new palette, a new component library.** The design system is in service of the lesson surface, not an end in itself.

---

## 2a — MEASURED, 3 November: the lesson screen is far more built than this plan assumed

**Read the code before prescribing over it.** The findings, and what they change:

| Found | Consequence |
|---|---|
| Lesson = **segments** (`hook / block / activity / session_close / buffer`) parsed from `##` headings by `src/lib/lesson-segments.ts` | **A card deck would fight the existing model.** Drop the "CONCEPT/DETAIL/DECISION/RECAP card deck" from §6 — it is a second, competing structure for the same thing |
| **`ActivitySegment.tsx` already exists**, driven by JSON schemas with `textarea` / `select` / `text` field types | **A decision simulation is a new activity schema variant, not a new subsystem.** Additive, cheap, reuses auth, persistence, progress and completion |
| Body `max-w-[78ch]`, `leading-[1.8]` | **78ch is too wide** for sustained reading. 62–72ch is the typographic standard. One class change, real effect |
| Paragraph reveal at 400 ms, pacing gate, reading protocol rail, session-state card | **The "not boring" problem is largely already solved.** Do not rebuild the page |
| `LessonMarkdown.tsx` is the single shared renderer | Callouts and citation blocks are **one component in one file**, applied everywhere at once |
| No `lesson N of 25` in the lesson header | Genuine small gap. Cheap to add |
| Activity schemas are JSON, in `frontmatter.segments[]` | The decision labs are **data**, not code, once the variant exists |

**This is the same correction as the memory estimate, one layer up: the plan was describing work that was already done.** The Day 3 scope in §6 is rewritten below accordingly.

**Scope removed: the card deck.** It would replace a segment system that already classifies, paces and gates content — with a second system that does a subset of the same job.

---

## 3 — The cut that saves the project: Pyodide and "labs" are the wrong shape

**Pyodide is a Python interpreter compiled to WebAssembly.** It exists so a learner can write and run code in a browser. That is the correct tool for the **FDE curriculum** — which is explicitly out of scope.

For **AI Governance** there is no code to run. The subject is judgement: *a model drifts, who is accountable; an evaluation shows demographic variance, do you ship; a vendor's model card omits training data, what do you require.* **A Python sandbox is not the right instrument for any of those.**

**Recommendation: cut Pyodide entirely.** It is the most expensive item on the list and the least appropriate to the only programme being demoed. If the FDE curriculum returns, so does this conversation.

### What replaces it: decision simulations

A lab for governance is a **scenario with a fork**:

```
Situation: your model's accuracy drops 4 points after a vendor upstream change.
Choose: (a) roll back  (b) accept and document  (c) escalate to the board
        ↓ each choice shows a consequence, a governance artefact it produces,
          and whether the cited policy supports it
```

**Cost: a JSON scenario file and one component.** No sandbox, no runtime, no security surface. **Two or three of these are achievable by the 4th; three of them across 25 lessons is enough to make the point that the product interrupts you to make you decide.**

**It is also more on-brand than a code box.** A governance platform that asks you to make a call and then shows you the audit trail of your call is demonstrating its own thesis. A code runner demonstrates a different product.

---

## 4 — Tamil narration: a provider decision, not an implementation task

**Amazon Polly does not support Tamil.** Its Indian coverage stops at **Hindi and Indian English** — this is confirmed against current documentation, and several "best Tamil TTS" lists incorrectly include Polly.

So the Tamil requirement forces a provider choice, and it must be made *before* any audio work starts, not during it:

| Provider | Tamil | Notes |
|---|---|---|
| **Amazon Polly** | **no** | out for Tamil; excellent for English (en-IN) |
| **Google Cloud TTS** | yes | strong Tamil; a second cloud account and a second billing relationship |
| **Azure Speech** | yes | strong Tamil; same caveat |
| **ElevenLabs** | partial | best quality, most expensive, Tamil coverage inconsistent |

**Recommendation: ship English narration with Polly en-IN on the 5th, and make Tamil a decision rather than a promise.** A confident Indian-English voice is a legitimate product, not a downgrade — and it is one API, one account, one bill.

**Be explicit with buyers about Tamil** rather than shipping a rushed machine voice that mispronounces governance vocabulary. **A weak Tamil voice reads as "this product was not made for us", which is the exact opposite of the intent.**

**Cost check:** Polly neural is `$16 per million characters`. 25 lessons at roughly 6,000 characters each is **150,000 characters ≈ $2.40**, one time. Tamil via Google would be a similar order. **Neither is a cost problem; the cost is the integration and the provider decision.**

---

## 5 — The tutor: do not migrate it this week

**The tutor is built and live on Fly.** The AWS deadline is about the *application*, not the tutor. And `R-17` — the `BEDROCK_MANTLE_API_KEY` that cannot be extracted from Fly — is a provenance problem with no owner and no shortcut.

**But Fly is demonstrably still running**, so this is available:

```
AWS:   frontend ──────────► api ──────────► Supabase
                 └────────► tutor on Fly (existing endpoint, existing key)
```

**Point `VITE_TUTOR_URL` at the live Fly tutor endpoint.** It moves zero credentials, needs zero Bedrock IAM work, and puts the WOW feature on the demo *today* rather than on the 4th under pressure.

**Sequence it last anyway**, exactly as the Founder proposed — but for a better reason than credential risk: **a cross-cloud call adds latency and a second failure mode, so it goes in after the local journey is proven.** If the tutor is slow or flaky on the day, the demo is still whole.

**After the event:** move litellm into AWS with an **IAM instance role**, which removes the static key entirely and closes `R-17` properly rather than answering it.

---

## 6 — The plan, by day

### 2 November (today, remaining hours)
- **Deploy `api` + `frontend` to AWS exactly as they are now.** No redesign. The purpose is to prove the pipeline, the certificate and the DNS while there is slack to fix them.
- Keep the current Fly deployment running. Do not destroy it — it is the rollback.

### 3 November — the lesson surface, **corrected against the code (v1.1)**

**Additive only. Nothing is rebuilt.**

1. **Callouts + citation block in `LessonMarkdown.tsx`** — `NOTE` / `WARNING` / `GOVERNANCE` variants and a styled source block. **One file, appears in every lesson.**
2. **Reading measure `78ch` → `68ch`.** One class.
3. **Persistent lesson header**: programme name · `lesson N of 25` · estimated minutes.
4. **Decision simulation as a new activity schema variant** — `{ type: "decision", choices: [...] }` rendered by `ActivitySegment`. Reuses the existing auth, persistence and completion path.
5. **Two decision labs wired in.** Selection rule, so this is not a guess: **the two lessons that already have `activity_content`.** The product already decided those are the interactive ones — honour that decision rather than inventing a new one.
6. **3–5 animated SVG visuals** (not 8–10), one per governance concept, CSS keyframes, no library.
7. **Not doing:** the card deck, the page rebuild, a type-scale overhaul. §2a explains why.

**This is the day that answers the "boring" complaint.** If only one day goes well, this is the one.

### 4 November — voice, tutor, rehearsal
- **Polly en-IN narration** for a subset of lessons — **three to five lessons is enough**, not all 25. The demo shows one lesson read aloud.
- **Read-along player**: sentence-level highlight, play/pause, scrub. Reduced form is acceptable; a good highlight on one lesson beats a poor one on 25.
- **Tutor wired in** via the Fly endpoint, tutor flag **on** in the rebuilt frontend.
- **Rebuild and redeploy.** Same pipeline as the 2nd, which is precisely why it was proven on the 2nd.
- **Rehearse twice**, including a reboot.

### 5–6 November — the event
- **Nothing changes after 18:00 on the 4th.**

---

## 7 — What will not be there, said out loud

Better to know now than to discover it on the stand:

- **No whole-app redesign.** The shell stays. The lesson surface changes.
- **No Pyodide, no code sandbox.** Deliberately, and for a stated reason.
- **Three to five narrated lessons, not 25.** One demoed.
- **Tamil narration is a decision, not a feature**, unless a provider is chosen on the 3rd.
- **Two or three decision labs, not five.**
- **No FDE content.**

**This is still a materially more sophisticated product than the one live today**, and it targets the specific complaint rather than a general sense that things could be better.

---

## 8 — The decisions this needs from the Founder

1. **Confirm the lesson surface is the target**, not a whole-app redesign. *(Recommended: yes — the shell is not the problem.)*
2. **Confirm Pyodide and the code-sandbox labs are cut** in favour of decision simulations. *(Recommended: yes.)*
3. **Choose the narration position:** English-only for the 5th, or English plus a Tamil provider decision on the 3rd. *(Recommended: English-only, Tamil stated as roadmap.)*
4. **Confirm the tutor stays on Fly until after the event.** *(Recommended: yes.)*

**No answer is a legitimate answer for 1, 2 and 4** — the recommended default is safe. **Question 3 is the only one that changes what gets built**, and it is needed by the morning of the 3rd.
