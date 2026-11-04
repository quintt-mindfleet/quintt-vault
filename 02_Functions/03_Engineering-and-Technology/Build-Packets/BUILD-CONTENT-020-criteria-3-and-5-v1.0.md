---
title: "BUILD-CONTENT-020 — Closing criteria 3 and 5"
version: v1.0
status: active
date: 2026-11-04
owner: Engineering
agent_scope: internal-exclude
supersedes: none
related:
  - "[[Platform-Completion-Definition-2026-11-03-v1.0]]"
  - "[[Citation-Coverage-Register-2026-11-04-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
tags: [build, content, criteria, progress, citations]
---

# BUILD-CONTENT-020 — Criteria 3 and 5

**RUNS ON: mac, VS Code terminal, opencode agent** (Part A verification) · **lane, `academy-frontend` / `academy-platform`** (Part A fixes, Part B).

**Both criteria are measured below before any work is specified. Nothing in this packet is an estimate.**

---

## PART A — Criterion 3: "Progress and completion are real"

> *"The 20% mastery shown on the dashboard reflects actual work. Completing a lesson changes it. Refreshing does not lose it."*

### A.1 — What is already true, measured

| Claim | Evidence | Verdict |
|---|---|---|
| The dashboard shows a real ratio | `5 completed / 25 lessons = 20%`; dashboard reads **"5 of 25 lessons · 20% mastery"** | ✅ arithmetic is honest |
| Completing a lesson changes it | `WS-T1-S02` row `updated_at 2026-11-04 11:31:36` — moved on the day the founder completed it | ✅ |
| Refreshing does not lose it | Rows persist in `public.progress` across a cold sign-out → sign-in on a new session | ✅ |
| It survives a new device | The founder signed in fresh this morning on `r10` and saw 5 of 25 and the pre-filled activity answers | ✅ |

**Criterion 3 is substantially met.** **Three defects keep it from being clean, and none of them is a blocker.**

### A.2 — Defect 3-1: the label says "mastery" and the number is completion

- Dashboard: **"20% mastery"** = `5 completed / 25` = **20 %**.
- Actual mastery: `avg(progress.mastery_pct)` over the same five rows = `(0.20 + 0.30 + 0 + 0 + 0) / 5` = **10 %**.
- `module_progress` for the founder's two modules = **0.05** and **0.00**.

**Two different quantities share one word on screen.** **Fix: rename the dashboard figure to "20% complete", or compute it from `module_progress.mastery_pct` and show the real 5 %.** **The first is one string; the second is a data-model decision.** **Ruling: rename now, and treat "mastery" as a term the platform only uses once `mastery_pct` carries real signal (defect 3-3).**

### A.3 — Defect 3-2: the 20 % rests on legacy rows the system flags as unverified

The founder's five completed rows:

| Lesson | Completed | `mastery_pct` | `completion_source` |
|---|---|---|---|
| `WS-T1-S02` | **2026-11-04** | 0.20 | `legacy_unverified` |
| `WS-T1-S01` | 2026-10-22 | 0.30 | `legacy_unverified` |
| `WS-T1-S04` | 2026-08-20 | 0.00 | `legacy_unverified` |
| `WS-T2-S01` | 2026-08-20 | 0.00 | `legacy_unverified` |
| `WS-T1-S03` | 2026-08-19 | 0.00 | `legacy_unverified` |

**Three of the five are August rows.** **`completion_source` exists to distinguish `server` / `client_attested` / `legacy_unverified` / `admin_override`, and every one of the founder's rows is `legacy_unverified` — including the one completed today.**

**That is the finding. Not the 20 % — the source flag.** **A completion made on `r10` today should be written as `server` or `client_attested`. It was not.** **So either the write path does not set `completion_source`, or it is defaulting.** **This is the same class as the `422`: the lesson-view PATCH is not completing cleanly, and the assessment-submit path writes progress without stamping provenance.**

**Fix:**
1. Every write to `progress` must set `completion_source` explicitly. **No path may leave it null or `legacy_unverified` by omission.**
2. The dashboard should show, at minimum internally, **how much of the displayed progress is verified** — `3 of 5 completions unverified` is a fact an operator needs and a learner need not see.

### A.4 — Defect 3-3: the mastery gate can never open, which blocks criterion 2

```
module_progress: 23 rows · gate_met true: 2 · max mastery: 1.00 · avg mastery: 0.11
gate rule: avg(progress.mastery_pct) >= 0.95
```

**`mastery_pct` defaults to `0` and is written as `0` almost everywhere.** **A gate at `>= 0.95` on a column that is nearly always `0` is a gate that never opens.** **The founder's modules sit at `0.05` and `0.00`.**

**So criterion 2 — end-to-end certificate — is not blocked by certificate code. It is blocked by a mastery value that nothing computes.**

**Fix, and it needs a founder ruling:** either
- **(a) `mastery_pct` is computed** from assessment results (`correct items / total items` per lesson) on every submit, and the gate becomes real; **or**
- **(b) the gate is redefined** on completion (`all lessons in module completed`) and `mastery_pct` becomes an advisory score.

**Until one is chosen, every certificate path is dead regardless of UI work.**

### A.5 — The acceptance test (founder, 2 minutes, no log)

1. Note the dashboard: **"5 of 25 lessons · 20%"**.
2. Complete **one new lesson** end to end.
3. Reload the dashboard → **"6 of 25 · 24%"**.
4. **Sign out, sign in, reload** → still **6 of 25**.

**All four steps pass ⇒ criterion 3 is demonstrable and closed.** **Step 3 failing ⇒ the `422` is still blocking the lesson-view write, and the assessment path is the only thing moving the number.**

### A.6 — The one command that proves the `422` fix landed in `r10`

```
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 \
  'docker logs docker-api-1 --since 3h 2>&1 | grep -i "progress" | tail -15'
```

**No `422` ⇒ fixed. `422` present ⇒ `bb77b79`'s pre-read is not sufficient, and A.3's provenance defect is the same root.**

---

## PART B — Criterion 5: "The governance claim is true on screen"

> *"Every lesson that makes a claim shows its citation. Grounded · Cited · Audited is a fact, not a badge."*

**Measured:** **25/25 lessons name external instruments · 2/25 carry a URL · 5/25 cite by article or section · 25/25 carry internal vault paths · 0/25 satisfy the criterion.** Full evidence in `[[Citation-Coverage-Register-2026-11-04-v1.0]]`.

### B.1 — Job A: the instrument register (9 URLs, cited everywhere)

**Define the authoritative source for each instrument once, in a single data structure, and render it wherever the lesson names that instrument.** **Exactly one instrument currently has a resolvable citation anywhere in the corpus (NIST, via DOI).**

| Instrument | Lessons naming it | Authoritative source to cite | Status |
|---|---|---|---|
| **NIST AI RMF** | 17 | `https://doi.org/10.6028/NIST.AI.100-1` | ✅ already cited in `WS-T2-S06` |
| **OWASP Top 10 for LLM** | 11 | `https://genai.owasp.org` | ✅ already cited in `WS-T2-S05` |
| **DPDPA 2023** | 22 | **The Digital Personal Data Protection Act, 2023** — MeitY, Government of India (the Act as published in the Gazette) | ❌ cited by section only |
| **EU AI Act** | 21 | **Regulation (EU) 2024/1689** — EUR-Lex | ❌ cited by article only |
| **ISO/IEC 42001** | 22 | **ISO/IEC 42001:2023** — Information technology, AI management system | ❌ not linked |
| **RBI Master Direction on IT** | 18 | **RBI Master Direction on Information Technology Governance, Risk, Controls and Assurance Practices** | ❌ 0 numbered refs in `WS-T2-S12` |
| **IRDAI Info & Cyber Security Guidelines** | 15 | **IRDAI Information and Cyber Security Guidelines, 2023** | ❌ 4 refs, no link |
| **GDPR** | 6 | **Regulation (EU) 2016/679** — EUR-Lex | ❌ not linked |
| **FDA SaMD** | 2 | **FDA Software as a Medical Device (SaMD) guidance** | ❌ not linked |

**The content lane must resolve the four marked "to confirm" to official publisher URLs before writing them.** **Do not invent a URL.** **A wrong link is worse than a numbered reference.**

### B.2 — Job B: stop rendering internal vault paths to learners

**Twenty-five lessons carry between one and six lines of the form:**

```
> **Source canon:** `04_Canon-Layer-C/Priority-1-Frameworks/G1_..._Canon.md`
> **Source delivery guide:** `06_Delivery-Toolkit/Tier1/WS-T1-S02_...md`
```

**These are internal structure and Hybrid IP, rendered on a commercial learner surface.**

**Fix, in order of preference:**
1. **Strip them from `learner_content`** and keep them in `content` for internal use. **No lesson loses its provenance; the learner stops seeing file paths.**
2. If they must remain, render them as **"Canon: T2.G1 §3"** — a document identifier, not a file path. **`WS-T2-S01` already has one line in that form.**

**Rule: a learner-visible surface may name a canon document, never a repository path.**

### B.3 — Job C is out of scope, and that is a ruling

**Per-sentence footnoting is a publishing standard.** **Criterion 5's own test is "demonstrable by a non-engineer in under five minutes".** **A lesson-level source block satisfies that; a footnote apparatus does not improve on it.** **Job C is recorded as a post-event standard, not a completion blocker.**

### B.4 — The badge decision, which cannot be deferred

**`Grounded · Cited · Audited` renders today. The corpus supports it in two lessons of twenty-five.**

**Two honest resolutions:**
1. **Ship B.1 and B.2** → the badge becomes true at the level the definition asks for.
2. **Scope the badge** → `Grounded · Audited` until citations land, or render `· Cited` only on lessons that carry one. **A UI change, and the next planned workstream is UI.**

**Ruling: do 1 if the content lane can land B.1 and B.2 before the next release; do 2 otherwise. Leaving the badge unchanged while neither is done is the one option that is not available** — it is the exact failure the criterion was written to prevent.

---

## PART C — Acceptance

| Criterion | Pass condition | Who |
|---|---|---|
| **3** | Dashboard moves 20 % → 24 % on completing a lesson, and holds across sign-out/sign-in | **Founder, 2 min** |
| **3** | No `422` on `PATCH /v1/progress` in the last 3 h of logs | lane |
| **3** | `completion_source` is never null or `legacy_unverified` for a write made on `r10` | lane |
| **5** | Every lesson naming an instrument renders its authoritative source, with a resolvable link | lane |
| **5** | No learner-visible surface contains a vault repository path (`04_Canon-`, `06_Delivery-`, `Tier2/WS-`) | lane |
| **5** | The badge matches what the corpus delivers — either by earning it or by scoping it | lane + founder |

**Criterion 3 closes today.** **Criterion 5 closes when B.1 and B.2 land, or when the badge is scoped — and the second is a decision, not a build.**

---

## PART D — Hard constraints

- **Do not edit `lessons.content` and `learner_content` in the same statement.** `learner_content` is the learner surface; `content` is the source. **Job B changes `learner_content` only.**
- **Do not invent an authoritative URL.** If the official page cannot be confirmed, cite by document title and number and omit the link.
- **Do not touch `mastery_pct` or the gate until A.4's ruling is made.** A wrong gate silently invalidates every certificate.
- **Do not deploy a frontend image without all four build args** (`BUILD-FE-019` §4). `r7`, `r8`, `r9` must never be deployed.
- **Every content change is production data.** Record the row count before and after, and the affected lesson ids.
