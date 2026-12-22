---
title: "Academy Tech PMO — Remaining development plan and placeholder policy (v0.1)"
type: vertical-kb
status: active
version: v0.1
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, plan, placeholders, frontend, arena-2]
---

# Remaining development plan (v0.1)

Date: 2026-12-04. Owner: Arena 1. Governs the order of local development until Gate 1, Gate 2 and Gate 3 are complete. Public launch and AWS deployment remain separate later decisions (T29–T32, T43 deployment, T53–T59).

## 1. Founder decisions recorded on 2026-12-04

| # | Decision |
|---|---|
| F1 | Persona artwork is deferred. Use neutral, labelled placeholders wherever a persona appears. No persona likeness, crop or generated figure is used in the product until the Founder approves it. |
| F2 | Personas are 2D first. Later, professional subtle 2D animation (for example a breath, a glance or a gesture), with a static still for reduced motion. Full 3D personas are not planned. |
| F3 | The QUINT mark is one asset for logo and QUINT. The 2D file is the official logo master. The 3D form is for web and product rendering. Final mark approval and public use wait for trademark and legibility review. |
| F4 | Backdrops are not used on the login page. They apply to the rest of the screens. Lumi has one backdrop variant, Orbi has one, and Nex and Pris share one. |
| F5 | Academy is AI-native and persona-led, not a SaaS or LMS shell. The persona leads each screen. Top bar and sidebar are not the core frame. A top bar and sidebar are allowed only as a mobile fallback, which is not recommended. |
| F6 | Academy is desktop-first, with tablet next. Learners are recommended to use a desktop, laptop or tablet. The FDE programme requires VS Code and project work, so desktop or laptop is preferred. |
| F7 | WCAG 2.2 AA is the approved accessibility target. |
| F8 | The approved studies are the visual target. The product should be recreated to match them, not copied pixel for pixel. The studies remain illustrative: they carry "Illustrative example" labels, and production screens show real status with truthful labels. |

Still open, and needed before the frontend design tokens are final:

| # | Open decision | Why it matters |
|---|---|---|
| O1 | Palette. The vault records green / cream / vermilion as primary and plum / rice / matcha as secondary (brand identity, Founder selection). Separately, B2C was given as dusky rose `#EAB4AB`, oxblood `#3F1114` and leaf green (value unclear), and B2B as deep plum `#3D1219`, rice white `#F7E9D7` and match green `#95CA41`. Confirm which set applies to B2C and to B2B, and record the revision. | Colour tokens, contrast and every screen depend on it. |
| O2 | Leaf green hex. `3415512` has seven characters and is not a valid hex colour. Provide the exact value. | Needed for the B2C accent. |
| O3 | Mobile. Block access, or show an advisory that recommends a desktop or tablet? Arena 1 recommends an advisory, because blocking access excludes learners. | Mobile route behaviour. |
| O4 | T13 curriculum seed. Approve the 77 approved text scripts (25 AG, 8 AG FQP, 36 FDE, 8 FDE FQP) as the temporary seed version, and confirm the Platform repository is private. | Gate 1 lesson seeding (M2). |
| O5 | T17 persona charter and audience. | Gate 1 persona behaviour (Lumi, Orbi, Nex and Pris). |
| O6 | T21 commercial offer, terms and sandbox provider. | Gate 1 commerce (T22–T24). |
| O7 | T28 FQP placement. | Gate 1 assessment and FQP. |

## 2. Placeholder policy (F1)

- Every persona position uses a neutral placeholder: a fixed-size, labelled slot with the persona's name, its AI label and its one-line promise. No likeness, gender, clothing or colour is implied.
- Each backdrop variant has a named slot (Lumi, Orbi, Nex and Pris shared). The slot shows a plain surface until the backdrop is designed.
- The QUINT mark uses the approved 2D form when available. Until the Founder approves the render, use a plain labelled placeholder.
- Placeholders are replaced by the approved assets without changing the layout, so the slot sizes must match the approved studies' proportions.
- Placeholders must not look like finished persona art or imply an approved appearance.

## 3. Remaining work, in order

### Phase A — Frontend alignment (T09 reopened, T12 rework)

Status: T09 Part A accepted; T09 Part B reopened because the current preview does not match the approved studies. T12 placeholders accepted, but the shell needs rework.

- Persona-led home, desktop-first, with a placeholder slot for each persona. Direct, keyboard-accessible navigation to every area stays available as a secondary route, not a top bar and sidebar frame (vault requirement for direct accessible navigation).
- Learner routes must not show developer copy ("Connected preview", "Ruled T12 shell", "academy_test", "D11", "R4"). Move the connected test harness and fixture or probe controls to a dev-only route.
- Typographic hierarchy from the approved typography (Option E), with text-led hierarchy and intentional spacing before borders.
- Colour: token structure only until O1 and O2 are decided. Use semantic names (text, surface, action, status), not raw hex in components.
- Explicit states for every action: idle, pending, loading, empty, partial, confirmed, error and unavailable.
- WCAG 2.2 AA checks: contrast, focus, keyboard, names and roles, reduced motion, text zoom to 200%.
- Mobile behaviour follows O3.

Blocked in part by O1, O2 and O3. Layout and states can proceed now.

### Phase B — Gate 1 (B2C core, local)

- T13 curriculum seed (blocked by O4), then T14–T16: discovery, learning path, lessons, practice and FDE scenario handling.
- T17–T20 (blocked in part by O5): persona behaviour for Lumi, Orbi, Nex and Pris, with placeholders for appearance.
- T21–T24 (blocked by O6): offer, orders, entitlements and checkout, sandbox only.
- T25–T28 (blocked by O7 for FQP): assessment, submissions and certificate status.
- T31 local portion: B2C journey integration, positive and denial tests, accessibility, privacy and recovery.
- Mac checkpoint on the full Gate 1 scope, then the single `main` fast-forward (M5).

### Phase C — Gate 2 (B2B, local)

- T33–T42: organisation accounts, registration, programme and seat requests, invitations, sponsored learners, reporting, credit and faculty nomination. Local and sandbox only.
- T43 local portion: E2 cross-account and seat checks on the local stack. The restricted deployment is deferred.
- Mac checkpoint for Gate 2.

### Phase D — Gate 3 (platform owner module, local)

- T44–T50: role-scoped platform home, organisation review, commercial, content operations, faculty and assessor workspace, auditor workspace and oversight.
- Mac checkpoint for Gate 3.

### Phase E — Integration and local verification

- T51 integration of B2C, B2B and platform journeys, and T52 local verification (privacy, security, accessibility, performance, concurrency and recovery) on the local stack.

### Deferred (not now)

- AWS and deployment: T29–T30, T32, T43 deployment, T53–T59.
- Public launch decision: T55 and T56.

## 4. Open technical items

- Platform commits from `226af76` to `68d4a00` (QUINT mark, GLB and still) need a Mac checkpoint. Arena 1 accepts them on Arena 2's report for the technical scope; visual acceptance waits for the Founder's review of the renders.
- The seven connected-preview files remain uncommitted in Platform by the Founder's earlier ruling. They are harness work and are not part of the product design.
- The root Node 26 test fails on Arena 2's Node 22 sandbox. Verify on the Mac at the checkpoint.
- `@types/three@0.187.0` and `three@0.187.0` are approved and in the Platform frontend. Do not add further 3D or animation packages without a separate approval.

## 5. Change record

| Revision | Change |
|---|---|
| v0.1 (2026-12-04) | Created from Founder decisions F1 to F8. Lists open decisions O1 to O7, the placeholder policy, and the remaining work in phases A to E. |
