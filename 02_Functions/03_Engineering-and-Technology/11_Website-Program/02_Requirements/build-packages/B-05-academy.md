# B-05 · Academy — `/academy`

**Status:** opened. Sections 1–7 issued as WO-A; sections 8–11 queued as WO-B.
**Source of record:** `website-content-narrative-plan-v1.0.md` **§3a** — eleven sections, APPROVED (Founder 2026-12-14).
**Live copy:** `https://www.quintt.co.in/academy`, fetched this session. Sections marked *live verbatim* are quoted from it and are not to be rewritten.

---

## 0. The page's job

Academy is the **platform and the curriculum** page. It is not the offer.

- Programme structure, stages, tenure, pricing, refunds → `/academy/programme` (§4a).
- Academy describes what the platform is, who it serves, how it teaches, how it is governed — and which curricula it runs.

`§3a` resolved this explicitly: Academy = custom curricula (AG · FDE · FQP, expandable); Campus = institutional, approved school/college syllabi only, no general courses. **Separate products, connected by roadmap only.**

---

## 1. The eleven sections

| # | Section | Status | Asset | Gate |
|---|---|---|---|---|
| 1 | Hero | live verbatim + locked GEO block | lesson screen | C5 chip |
| 2 | For the learner | live verbatim | 3 screenshots | capture |
| 3 | Your tutor | live verbatim | audio sample, no photo | hours verify |
| 4 | **Your AI partners** | NEW — headline approved, intro draft | text cards only | none |
| 5 | For the assessor | live verbatim | escalation queue | faculty view absent |
| 6 | For the institution | live verbatim | administration view | capture |
| 7 | Governed learning | live verbatim | none | none |
| 8 | **Curricula** | NEW — draft | none | FQP listing |
| 9 | Platform vs programme | live verbatim | none | none |
| 10 | **The road ahead** | NEW — draft | none | one strip only |
| 11 | Limit + action | draft limits + live line | none | W-1 |

WO-A = 1–7 (port the platform story). WO-B = 8–11 (the new sections).

---

## 2. What must not be carried over from live

1. **The faculty-view placeholder sentence.** The live page renders: *"Faculty View screenshot not supplied yet. This space will show the real assessor view when it is available."* That is an audit note printed in front of readers — the same defect previously shipped on About's image placeholder. **The slot is omitted entirely until a real capture exists.** Nothing in the page may announce what is missing from the build.
2. **The two Enrol bands.** Live ends with `TAKE THE NEXT STEP / Find out what you can learn.` plus the hero CTA. `§3a` gives the hero two CTAs and closes on section 11 with its own action. One closing action, not two.
3. **The missing secondary CTA.** Live's hero has `Enrol` only. `§3a` adds **For institutions → /contact**.
4. **The carousel as the only route to the screenshots.** Three learner captures sit behind arrows. Under no-JS and reduced motion all three must be reachable; a carousel cannot be the sole access to content.

---

## 3. Copy inventory

### 1 · Hero

- eyebrow: `QUINTUPLE ACADEMY` + **LIVE** chip (`C5`)
- h1 (live): **Learning, assessment and support—in one place.**
- dek (live): **Quintuple Academy brings learners, assessors and institutions into one governed learning experience. From the first lesson to the work that follows it, everyone has a place to take part.**
- GEO definition block (locked §1, verbatim): **Quintuple Academy is the education arm of Quintuple Technology: a governance-first, AI-native learning and qualification platform that helps people develop how they think and act—not just what they know.**
- CTAs: **Enrol** → `/academy/programme` · **For institutions** → `/contact`
- visual: real lesson screen — `media/academy/academy-lesson.png` (live asset)

### 2 · For the learner

- h2 (live): **Know where you are. Know what comes next.**
- lead (live): **Learning is easier to return to when your work has a place.**
- body (live): **In Academy, your programmes, learning, progress and support sit together. Find your way back to a lesson, see your progress and move towards the work you need to complete.**
- body (live): **Your capstone, viva and certificates also have their place in the experience—so the journey does not end when you finish a lesson.**
- assets: `media/academy/learner/my-learning.png` · `assessment-performance.png` · `programme-catalogue.png` — all with their live alt text

### 3 · Your tutor

- h2 (live): **A tutor who teaches the lesson—not just reads it.**
- audio moment (live): `Hear a sample` · `Hi, Raj. Today's lesson is AI in the Real World. You've learned Python.`
- languages (live): **English · தமிழ் · हिन्दी**
- lead (live): **Every learner comes to a lesson differently. Some understand the first explanation. Others need another example, a simpler version or a chance to ask a question.**
- body (live): **Your Academy Voice Tutor helps you work through the lesson and gives you another way to understand when you need it.**
- **Your lesson, taught to you** — **Open a lesson and hear it taught in a conversational voice—with explanations, examples and analogies that help the ideas make sense.** / **Your tutor greets you by name and speaks in your language, so learning feels less like reading through a page and more like being guided through it.**
- **One lesson. Different ways to understand it.** — **If the first explanation doesn't click, choose another.** / **Ask for a different analogy, a simpler explanation or a practical example. You decide what helps you understand and when you're ready to continue.**
- **A question that needs more?** — **For a quick question, your Text Tutor is available whenever you need it.** / **For a more complex question, talk to your Voice Mentor in real time. Work through a difficult idea and hear a spoken explanation.** / **Voice Mentor hours are 4:30 PM to 6:30 PM, Monday to Saturday. Lesson voiceover and text help are available outside those hours.**
- **Your tutor, your language** — **Learn in English, Tamil or Hindi. Choose the language that helps you feel at home with the lesson.**
- tutor is identified as AI — locked rule, stated in section 11

**Gate:** the Voice Mentor hours are a live operational fact. Carried verbatim; marked verify-at-publish. This account cannot confirm staffed hours.

### 4 · Your AI partners (NEW)

- eyebrow: `YOUR AI PARTNERS`
- h2 (approved): **AI-native partners. Different strengths. One purpose.**
- intro (draft): **Four AI identities work inside Academy. Each has a defined role, and defined limits.**
- cards: **NEX** — Clarity in decisions · **LUMI** — Insight in complexity · **ORBI** — Support at every step · **PRIS** — Precision in execution
- pinch (one clause): **The same identities are planned to operate across Campus later.**
- **QUINT does not appear in this section** (row-separation rule). Text cards only this release; portraits return after the K-1 palette re-render.

### 5 · For the assessor

- h2 (live): **Learning deserves someone who can review the work.**
- lead (live): **A learner's progress is more than a completed lesson. Their questions and their work deserve attention from someone who can understand the context and respond.**
- **A place for the human side of learning** — **Quintuple Academy gives assessors a place in the learning experience—not as an afterthought, but as the people who review work and support learners when human attention is needed.**
- **Know what needs your attention** — **The faculty and escalation areas bring the assessor into the flow of learning, so questions and work that need attention have a place to be seen.** / **The Voice Tutor helps learners keep moving. Assessors bring human judgement and support when the learning calls for it.**
- asset: `images/academy/assessor/escalation-queue.png`
- **Faculty view:** omitted. No placeholder sentence.

### 6 · For the institution

- h2 (live): **See the learning operation, not just the lesson.**
- lead (live): **Learning involves more than the person taking a course. Institutions also need a place for the people responsible for supporting and overseeing the experience.**
- **An institutional view of Academy** — **The administration area gives an institution its own view of the Academy experience, alongside the spaces used by learners and assessors.**
- **The right view for the right role** — **People see the parts of Academy relevant to their role. Learners focus on learning, assessors attend to their work, and institutional teams have an administrative view.**
- close (live): **One learning environment, with a place for everyone who helps it work.**
- asset: `images/academy/institution/administration-overview.png` (live alt notes the internal navigation was cropped from the source — carry that description into the alt text)

### 7 · Governed learning

- h2 (live): **Help should have boundaries.**
- lead (live): **A tutor should do more than offer an answer. It should help learners understand what they can rely on—and know when a question needs a different kind of attention.**
- 01 **Grounded in the learning material** — **Academy's tutors work within the teaching material permitted for the programme. Their role is to help learners understand the subject, not to turn every question into an unrestricted answer.**
- 02 **Clear when it cannot help** — **When a question falls outside those boundaries, the tutor should say so rather than pretend to know. A learner can then seek the right support.**
- 03 **People remain part of the experience** — **Human assessors and support have a place in Academy when a question or piece of work needs human attention. Technology supports learning; it does not remove human accountability.**
- close (live): **Helpful guidance. Clear boundaries. People who remain responsible.**

### 8 · Curricula (NEW, WO-B)

- eyebrow `CURRICULA` · h2 (draft): **Custom curriculum, by design.**
- body: **Academy runs its own programmes. Today: AI Governance (AG), Forward Deployed Engineer (FDE), and the Faculty Qualification Programme (FQP) for the people who will teach and assess — by selection. The curriculum is built custom — and Academy can carry as many programmes as the work asks for.**
- CTA: **Explore the programme** → `/academy/programme`

### 9 · Platform vs programme (WO-B)

- h2 (live): **Academy is where the learning happens. The programme is what you study.**
- lead (live): **They belong together, but they answer different questions.**
- ACADEMY: **Quintuple Academy is the learning experience: the place where learners study, receive support and complete their work, and where assessors and institutions take part.**
- PROGRAMME: **The programme is the learning path you choose: what you will study, how the stages fit together, and what it costs to enrol.**
- **Explore the programme to find the path that is right for you.** · CTA **Explore the programme** → `/academy/programme`

### 10 · The road ahead (WO-B)

- h2 (draft): **Today Academy. Tomorrow Campus.**
- one sentence: **Campus — our institution-wide platform for schools and colleges — carries the same governance forward on approved syllabi rather than custom programmes. It is in pilot.**
- link: **Campus → /campus**
- thin rice strip, mono label, quiet by design. The single Campus presence on the page.

### 11 · Limit + action (WO-B)

- h2 (draft): **What this is—and isn't.**
- STAGE — Academy is live and young; cohort outcomes `[W-1 pending]`
- QUALIFICATION (locked §1): **A qualification attests that you demonstrated the programme's defined capabilities. It is not a guarantee of employment.**
- PEOPLE (locked): **Tutors are AI and identified as AI. Human assessors decide assessments.**
- CTAs: **Enrol** → `/academy/programme` · **Institutional cohorts — on request** → `/contact`

---

## 4. Gates carried

| Gate | What it blocks | Resolution |
|---|---|---|
| C5 chip | LIVE badge in the hero | LIVE, publishable |
| Voice Mentor hours | section 3 | verify at publish |
| Faculty view | slot in section 5 | omitted until a real capture exists |
| W-1 cohort outcomes | section 11 STAGE row | row renders without a number |
| FQP listing | section 8 | by selection — stated, not linked to a purchase |
| K-1 portraits | section 4 | text cards only |

---

## 5. Acceptance — WO-A (sections 1–7)

| # | Row | Pass condition |
|---|---|---|
| 1 | Section count | 7, in order: hero → learner → tutor → partners → assessor → institution → governed learning |
| 2 | Placeholder sentence | zero occurrences of "not supplied yet" / "will show" / any build note in rendered text |
| 3 | Faculty view | no empty frame, no caption, no reserved box — the section ends on its own copy |
| 4 | Chips | LIVE chip in the hero, `C5` |
| 5 | CTAs | hero has **two**; no second Enrol band at the end of WO-A |
| 6 | GEO block | present verbatim in the hero, set as a distinct block |
| 7 | QUINT | zero occurrences in section 4 |
| 8 | Partners | four cards, four exact taglines, one pinch clause |
| 9 | Languages | English · தமிழ் · हिन्दी render correctly in the chosen stack |
| 10 | Captures | 5 live assets in place with their live alt text; no stock, no mock |
| 11 | Carousel | all three learner captures reachable without JS |
| 12 | Type roles | per section, reported as N / 3 max, component type listed separately |
| 13 | Motion | seven distinct treatments; every scroll-linked value reverses; nothing above 600ms |
| 14 | Reduced motion + no-JS | static and complete; all seven sections in the SSR HTML |
| 15 | Copy | no string differs from this document |

---

## 6. Decisions — personas and captures (Founder, 2026-12-20)

### 6.1 Section 4 portraits: graded crops, not text-only

`§3a` deferred portraits to the K-1 palette re-render. Four identity images arrived this session (`wireframes/img/personas/persona-1..4.png`, 2:3 full-body studio cutouts). Founder decision: **use them, graded, cropped.**

- **Crop:** 4:5, head and shoulders, exported at 2× (560×700). Cropped at source, not by `object-fit` — a 2:3 full-body in a 4:5 frame puts the face at ~14px when left to `cover`.
- **Grade:** the site's existing grade, unchanged — `saturate(.46) contrast(1.18) brightness(1.06)` plus plum multiply `.12`. No new treatment is invented for this section.
- **Why the grade:** the four arrive in cream, forest green and terracotta. Terracotta appears nowhere in the system. The grade pulls them into the same register as every other image on the site.
- **Alt text states what they are:** "Nex, an AI identity of Quintuple Academy." Never a description of a person, never an implication of staff.
- **Cards:** four equal, rice ground, hairline, name in display, tagline in body beneath. QUINT still absent from this section.

**Open gate:** the mapping of the four files to NEX · LUMI · ORBI · PRIS. Four images were sent in order (cream outfit · green blazer · cream sweater · orange turtleneck) without names. **Not guessed.** Recorded here when supplied; the section does not ship until the mapping is exact — a wrong name on a face is a misattribution, not a layout error.

### 6.2 Platform captures: real now, swapped later

The platform is being rebuilt; its new screenshots will arrive later. Decision: **the six existing live captures ship now** and are replaced when the new ones arrive.

- lesson screen · my-learning · assessment-performance · programme-catalogue · escalation queue · administration overview
- **No placeholder boxes, no "coming soon" captions.** A stale real screen is a real screen; a grey box with an apology is the defect removed from About and from the live Academy page this week.
- The faculty view remains the only absent slot, because no real capture exists for it at all. It is omitted, not reserved.

### 6.3 Standing rule added

**A portrait is not an asset decision, it is a naming decision.** Four images and four names require an explicit mapping from the Founder before build, held in this document. No inference from order, style or gender.

---

## 7. WO-A shipped — `e5a3c44`

Sections 1–7 built and pushed. Sections 8–11 not rendered, by design.

| Row | Result |
|---|---|
| Order | hero → learner → tutor → partners → assessor → institution → governed learning |
| Build notes in text | none |
| Faculty slot | absent, no frame — the live placeholder sentence is gone |
| LIVE chip | present |
| Hero CTAs | two; no closing band |
| GEO block | verbatim |
| QUINT in §4 | zero |
| Partners | four cards + pinch |
| Tamil / Hindi | Noto loaded locally |
| Captures | six |
| No-JS learner strip | all three stacked |
| Motion | seven treatments, longest sequence 550ms |

### 7.1 Correction — my count was wrong

Acceptance row 10 said "five live captures". The asset list named six, and six is correct: lesson screen, my-learning, assessment-performance, programme-catalogue, escalation queue, administration overview. **Arena 2 shipped all six and flagged the conflict instead of silently satisfying the smaller number.** The error was in this document, not in the build.

### 7.2 Note — 3/3 is a ceiling, not a quota

Every section reported 3/3. The rule in `DESIGN.md` §1.3 is a maximum; a section that reads better with two roles should use two. No rework — but future packages must say "N / 3, max" and stop implying three is a target.

### 7.3 Deploy gate — WO-B is not optional

The page currently **ends on section 7 and has no closing action**. The live Academy page ends with a CTA. This branch must not deploy until sections 8–11 land: the limits section is the only thing preventing a page that stops mid-thought.

### 7.4 Still open

- **Persona mapping.** `§6.1` gate holds. Section 4 shipped text-only, which is correct without a mapping. The portrait amendment is written and unused.
- **Voice Mentor hours** (4:30–6:30 PM, Mon–Sat) carried verbatim from live; verify-at-publish stands.

---

## 8. WO-B — `563b284`, and four criteria that were written wrong

### 8.1 What happened

Sections 8–11 built and pushed. Additionally, **the three learner captures in §2 were removed**, reported as "as selected". No instruction in this package removed them. They are to be restored.

The cause is in this document, not in the build: four acceptance rows were written as literal string tests without scope, so a screenshot of a product containing UI numerals read as a copy violation.

### 8.2 The corrected rows

| Row | As written (wrong) | As it must be read |
|---|---|---|
| 3 | "zero prices, durations, module or lesson counts anywhere on /academy" | Zero prices, durations, module or lesson counts in **authored copy**. Pixels inside a product capture are the product — they are not claims, and they are never audited as copy. |
| 4 | "zero word-labels set in mono" | Zero **authored** word-labels in mono. Mono inside a product screenshot is the product's own interface. |
| 5 | "Campus appears once" | Campus occupies exactly one **section** — one strip, one link. The shared header and footer are chrome, not page content, and are not counted. The approved §10 copy contains the word three times and is correct. |
| 6 | "§11 ends the page" | §11's CTA pair is the last **Academy content** element. The shared footer and consent bar follow by design. |

### 8.3 Rule — a criterion must name its scope

**An acceptance row that says "anywhere" is a defect in the package.** Criteria scope to *authored copy* by default; product captures, shared chrome and embedded media are named as exempt, not left to inference. The failure mode is specific: a literal criterion removes real content to satisfy itself, and the removal is invisible in a pass table.

### 8.4 Restore list

- §2: the three learner captures return — `my-learning`, `assessment-performance`, `programme-catalogue` — with their live alt text, the three-up strip, mono indices 01–03, and the no-JS stacked fallback.
- Hero lesson screen and assessor escalation queue: unchanged, retained.
- Everything else from `563b284` stands.

### 8.5 Restored — `902bfbf`

Three learner captures back in §2 with their original alt text, three-up at 1440, stacked in order without JS. Indices 01–03. §8–§11 and the shared chrome untouched.

Rows 3–6 re-checked against authored content and all four now pass under the scoped reading in §8.2.

---

## 9. Academy — closed

Eleven sections, in `§3a` order, with authored copy traceable string by string.

| State | Detail |
|---|---|
| Sections | 11 — hero through limit + action |
| Captures | 6 real, live-sourced — 3 learner restored, plus lesson screen, escalation queue, administration overview |
| Absent by design | faculty view slot (no real capture exists); no build note replaces it |
| Copy changed to fit | none, across both work orders |
| Type roles | 3 / 3 maximum per section, component type listed separately |
| Motion | 11 treatments; reversible; longest timed sequence 560ms |
| No-JS / reduced motion | 11 sections in SSR; static and complete |

**Still open — persona mapping.** §4 remains text-only. The four identity images sit in `wireframes/img/personas/` waiting on the Founder's mapping; the portrait amendment in §6.1 is written and unapplied.

**Carried to publish:** Voice Mentor hours (4:30–6:30 PM, Mon–Sat) are a live operational fact, carried verbatim, unverified by this account.

---

## 10. Programme — gates visible before the package is written

`§4a` is the next page, ten sections. Three gates are already visible and one of them blocks a statistic:

1. **`C39` is unpublishable as written.** It reads *"60% of the Fortune 118 expected to appoint a head of AI governance by end-2026 (Forrester)."* There is no Fortune 118. Either the denominator was transcribed wrongly or the source figure is wrong — either way the row must be corrected at source before it renders. `C36`, `C37`, `C38` are clean and LIVE.
2. **FDE structure facts are not register-backed in this account's view.** `C32` fixes AG at 8 modules · 25 lessons · ≈60 hours · 6 months. The FDE figures in `§4a` — 5 stages · 12 units · 36 lessons · ≈120 hours · 1 year — need a row or a plan citation before they enter a build package.
3. **Pricing is `C15` and `C34` together:** Stage 1 ₹10,000 · full programme ₹17,500 = 30% off ₹25,000 · all ex-GST · FDE bundle-only. Two rows, one offer bar; they must not drift apart on the page.
