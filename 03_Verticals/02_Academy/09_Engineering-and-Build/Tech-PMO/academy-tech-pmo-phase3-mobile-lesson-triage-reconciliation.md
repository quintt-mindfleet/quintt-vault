---
title: "Academy Tech PMO — mobile lesson test triage reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-mobile-lesson-layout-triage-dispatch]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, mobile, e2e]
---

# Mobile lesson test triage reconciliation

## Reported findings (not independently verified)

Arena 2 reports at Academy `c4d9120` that Pixel 5 failures arise because a desktop-titled spec runs under both Playwright projects. At <=900px the tutor uses a fixed full-screen overlay by design; the desktop right-dock geometry assertion is invalid at 390px. The return-pill timeout occurs because `/ask` opens the overlay above the pill; closing via the drawer Close control allows the mobile return path. It reports the plain lesson route has no overlay, returns successfully, and has no horizontal overflow at 390px. Desktop control reportedly passes 3/3 at 1440x900.

Arena 2 reports no explicit requirement mandating a docked tutor below 900px; existing mobile requirements concern reflow/orientation/focus. It additionally observed open-drawer Escape/focus-containment/backdrop interaction questions not covered by existing evidence and explicitly did not claim an AT result or WCAG failure. Those are open advisory O3/product-design questions, not authorized for product changes in this test correction.

All results used Node22/npm and existing browser binaries, not declared Node26.14/pnpm11.5.2; preliminary only. No source change or commit was made in the audit.

## Arena 1 disposition

Authorize a narrow test-only correction: scope the three existing geometric/desktop-path tests to the 1440x900 desktop viewport using established repository test conventions; add mobile coverage for actual current behavior (open `/ask` overlay geometry and visible drawer Close control, close then return to learning path; plain lesson has no tutor slot and no horizontal overflow, return path works). Do not assert Escape, focus containment, backdrop dismissal, or modal accessibility semantics pending O3 decision. No product changes, skips, requirement/status inference, AT claims, or WCAG promotion.
