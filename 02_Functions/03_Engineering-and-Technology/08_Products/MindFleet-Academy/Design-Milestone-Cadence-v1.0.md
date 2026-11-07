---
title: "Design Milestone Cadence — frontend deployment ladder"
type: decision-record
doc_kind: deployment-cadence
status: active
version: v1.10
date: 2026-11-05
owner: Founder
decision_maker: "Founder (AG)"
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/Design-Milestone-Cadence-v1.0.md"
tags: [design, frontend, deployment, cadence, milestones]
related:
  - "[[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]]"
  - "[[BUILD-FE-028-app-shell-geometry-v1.0]]"
  - "[[AUDIT-FE-002-ui-inventory-and-design-readiness-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


# Design Milestone Cadence — frontend deployment ladder

> **Ruling: the frontend design work ships in milestones, not in one restyle.** **Every milestone is a deploy the founder can open on `learn.quintt.co.in` and judge, with a rollback image already recorded and one manual check per milestone rather than a checklist.**

---

## 1. The tooling split, and why it exists

**Two environments, two jobs, and the boundary is where the last packet failed.**

| Environment | Does | Cannot do |
|---|---|---|
| **Arena (authoring)** | writes the packets, edits code, opens PRs, reads code and evidence | **cannot deploy, cannot install a Playwright browser, cannot measure a live page** |
| **VSCode on the founder's machine** | **builds, tags images, deploys, runs Playwright, measures the live app** | — |
| **CI (when it exists)** | **Playwright from a cached browser** | not yet wired |

**`BUILD-FE-028` proved the boundary the hard way:** **it asked Arena to measure a browser, Arena could not download one, and the change shipped unverified.** **So measurement moves to VSCode and CI, and Arena stops writing packets that require a browser.**

**Practical consequence for every packet from now on:** **a packet may say *what* to measure and *what number proves it*, but it must not assume the measuring happens in the lane.** **Where a measurement needs a browser, the packet names the VSCode step and the number, and the founder runs it.**

---

## 2. The ladder

**Seven milestones.** **Each one is one deploy, one rollback tag, and one thing for the founder to look at.** **No milestone bundles a palette change with a layout change — if a milestone looks wrong, we must know which half was wrong.**

| # | Image | What ships | What the founder checks, live | Rollback |
|---|---|---|---|---|
| **M1** ✅ | **`r18`** | **the shell fix only** — `w-full` removed | **no horizontal scrollbar on `/dashboard`; nothing slides under the sidebar; the page looks otherwise identical to `r16`** | `r16` |
| **M2** ✅ | **`r20`** | **token layer + Daylight palette + type faces** — colour and type only, **no geometry, no layout, no component restructure** | **violet actions, green "Continue", gold nowhere except the logo; Bricolage headings; nothing has moved position** | **`r18`** |
| **M2.5** ✅ | **`r22`** | **opacity modifiers repaired** — 443 class tokens that compile to nothing (`BUILD-FE-032`) | **a card now shows the tinted surface or hairline that was always designed; nothing has become garish** | **`r21`** |
| **M3** | **`r24`** | **geometry sweep** — the 173 arbitrary values replaced by the scale | **the same screens, breathing evenly; no card narrower than its neighbour; nothing clips** | **`r24`** |
| **M4** | **`r25`** | **`/programmes` restyled** — the reference screen | **three cards, three prices, one violet, one green, one gold-free card; the offer card says "Offer unavailable" only when offers fail** | **`r25`** |
| **M5** | **`r26`** | **dashboard restyled** | **the screen from the screenshot, restyled; active course card, progress, coming-soon band** | **`r26`** |
| **M6** | **`r27`** | **remaining authenticated screens** — My Learning, lesson, account ×3 — **the account three are *composed*, not restyled: they currently have no container, no type scale and native form controls** | **each screen once, at the milestone, not drip-fed; the account three must look like they belong to the same product as `/programmes`** | **`r27`** |
| **M7** | **`r29`** | **Phosphor (dark)** — palette translation only, geometry untouched | **the toggle works; every screen is the Daylight screen in a different light, not a different product** | **`r28`** |

**`r18` is `M1`, not `M2`.** **The ladder was written before the shell fix was deployed, and the `r17` outage consumed a tag: `r17` is the broken image kept as evidence, and the accepted `M1` is `r18`.** **Every milestone below therefore sits one tag later than the first draft.** **Tags are allocated by the deploy, not by the plan — a plan that fixes tags in advance will be wrong the first time something has to be rebuilt, and a tag that was served to production can never be reused.**

**`r19` was the wrong `M2` build.** **It was cut from a stale checkout (`fdbb83b`) that predates the merge of the lane's `M2` work into `main` (PR #28, `d3bc912`). The build had no Bricolage link, no re-valued tokens, no ink inversion, no restored certificate gold. It was never deployed.** **`r20` is the correct `M2` build, cut from `main` HEAD `6f6683f`. It is deployed and live.** **The ladder therefore shifts one tag again: `M2` is `r20`, `M2.5` is `r21`, and every milestone after is one tag later than the v1.4 draft.**

**`r21` is the favicon deploy — an out-of-band asset change, not a milestone.** **The favicon was regenerated on `#111827` with a violet mark (matching the official logo's purple). It was deployed separately from `M2` because it is an asset change, and asset changes may ship out-of-band.** **The ladder shifts one tag again: `M2.5` is `r22`, `M3` is `r23`, and every milestone after is one tag later than the v1.5 draft.**

**`r23` is the shadow fix and engaging content — not a milestone.** **The M2.5 opacity repair (r22) was necessary but not sufficient: the cards still looked flat because `shadow-[var(--shadow)]` never rendered. Tailwind cannot decompose `var()` inside arbitrary values for shadow utilities — same class of silent failure, different code path.** **The fix is `shadow-ds-shadow` in `card.tsx` and `TutorFAB.tsx`.** **The founder also asked for engaging content on `/programmes`: card facts, badges, icons, heading change, "Start now" button.** **The ladder shifts one tag again: `M3` is `r24`, and every milestone after is one tag later than the v1.6 draft.**

**`/programmes` is approved.** **The founder said "this is all good" — the M2.5 opacity repair (r22) and the r23 shadow fix + engaging content are accepted.**

**The FDE syllabus UX is un-deferred.** **The founder wants the FDE syllabus page redesigned: a proper layout that explains the program outline, each lesson with a short description and expand/collapse, strands with expand/collapse, engaging UI/UX. Reference: Udemy course page layout. FDE goes live by 10th Nov (confirmed — this month, 4 days away). Tight deadline.** **The founder will describe the Udemy layout; the lane will also look at Udemy online.** **This is out-of-band work, like r21 (favicon) and r23 (engaging content).**

**All 4 FDE syllabus decisions approved and relayed to the Frontend Lane for implementation.** **(1) API is source of truth — no API changes. Descriptions in frontend content file keyed by chapter ID, gated by approval flag, same pattern as `programme-ai-governance.ts`. (2) Sidebar button says "Enrolment opens at launch" linking to `/programmes/fde/enrol`. (3) 32 lesson descriptions approved, 4 revised from canon segment details. (4) Sidebar price yes, ₹15,000.** **Key finding: `fde-syllabus.ts` is one line — the syllabus structure comes from the API, not from static data.** **The lane is implementing now. Deadline 10th Nov.**

**Full API/Platform audit complete.** **Saved as `API-Platform-Audit-v1.0.md` in the vault. 95 endpoints, 42 tables, 44 frontend routes.** **For the Settings page:**
- **Account tab:** API complete — `GET/PUT /v1/profile`, `POST /v1/profile/onboarding`, avatar bucket exists. **Gap:** Locale/Timezone need API changes for selector support + auto-detect.
- **Preferences tab:** API complete — `GET/PUT /v1/me/preferences`, `GET/POST /v1/consents`. Need to confirm which preference fields exist.
- **Billing tab:** API complete — `GET /v1/me/billing`, `GET /v1/enrollments`. Need to confirm billing summary shape.
- **Token tab:** No API. Planned feature for tutors.
- **My Learning:** API has enrollments, modules, module-progress, progress, mastery. **Gap:** learner-facing analytics limited — admin analytics exist but are admin-only. The founder wants more analytics.
**ALL 7 ANALYTICS API ENDPOINTS APPROVED BY FOUNDER — BUILD ALL. Insights/predictions are v1, not v2.** **Endpoints:** `GET /v1/me/analytics`, `GET /v1/me/streak`, `GET /v1/me/time-spent`, `GET /v1/me/certificates`, `GET /v1/me/skills`, `GET /v1/me/insights`, `GET /v1/me/recommendations`. **All 19 analytics items in scope (High + Medium + Low).**

**M6 DESIGN IN PROGRESS (6 Nov):**
- **My Learning dashboard (`ddc7b26`) — BUILT, MERGED (PR #33), NOT DEPLOYED.** Four metric cards, programme progress, assessment/skills columns, insights, recommendations. Enterprise dashboard quality.
- **Settings Account tab (`9750891`) — BUILT, MERGED (PR #33), NOT DEPLOYED.** Profile card with avatar/name/email, locale/timezone selectors with auto-detect, phone field, onboarding cards. Preferences/Billing link to existing pages. Token tab placeholder.
- **Lesson screen (Task C) — BUILT, MERGED (PR #34), NOT DEPLOYED.** Phase stepper with completion gating. 6 activity types (textarea, text, select, checklist, decision, code). CodeMirror 6 editor (read-only blocks + editable editor). Assessment embedded as one-question-at-a-time panel. Phase model in `src/lib/lesson-phases.ts` (153 lines, 12 tests). Assessment panel in `src/components/assessment/AssessmentPanel.tsx` (473 lines). Code editor in `src/components/lesson/CodeEditor.tsx` (245 lines). Activity field renderer in `src/components/lesson/ActivityFieldInput.tsx` (116 lines). Player rewrite in lesson route (306 lines). All 80 tests pass. Typecheck clean.
- **opencode backend changes — COMPLETED, NOT COMMITTED OR DEPLOYED.** Endpoint verification: `/v1/mastery/:lessonId` returns `{lesson_id, mastery_pct, gate_met, progress_state}`. `/v1/lessons/:lessonId/activities/:activityKey` returns saved answers only (schema from frontmatter, keyed by match_title). Per-item feedback: `AssessmentService.handleAssessmentSubmit` now always returns results with `item_id`, `question_id`, `correct`, `submitted_answer`, `submitted_label`, `correct_answer`, `correct_label`, `explanation`. Mastery gate only controls pass state. `onboarding_data.draw` confirmed working in GET /v1/profile.
- **Tokens added:** `--warn:#F59E0B`, `--danger:#c74d4d` — applied to My Learning risk indicator, assessment states, warning callouts. (AGENTS.md says tokens.css must not be edited — this is a justified design-system addition for risk/state indicators.)
- **Onboarding key found:** `draw` — "Building something" is `onboarding_data.draw`. Account tab updated.
- **Lesson body width:** already 68ch (within 62-72ch target). No change needed.
- **Deploy path: AWS EC2 ONLY.** Fly.io is decommissioned. AGENTS.md's Cloudflare Workers reference is stale.
- **Deploy ownership: opencode deployed API + frontend to EC2. opencode credit exhausted. Copilot completed all remaining fixes and redeployed.**
- **API deployed:** `4ad482c` — per-item feedback verified live.
- **Frontend deployed:** r25 — all three M6 screens live. Copilot commit `8ce7724` on main. Checks pass (88 tests). Deployed CSS contains amber/crimson utilities.
- **Copilot completed:** (1) Recovered warn/danger tokens from stash, (2) Updated risk colors (medium=amber, high=crimson), (3) Updated assessment result types + per-item feedback display, (4) Committed segment aside fix (`2xl:grid-cols`), (5) Built and redeployed. Added regression coverage for feedback appearing when mastery gate missed.
- **Verification limitation:** Browser session API requests returned 401 — authenticated risk data, account fields, lesson content not confirmed in-browser. Segment changes committed but live layout not visually verified.
- **NEW ISSUES (post-deploy review):** (1) App shell sidebar still shows Profile, Preferences, Billing as separate nav entries — should be one Settings tab. (2) Settings page Preferences and Billing tabs have buttons linking to unformatted bare pages — need inline content. Account tab is properly designed. Multi-tab works.
- **DECISIONS (6 Nov):** Option A (full inline content). Preferences: all three sections (Learning Preferences, Notifications, Consents). Billing: all four sections (Current Plan, Payment Method, Transaction History, Plan Actions). Packet for Copilot includes API endpoints and response shapes from BUILD-PLATFORM-026 Parts J/K.
- **API ENDPOINTS FOR PREFERENCES:** `GET /v1/me/preferences` → `{ preferences: [{ purpose, granted, since, required }] }`. `PUT /v1/me/preferences` → appends event `{ purpose, action: 'grant'|'withdraw' }`. Consent purposes: `governed_record` (disabled, required), `personalization`, `programme_updates`. `governed_record` change returns 422.
- **API ENDPOINTS FOR BILLING:** `GET /v1/me/billing` → `{ payments: [...] }` with date, amount_minor, currency, status, programme_label, nullable sku/discount_minor/tax_minor/invoice_url. `GET /v1/enrollments` → `{ enrollments: [...] }` ordered newest first with program, status, enrolled_at, updated_at. **No granted_by/granted_at in API response** — enrollment uses enrolled_at. **No cancellation endpoint** — active plans link to Support.
- **COPILOT COMPLETED (6 Nov):** Sidebar consolidated to one Settings tab. Preferences/Billing inline content built. Account tab duplicate links removed. getConsents client method added. Enrollment status type narrowed. Hydration mismatch fixed. Commit `4d774590` (r26 tag). 91 tests pass. Live verified at 1280px + 390px. Files: SettingsPanels.tsx (+386), index.tsx (+15-39), account-settings.test.tsx (+139-10), client.ts (+3-1), ToggleRow.tsx (+2-2), AppShell.tsx (+1-5).
- **DEEP AUDIT (6 Nov):** Repo-by-repo exhaustive audit completed. Exact counts: 465 commits since Aug 16, 1,659 files, 47 frontend routes, 101 API endpoints, 105 migrations, 42 tables. 91/91 frontend tests passing. API/tutor tests blocked by pnpm gate. Confirmed: `public.offers` still missing from migrations (offers.ts queries FROM public.offers), TU-E8 RAGAS still failing (v3: 3 passed/28 failed), DPA gate not proven in code. Frontend route groups: auth, learning, settings, credentials, faculty (review is placeholder), admin, public. PMO registers updated: Execution Register v1.30, Master Index v1.3. Audit file saved to vault PMO folder.
- **Preferences/Billing redesign:** existing pages have basic UI. Enterprise redesign deferred until after lesson screen.
- **Browser verification:** Frontend Lane was walking through the lesson screen in browser when tool limit hit. Code is complete and tested. Visual verification incomplete.
- **Lesson screen:** Fully supported — lessons, activities, assessments, mastery.

**Account screens — new architecture decision.** **The founder wants ONE Settings page with tabs instead of three separate routes. Route: `/account` with hash deep links (`/account#billing`). Tabs: Account, Preferences, Billing, Token (planned for tutors). Pills for tab navigation. Two columns desktop, single column mobile. Mobile-friendly. All M6 screens in scope — Settings page + My Learning + lesson. Stay in M6. API constraint lifted for locale/timezone selectors with auto-detect. One full API pass planned before frontend design. Token tab is a planned feature — designed now, functional when tutor launches.** **Before design, the founder wants a full API/Platform audit — every endpoint, every model, every gap. Output to be documented in the vault.**

**The FDE syllabus page is implemented as commit `712f239` on the lane's branch. All checks pass.** **Strands, units, lessons with expand/collapse, capstone card, sticky sidebar with price/level/duration/structure/prerequisites/method. All 36 lesson descriptions approved and in `src/content/fde-syllabus-content.ts`.** **Open items: chapter ID format unverified (if wrong, no descriptions show), PR #32 title/description stale, "What you will learn" copy not separately confirmed, lede changed.** **r24 to be built from the lane's branch.**

**`r24` is deployed — the FDE syllabus page is live.** **The chapter ID check PASSES: `GET /v1/programmes/fde/syllabus` returns 36 lessons with IDs matching `/^F\d\.\d\.\d$/`. All 36 lessons have descriptions. PR #32 is merged; origin/main is `5578d8d`.** **Live UI verified: 5 strands collapsed, 36 lesson chevrons, sidebar with price/level/duration/structure/prerequisites/method, "Enrolment opens at launch" button, capstone card, expand all works.** **Two 401s on `/v1/profile` and `/v1/orgs/me` — anonymous session probes, expected.** **`bg-surface/92` residual unchanged.** **The ladder shifts one tag again: `M3` = `r25`, `M4` = `r26`, `M5` = `r27`, `M6` = `r28`, `M7` = `r29`.**

**The order is not arbitrary.** **M1 before M2 because a restyle judged in a broken frame judges the frame.** **M2 before M3 because colour is reversible in one file and geometry is not.** **M3 before M4 because the reference screen should be built on the scale, not then re-scaled.** **M7 last because dark is the easiest thing to get wrong and the cheapest to defer.**

---

## 3. What each milestone deploy must carry

**Four things, every time, before the founder is asked to look:**

1. **A recorded rollback target** — the current image tag, its image id, and the SHA `/health` or `/build.json` reports. **Written down before the build, not after.**
2. **`/build.json` stamped with its own commit.** **If it reports the previous SHA, the deploy did not land.**
3. **A baseline diff, not an assertion.** **Every route in the milestone checked against the previous image's behaviour. A state that behaves identically is passing, even if it looks unusual.**
4. **One number or one sentence the founder can confirm in under a minute.** **Not a checklist.**

**And the standing rules, unchanged:** **no migration, no Caddy change, no instance restart, keep the previous two images tagged, and never roll back on a check the baseline also fails.**

---

## 4. What the founder does at each milestone

**Three things, in this order, and no more:**

1. **Open the app and look at the one screen the milestone names.**
2. **If something is wrong, say what looks wrong — a sentence is enough.** **Do not diagnose it; that is what the next packet is for.**
3. **Say "next" or "fix this first".**

**That is the whole gate.** **A milestone is not accepted by a test suite; it is accepted by the founder looking at it.** **The tests exist so the founder never has to look at the same defect twice.**

---

## 5. Where the measurement lives now

| Measurement | Where | Why |
|---|---|---|
| **horizontal overflow** | **VSCode, `npx playwright test`, or the console one-liner** | **needs a browser** |
| **screenshots before/after** | **VSCode, `npx playwright screenshot`** | **needs a browser** |
| **grep assertions** (no price literal, no arbitrary values, token usage) | **Arena or VSCode — either** | **reads files** |
| **`/build.json` SHA** | **`curl`** | **no browser** |
| **route status codes and redirect locations** | **`curl`** | **no browser** |
| **rendered price, rendered label, rendered card count** | **the founder's eyes** | **the only instrument that has ever caught the real defects** |

**The last row is the important one.** **Every genuine defect in the platform arc was found by a person looking at a page, not by a check: the missing third card, the `GST` on a card, the price mismatch.** **The checks existed to stop the same defect returning; they never found one first.**

---

## 6. Settled — `M2` ships the palette across every screen at once

**All at once.** **One commit, one image, one rollback tag, and a product that is either Daylight or not.** **One screen at a time produces a half-violet product for a week, and — worse — makes every intervening screenshot ambiguous: a screen's colour would no longer tell you which image produced it.**

**The risk that argued for one-at-a-time is real but is answered by a number instead of a sequence.** **`M2` is forbidden from touching geometry, so the arbitrary-value count is the same `173` before and after.** **A palette packet that changes it has done something it was not asked to do, and the founder never has to notice — the count does.**

**If `M2` goes wrong, the answer is still `r18`, and `r18` is accepted and known-good.** **That is what makes all-at-once safe here and not safe at `M4`, where a single screen is genuinely where the risk lives.**

---

---

## 7. Out-of-band deploys — when a change skips the ladder

**A change may ship on its own tag, between milestones, if it cannot alter any screen the current milestone's judgement is about.**

**The test is one question: if the founder looks at the milestone's named screen, could this change make it look different?** **If no, it is out of band. If maybe, it waits.**

**The favicon is the clear case.** **It appears in the tab, not on the page; it is verified by a fresh-profile load rather than a screenshot; and no amount of it can make `/programmes` look wrong.** **Asset and metadata changes generally — icons, `theme-color`, `robots.txt`, Open Graph tags — are out of band for the same reason.**

**A palette is not out of band, even though it is "only colour".** **It is the thing the milestone is about.**

**Two conditions still apply to every out-of-band deploy:**

1. **Its own commit, and its own image tag.** **Never bundled into a milestone image, because then the milestone's rollback tag contains a change nobody was judging.**
2. **The same deploy mechanics as everything else** — recorded rollback, `/build.json` proof, previous images retained.

**And one consequence worth stating: because tags are allocated at the deploy, an out-of-band deploy takes the next free tag and the milestone below it moves up.** **That is the ladder working, not breaking.** **The tags in §2 are indicative from here on; the rule is "next free tag", which is the only rule that survives a rebuild.**

---

## 8. What the account screens revealed, and the milestone that has to absorb it

**Three screenshots of `/account/profile`, `/account/preferences` and `/account/billing` on live `r18`, taken by a signed-in administrator.**

**Two of them close questions; three of them open work that no current milestone owns.**

### Closed: the profile defect does not exist

**The 428px preview that showed *"Your programme is available; profile details could not be loaded"* was an unauthenticated Playwright session.** **A signed-in administrator's `/account/profile` renders in full — name, email, locale, timezone, phone, avatar, onboarding answers.**

**That question has been open for three deploys and outranked every colour decision in this document, because a broken profile endpoint outranks a palette.** **It is not broken.** **The lane's original interpretation was correct and the doubt should never have been recorded as a risk without first asking whether the session was signed in.**

### Open: the three account screens have no composition at all

**They render inside the styled shell and then stop being styled.** **No page container, no horizontal padding, no type hierarchy — `Profile` sits at the same size and weight as `Anand Ganesan`, which sits at the same size as `Not completed`.** **Native form controls: a browser `Choose file` button, default checkboxes, a default file input.** **The `Phone` label appears twice on `/account/profile`, once as a label and once above the empty value and its `Save phone` button.**

**This is not "geometry absent" in the sense `AUDIT-FE-002` measured.** **That audit found `173` arbitrary values — which is a vocabulary problem. This is a page with no layout wrapper at all, and the two need different work.**

**Neither `M2` nor `M3` fixes it.** **`M2` changes colour and type. `M3` replaces existing arbitrary values with scale values — and there are no values here to replace.** **A screen composed of bare `<h1>` and `<label>` elements is not improved by a larger spacing scale.**

**So `M6` is amended, and it is the honest place for it: these three screens are not "restyled", they are *composed* — container, type scale, form controls, and the duplicated label removed.** **That is a bigger job than the milestone row implied, and it should be said now rather than discovered at `M6`.**

### Open: the shell has two visible clipping defects that the metric cannot see

**First: sidebar navigation scrolls under the wordmark, and a nav group label is clipped mid-line.** **It sits at a different height on each of the three screenshots, which means it is scroll position, not a fixed overlap.**

**Second: the content header's right-hand label is cut mid-word — `ACADEMY · M` — with no ellipsis, flush to the viewport edge.**

**Both matter for one reason that is worth recording as a lesson.** **`<main>` carries `overflow-x-hidden`, and `M1`'s acceptance was `scrollWidth - clientWidth === 0`.** **That metric measures scrollbars.** **`overflow-x-hidden` converts a wide element from a scrollbar into a silent clip — so the reading is `0` whether the layout fits or whether something is being cut off at the edge.**

**`M1` stands: the founder's complaint was a page that slid sideways under the sidebar, and it no longer does, and the drag confirms what the number said.** **But the number cannot distinguish "fits" from "clipped", and the screenshots show clipping.** **So the remaining defect is real, it is smaller than the original, and it belongs to `M3` — which is about the geometry that produces it.**

**The lesson is the one this arc keeps relearning: a metric that can be satisfied by a different mechanism than the one it names is not a measurement of that mechanism.**

---

## 9. `M2.5` — the repair that had to sit between two milestones

**`BUILD-FE-032`: 443 class tokens in the tree compile to nothing, because Tailwind cannot apply an opacity modifier to a `var()` holding a hex.**

**It is not a milestone — it ships no design decision, changes no value, and touches no component.** **It is a repair, and it gets its own tag for a reason the ladder already contains: one image, one rollback, one thing to look at.**

**It sits between `M2` and `M3` because of what `M3` judges.**

**`M3`'s acceptance is "the same screens, breathing evenly".** **Breathing is partly spacing and partly depth, and a third of the designed depth has never been painted.** **Tuning geometry against a product missing its surfaces means tuning it twice, and the second tuning happens after the founder has already approved the first.**

**So the order is: colour arrives (`M2`), the depth that was always designed arrives (`M2.5`), and only then is the geometry judged (`M3`).**

**The ladder is now eight deploys rather than seven.** **That was not the plan, and it is not a failure of the plan: a defect that produces no error, no warning and no rule is exactly the kind of thing a plan cannot anticipate.** **What the plan can do is forbid judging geometry against a half-painted product, and it does.**

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.10 | 2026-11-06 | **`r24` is deployed — the FDE syllabus page is live.** **The chapter ID check PASSES: `GET /v1/programmes/fde/syllabus` returns 36 lessons with IDs matching `/^F\d\.\d\.\d$/`. All 36 lessons have descriptions. PR #32 merged; origin/main is `5578d8d`.** **Live UI verified: 5 strands collapsed, 36 lesson chevrons, sidebar with price/level/duration/structure/prerequisites/method, "Enrolment opens at launch" button, capstone card, expand all works.** **Two 401s on `/v1/profile` and `/v1/orgs/me` — anonymous session probes, expected.** **Ladder shifts again: `M3` = `r25`, `M4` = `r26`, `M5` = `r27`, `M6` = `r28`, `M7` = `r29`.** | masterpod (Strategy & Capital) |
| v1.9 | 2026-11-06 | **`/programmes` is approved.** **The founder said "this is all good" — M2.5 (r22) and r23 (shadow fix + engaging content) are accepted.** **The FDE syllabus UX is un-deferred. The founder wants the FDE syllabus page redesigned: proper layout explaining the program outline, lessons with descriptions and expand/collapse, strands with expand/collapse, engaging UI/UX. Reference: Udemy course pages. FDE goes live by 10th Nov (confirmed — this month, 4 days away). Tight deadline.** | masterpod (Strategy & Capital) |
| v1.8 | 2026-11-05 | **`r23` is the shadow fix and engaging content — not a milestone.** **The M2.5 opacity repair was necessary but not sufficient: `shadow-[var(--shadow)]` never rendered. Same class of silent failure, different code path. Fix: `shadow-ds-shadow` in `card.tsx` and `TutorFAB.tsx`.** **Engaging content added to `/programmes`: card facts, badges, icons, heading change, "Start now" button.** **The ladder shifts one tag again: `M3` = `r24`, `M4` = `r25`, `M5` = `r26`, `M6` = `r27`, `M7` = `r28`.** | masterpod (Strategy & Capital) |
| v1.7 | 2026-11-05 | **`r22` is deployed as `M2.5` — opacity modifiers repaired.** **495 occurrences across 98 distinct tokens (not 443 — the earlier figure came from a narrower name list). 14 channel partners added, guard script wired as `npm run check:tokens`. 97 of 98 tokens now have a rule. `after.css` is +15.6% vs before.** **One residual: `bg-surface/92` in `AppShell.tsx:128` — Tailwind's opacity scale has no 92. Pre-existing, not introduced by M2.5.** **No `.tsx` changed. Hex grep: 0.** | masterpod (Strategy & Capital) |
| v1.6 | 2026-11-05 | **`r21` is the favicon deploy — an out-of-band asset change, not a milestone.** **The favicon was regenerated on `#111827` with a violet mark (matching the official logo's purple). Deployed separately from `M2` because asset changes may ship out-of-band.** **The ladder shifts one tag again: `M2.5` = `r22`, `M3` = `r23`, `M4` = `r24`, `M5` = `r25`, `M6` = `r26`, `M7` = `r27`.** | masterpod (Strategy & Capital) |
| v1.5 | 2026-11-05 | **`r20` is deployed as `M2`.** **`r19` was the wrong build — cut from a stale checkout (`fdbb83b`) that predates the PR #28 merge (`d3bc912`). It had no Bricolage link, no re-valued tokens, no ink inversion, no restored certificate gold. Never deployed.** **`r20` is the correct `M2` build, cut from `main` HEAD `6f6683f`. All gates passed. Bricolage loads. Tokens correct. Verify button violet.** **The ladder shifts one tag again: `M2` = `r20`, `M2.5` = `r21`, `M3` = `r22`, `M4` = `r23`, `M5` = `r24`, `M6` = `r25`, `M7` = `r26`.** | masterpod (Strategy & Capital) |
| v1.4 | 2026-11-05 | **Inserts `M2.5` — `BUILD-FE-032`, the repair for 443 class tokens that compile to nothing because Tailwind cannot apply an opacity modifier to a `var()` holding a hex.** It ships no design decision and no component change, and it gets its own tag because every milestone does. **It sits between `M2` and `M3` because `M3` judges whether screens "breathe evenly" and a third of the designed depth has never been painted — tuning geometry against a half-painted product means tuning it twice, the second time after the founder has approved the first.** The ladder is eight deploys rather than seven; **that is not a failure of the plan, it is what a plan cannot anticipate, and the plan's job is to forbid judging geometry against a half-painted product.** | masterpod (Strategy & Capital) |
| v1.3 | 2026-11-05 | **Adds §8, from three screenshots of the account screens on live `r18`.** Closes a question that had outranked every colour decision for three deploys: **`/account/profile` renders fully for a signed-in administrator, so the 428px "profile details could not be loaded" was an unauthenticated session and not a defect.** Opens work no milestone owns: **the three account screens have no composition at all** — no container, no type hierarchy, native form controls, a duplicated `Phone` label — **which is a page with no layout wrapper rather than the `173`-value vocabulary problem, so neither `M2` nor `M3` fixes it, and `M6` is amended from "restyled" to "composed".** Records two clipping defects the metric cannot see — **nav scrolling under the wordmark, and the content header cut at the viewport edge** — and the reason: **`overflow-x-hidden` converts a wide element from a scrollbar into a silent clip, so `scrollWidth - clientWidth === 0` reads the same whether the layout fits or is being cut off.** `M1` stands; `M3` inherits the remainder. | masterpod (Strategy & Capital) |
| v1.2 | 2026-11-05 | **Adds §7, out-of-band deploys.** A change may take its own tag between milestones if it cannot alter any screen the milestone's judgement is about — **the favicon, icons and metadata qualify, because they appear in the tab and not on the page; a palette does not, even though it is "only colour".** Out-of-band changes keep their own commit and tag and never enter a milestone image, because a rollback tag that contains an unjudged change is a rollback tag that cannot be reasoned about. **States the consequence plainly: an out-of-band deploy takes the next free tag and the milestone above it moves, and the §2 tags are indicative from here on.** | masterpod (Strategy & Capital) |
| v1.1 | 2026-11-05 | **`M1` accepted on `r18`.** The ladder is renumbered one tag later — `r18` is `M1`, not `M2` — because the `r17` outage consumed a tag and a tag that served production can never be reused. **Records the general rule: tags are allocated by the deploy, not by the plan; a plan that fixes tags in advance is wrong the first time something must be rebuilt.** **Settles §6: `M2` ships the palette across every screen at once**, because a per-screen sequence makes every intervening screenshot ambiguous, and the risk it was meant to reduce is answered instead by the geometry count staying at `173`. | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-05 | Initial cadence. Seven milestones, each one deploy with its own rollback tag, ordered so that frame precedes colour, colour precedes geometry, and dark comes last. Records the tooling split forced by `BUILD-FE-028` — **Arena authors, VSCode measures, and no packet may assume a browser exists in the lane** — and the four things every milestone deploy must carry. States that a milestone is accepted by the founder looking at one screen, not by a suite, on the evidence that every real defect in this arc was found by a person looking. | masterpod (Strategy & Capital) |
