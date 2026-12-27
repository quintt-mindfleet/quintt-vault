---
title: "Academy Tech PMO — Phase 3 AT review environment limitation"
type: vertical-kb
status: open
version: v0.2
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

A real session requires a graphical OS, native accessibility bridge, and screen reader. The reported viable combinations are macOS/Safari/VoiceOver, Windows/Firefox or Chrome/NVDA, or Windows/Chrome/JAWS. Use the reported route/procedure matrix and capture versions, exact keystrokes, announcements/focus, and any reproducible failures. If none is available, record the limitation; do not repeat DOM/jsdom/CDP checks as a substitute.

The accessibility report does not change the reported **41 Pass / 14 N/A / 0 Not run** criterion matrix. WCAG 1.3.3's scoped content disposition remains separate from AT evidence. No overall WCAG 2.2 AA claim or Phase 3 acceptance is made; Phase 3 remains in progress.

## Follow-up environment recheck

A subsequent Arena 2 report rechecked the same sandbox and again found no graphical session, display sockets/server, screen reader, AT-SPI/native bridge, session D-Bus, or graphical browser. It performed **zero AT checks and no browser/DOM/CDP substitute checks**. The original four checkpoints remain unadjudicated; fixture-only pacing remains non-production. This confirms the environment limitation but adds no AT evidence. Arena 1 decision: stop repeating checks in this sandbox. The next action is to execute the existing route/procedure protocol on a real supported desktop with VoiceOver, NVDA, or JAWS and record exact versions/results. Until that external session is available, AT remains open; no matrix or PMO status change follows.
