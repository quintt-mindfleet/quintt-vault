---
name: BUILD-B6 — FDE Onboarding (post-gate persistence)
type: build-packet
status: open
version: v1.0
created: 2026-11-13
owner: masterpod
target_row: N-598
---

# BUILD-B6 — FDE onboarding: data, profiles, tenant metadata

**Acceptance (plan row N-598):** an FDE learner's onboarding persists; direct FDE entry refused.
**Already shipped inside B5 (13-Nov):** direct entry refusal (409 `STAGE1_REQUIRED`), AG-completion gate (flip FDE enrolled→active on AG certificate), catalogue posture. What remains is **capture + persistence** for learners who become FDE-eligible.

## §1 Recon questions (resolved by P0, below — discovery-first, zero assumed names)

1. What does AG onboarding persist today and into which table(s)? (AG onboarding is live; measure its shape rather than assume.)
2. Is there a profiles table with a programme/extension slot, or is onboarding one fixed row per user?
3. Where does tenant metadata live (`tenant_id` on every table measured in B5 — single-tenant today; confirm the tenant bootstrap path for an FDE entrant)?
4. What does the engine do at first login of an FDE-`active` learner — does any FDE-specific onboarding screen exist in the frontend?

## §2 Design intent (to be shaped by P0)

- FDE onboarding = an **extension capture** on top of the existing AG onboarding record (not a second onboarding): collected at first FDE entry (flip→active → first visit).
- Fields (draft, founder/blueprint confirm): intended deployment context (institution/org name), role, prior platform exposure, device/environment readiness — the blueprint's deployment-first posture (§: "institution that already has one") suggests capturing the target institution context early.
- Persistence uses the measured AG tables + additive columns/table only if no slot exists; no rewrite of the AG flow.

## §3 Gates
G1 FDE onboarding submission persists and reads back after logout/login · G2 AG onboarding flow unchanged (regression: one AG signup walkthrough) · G3 direct-FDE-entry refusal still 409 · G4 onboarding skippable-but-resumable (no hard wall that strands a paying bundle learner) ⟦founder ruling if contested⟧.

## §4 Sequence
1. **P0 probe** (ships with this packet) + frontend-route read. 2. Design fixed from evidence. 3. Migration + API/frontend change. 4. Evidence → N-598 CLOSED. (Runs in parallel with B5's formal closure — test order + G6 — which is one founder action away.)

## CHANGELOG
| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Authored: B6 scope halved by B5 (gating shipped); remaining = capture+persistence; discovery-first P0. |
