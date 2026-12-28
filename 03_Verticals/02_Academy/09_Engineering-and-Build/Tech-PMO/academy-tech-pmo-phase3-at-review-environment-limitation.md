---
title: "Academy Tech PMO — Phase 3 AT review environment limitation"
type: vertical-kb
status: open
version: v0.6
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-fqp-f05-f08-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, accessibility, assistive-technology]
---

# AT review — environment limitation and next action

## Evidence attribution

This note records the AT review report supplied in chat. Arena 1 has not independently rerun the platform probes. The report says the Academy repository was at `bf4517edff45b939c96b48f6a932e16b246ada2d` (`bf4517e`) and the Vault reviewed was at `868354a`.

## Reported environment and outcome

No real assistive-technology review was possible in the sandbox: no screen reader, AT-SPI/dbus session, or graphical display was available; browser speech synthesis exposed zero voices. **Zero screen-reader checks were completed; no AT pass is claimed.** The report used Playwright-driven headless Chromium 158.0.8127.0 on Debian 12 for supplemental browser-only observations on the repository-backed development preview and fixture preview. CDP AX-tree, DOM, and browser focus results are not AT evidence.

The report says the browser-only route checks covered sign-in, home, programme chooser/learning path, lesson routes (including revised FDE FQP), practice routes (including revised FQP tasks), scenario chooser, and unavailable-lesson error. It reports no keyboard trap in the sampled 10-Tab walks, but no browse-mode/rotor, announcement, form-mode, live-region, or screen-reader focus behavior was tested.

## Browser-only observations requiring later AT adjudication

These are not asserted as WCAG failures or confirmed AT defects:

1. Lesson activation from the learning path focused the step H2, not the page H1; computed outline was none. Announcement is unknown.
2. The AG-FQP learning path exposes repeated “Start lesson” and “Start practice” link names without programmatic row context in the link name. Contextual reading may mitigate; links-list behavior is untested.
3. Four AG-FQP practice textareas share the same visible/accessible label “YOUR REFLECTION”; surrounding H2s may provide context, but screen-reader form navigation is untested.
4. A fixture-only development pacing control appears in the preview tab sequence; source says it is gated by fixture pacing mode and is not a production learner control.

No defect should be declared from these observations alone. Arena 1 technical decision: preserve them as targeted AT verification checkpoints; do not dispatch edits absent confirmed defect evidence. If a live AT session confirms an issue, return the exact route, element, AT/browser versions, expected/observed behavior, and reproducible steps for a narrowly authorized fix.

## Next evidence gate

A real session requires a graphical OS, native accessibility bridge, and screen reader. The reported viable combinations are macOS/Safari/VoiceOver, Windows/Firefox or Chrome/NVDA, or Windows/Chrome/JAWS. Use the self-contained route/procedure matrix below. Capture exact versions, keystrokes, announcements/focus, and reproducible failures. If none is available, record the limitation; do not repeat DOM/jsdom/CDP checks as a substitute.

### Minimum route/procedure matrix

| # | Route | Procedure and evidence to capture |
|---:|---|---|
| 1 | `#/sign-in` | Navigate by keyboard; test skip link, email/password controls, submit/account/help links, Tab order, and focus destination after activating skip. Record field names, instructions/errors, and focus. |
| 2 | `#/` | Navigate headings/landmarks and persona controls; record heading hierarchy, control names/states, and keyboard operation. |
| 3 | `#/lumi/programmes` | Navigate programme chooser; record heading, breadcrumb/navigation, programme link names, and keyboard activation. |
| 4 | `#/lumi/programmes/ag-fqp/learning` | Tab through learning path; record repeated “Start lesson”/“Start practice” names and any programmatic/contextual distinction; activate lesson and practice links by keyboard and record route-change announcement/focus. |
| 5 | `#/lumi/lessons/ag-fqp-m03-l01` | Enter from learning path; record route-change announcement, H1/H2 focus target and focus visibility; navigate lesson steps, controls, task text, and disabled audio state. |
| 6 | `#/lumi/lessons/fde-fqp-m02-l02` | Repeat lesson route-change, heading/focus, controls and task-content checks on revised FDE FQP content. |
| 7 | `#/lumi/practice/scenarios/ag-fqp-m04-l02-practice/practice` | Navigate all four reflection fields and surrounding section context; read ordered task list; enter text and record `role=status` saved announcement. |
| 8 | `#/lumi/practice/scenarios/ag-fqp-integrated-application/practice` | Navigate revised integrated FQP practice; record headings, task order, field names/context, and interaction announcements. |
| 9 | `#/lumi/practice/scenarios` | Navigate scenario cards; record heading hierarchy, detail/select control names and states, and keyboard activation. |
| 10 | `#/lumi/lessons/not-a-real-lesson` | Load unavailable lesson; record `role=alert` announcement, Retry control name/activation, focus, and return path. |

For every row record: OS/build, browser/version, screen-reader/version, route, exact keystrokes, spoken announcement or silence, focus location/visibility, expected versus observed behavior, and reproducible steps for any confirmed defect. Use a locally served repository-backed development preview, not the public preview hostname. Distinguish API-backed content from fixture mode. A confirmed issue returns to Arena 1 with exact route and stable element ID/selector; do not edit under this read-only review.

### Mobile tutor drawer addendum (O3; unexecuted)

Arena 2 reports a companion protocol addendum at Academy commit `120cc23`; Arena 1 incorporates its scope here so the canonical Vault procedure remains self-contained. The source addendum is unexecuted: all result rows remain `not-run`, with no evidence references. Do not infer an AT result from implementation or browser tests.

Use the locally served repository-backed development preview and synthetic session as specified above (never the public preview hostname). The session must be performed by a qualified reviewer using a real supported screen reader on a graphical host with its native accessibility bridge. Record reviewer identity/qualification, date/session type, OS/build, browser/version, screen-reader/version, zoom/display scaling, viewport in CSS and device pixels, Academy commit, preview origin, fixture/API mode, and mock/shell/content-service targets. No learner names, answers, or personal data in evidence.

| # | Route / viewport | Procedure and evidence to capture |
|---:|---|---|
| 11 | `#/lumi/lessons/ag-m01-l01-beyond-the-model/ask` at 390 CSS px | Record dialog name and whether modal state is announced; tutor conversation role and whether/how new replies are announced; focus arrival/name/role/visibility. Tab to the end of the drawer and continue; Shift+Tab past its first control; record whether focus escapes. Press Escape and record outcome/announcement and focus destination/visibility. Reopen with visible “Ask Lumi”; attempt to reach background content and record whether it is exposed/operable. Record Close discoverability. |
| 12 | Same route at 900 CSS px | Capture the same items; record actual CSS width and whether drawer covers the window. This is the inclusive mobile-modal boundary. If exact 900 CSS px cannot be produced, record nearest achievable widths and mark `not-run` with the reason; do not approximate a result. |
| 13 | Same route at 901 CSS px | Record whether panel is announced as dialog or ordinary complementary region, focus order into and out of panel, whether page is reachable, and whether Escape closes anything. This is the desktop dock state; do not characterize it as mobile modal behavior or record non-modality as a failure. If exact 901 CSS px cannot be produced, record nearest achievable widths and mark `not-run` with the reason; do not approximate a result. |

| # | Result | Evidence reference / reason |
|---:|---|---|
| 11 | not-run | |
| 12 | not-run | |
| 13 | not-run | |

Only mark pass/fail from an actual screen-reader session with an openable evidence reference. If an exact viewport is unreachable, record the nearest achievable width(s), retain `not-run`, and state why; never approximate a result. Record exact keystrokes and spoken announcement or silence, focus location/visibility, expected vs observed behavior, and reproducible steps. Browser/component tests, DOM/AX-tree, headless Chromium, jsdom, or CDP are not AT evidence. The `120cc23` addendum may be consulted alongside this canonical procedure; it does not pre-fill results. Completion of rows 11–13 does not by itself close O3, accept T09/T15 or Phase 3, or convert the exit-readiness matrix’s `not demonstrated` AT row into evidence; Arena 1 adjudicates any reported result.

The accessibility report does not change the reported **41 Pass / 14 N/A / 0 Not run** criterion matrix. WCAG 1.3.3's scoped content disposition remains separate from AT evidence. No overall WCAG 2.2 AA claim or Phase 3 acceptance is made; Phase 3 remains in progress.

## Follow-up environment recheck

A subsequent Arena 2 report rechecked the same sandbox and again found no graphical session, display sockets/server, screen reader, AT-SPI/native bridge, session D-Bus, or graphical browser. It performed **zero AT checks and no browser/DOM/CDP substitute checks**. The original four checkpoints remain unadjudicated; fixture-only pacing remains non-production. This confirms the environment limitation but adds no AT evidence. Arena 1 decision: stop repeating checks in this sandbox. While the real AT session remains blocked, Arena 2 has a separate source-level review dispatch for the four browser observations: [[academy-tech-pmo-arena2-at-observation-source-review-dispatch]]. This code/test triage can proceed without an AT environment, but any announcement behavior that cannot be proven from source remains open for the real session. The AT route/procedure protocol still requires execution on a supported desktop with VoiceOver, NVDA, or JAWS and exact versions/results. Until then AT remains open; no matrix or PMO status change follows.
