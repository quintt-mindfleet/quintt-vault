---
title: "Academy Frontend — Screen Build Plan and Study Register"
type: vertical-kb
status: draft
version: v0.1
date: 2026-12-12
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, frontend, build-plan, studies, register, sequencing]
---

# Academy frontend — screen build plan and study register (v0.1)

**What this is.** The planned order of frontend design work, screen by screen, with the approved
study that governs each screen, and an audit of whether that study actually exists in the vault. The
plan was supplied by the Founder on 2026-12-12; it had not previously been recorded in the vault.
Arena 1 has verified every study reference against the files on disk and corrected the counts where
they disagree.

**Status.** The plan is **recorded, not yet approved as a schedule**. The Founder supplied it as the
intended activity; whether the order is approved, and which of these screens are in first release,
remain governed by [[academy-tech-pmo-restart-phase-plan-v1.1|the restart phase plan]] and by
[[academy-frontend-design-decisions-confirmation-register-v0.1|the confirmation register]].

**Where the studies are.** Two folders, both in `03_Verticals/02_Academy/02_Product-and-Experience/`:
`02_Academy-Experience/Approved/` (105 studies, the screen visuals) and
`01_Company-Wide-Brand-Identity/Approved/` (6 foundation, colour and type studies). Only studies in
an `Approved/` folder count as approved; anything in `Concepts/` is not.

---

## 1. Shell and entry

| ID | Screen | Study | In vault |
|---|---|---|---|
| — | Persona home (four personas) | `academy-persona-home-study.png` | Yes — Approved |
| — | Quick navigation list and stage search | none (shell) | n/a |
| — | Room landings: Nex, Lumi, Pris, Orbi | the four workspace backgrounds | **Backdrops only.** The vault holds `foundation-backdrop-01/02/03`; the per-room artwork lives in the Platform repo under `public/academy/backdrops/` (`lumi-workspace.png`, `orbi-workspace.png`, `nex-workspace.png`, `pris-workspace.png`, `common-backdrop.png`). No vault study records the landing layouts themselves |
| S01 | Login, registration, recovery | `academy-login-layout-study.png` | Yes — Approved |
| S02 | Email verification and invitation entry | `academy-s16-n02-email-verification-study.png` | Yes — Approved |

## 2. Learner core (Lumi and shared)

| ID | Screen | Study | In vault |
|---|---|---|---|
| S03 | Persona home navigation | `academy-persona-home-study.png` | Yes — Approved |
| S04 | Programme discovery and details | `academy-lumi-explore-programmes-further-study.png` | **Yes — Approved.** Confirmed by the design record as "primarily S04" |
| S05 | My programmes and learning path | `academy-s05-my-programmes-visual-study.png`, `academy-s05-my-learning-dashboard-visual-study.png`, `academy-lumi-ag-learning-path-study.png` | Yes — all Approved |
| S06 | Lesson and prepared audio | `academy-lesson-*` (8 studies) | Yes — **8** in vault, matches |
| S07 | Learning interaction with Lumi | `academy-s07-u01` to `u05` | Yes — **5** in vault, matches |
| S08 | Practice and FDE scenario work | `academy-s08-*` (8 studies) | Yes — **8** in vault, matches |
| C01 | Plans and pricing | `academy-b2c-c01-plans-programme-selection-study.png` | Yes — Approved |
| C02 | Checkout and payment status | `academy-b2c-c02-checkout-payment-status-study.png` | Yes — Approved |
| C03 | Purchase, access and renewal | `academy-b2c-c03-purchase-access-status-study.png` | Yes — Approved |
| S12 | Support and request status (Orbi) | `academy-s12-*` (7 studies) | Yes — **7** in vault, matches |
| S13–S14 | Account, preferences, privacy and notices | `academy-s13-s14-*` (7 studies) | Yes — **8** in vault, one more than listed: `…account-trust-home…`, `…account-profile…`, `…my-access…`, `…preferences…`, `…optional-memory…`, `…privacy-information-use…`, `…notices-policies…`, `…privacy-account-request…` |

## 3. Assessment and certificates

| ID | Screen | Study | In vault |
|---|---|---|---|
| S09 | Assessment and evidence submission | `academy-s09-*` (7 studies) | Yes — **8** in vault, one more than listed |
| S10 | Professional Review | `academy-s10-*` (8 studies) | **7** in vault, one fewer than listed |
| S11 | Results, feedback and certificates | `academy-s11-*` (8 studies) | Yes — **8** in vault, matches |
| S15 | Faculty Qualification Programme | `academy-s15-f01` to `f06` | Yes — **6** in vault, matches |

## 4. B2B organisation

| ID | Screen | Study | In vault |
|---|---|---|---|
| B01 | Organisation registration and verification | `academy-b2b-b01-organisation-verification-study.png` | Yes — Approved |
| B02 | Organisation home | `academy-b2b-b02-organisation-home-study.png` | Yes — Approved |
| B03 | Seat and programme request | `academy-b2b-b03-programme-seat-request-study.png` | Yes — Approved |
| B04 | Seats and invitations | `academy-b2b-b04-seats-invitations-study.png` | Yes — Approved |
| B05 | Sponsored learners and reporting | `academy-b2b-b05-learners-reporting-study.png` | Yes — Approved |
| B06 | Learner access change | `academy-b2b-b06-learner-access-change-study.png` | Yes — Approved |
| B07 | Faculty nominations | `academy-b2b-b07-faculty-nomination-study.png` | Yes — Approved |
| B08 | Organisation account and support | `academy-b2b-b08-organisation-account-support-study.png` | Yes — Approved |

## 5. Platform users (Founder, Super Admin, Operations Admin)

The plan uses **P01–P13** identifiers for platform screens. These are distinct from the **S-prefix**
learner identifiers and from the **privacy notice IDs (P35)** recorded elsewhere in the vault. Use the
prefix when citing: "P05 platform" is not P35.

| ID | Screen | Study | In vault |
|---|---|---|---|
| P01 | Platform home and work overview | `academy-platform-x01-operations-home-study.png` | Yes — Approved |
| P02 | Users, organisations and accounts | `academy-platform-x02-people-organisations-study.png` | Yes — Approved |
| P03 | Organisation verification review | `academy-platform-x03-organisation-verification-review-study.png` | Yes — Approved |
| P04 | Roles, delegations and access | `academy-platform-x04-roles-access-study.png` | Yes — Approved |
| P05 | Programme access and exceptions | **no study yet (gap)** | **Confirmed gap** |
| P06 | Commercial, payments and reconciliation | `academy-platform-x05-commercial-operations-study.png` | Yes — Approved |
| P07 | Support cases and sensitive access | `academy-platform-x06-support-sensitive-access-study.png` | Yes — Approved |
| P08 | Programmes and content operations | `academy-platform-x07-programme-content-operations-study.png` | Yes — Approved |
| P09 | Faculty and assessment operations | `academy-platform-x08-faculty-assessment-operations-study.png` | Yes — Approved |
| P10 | Governance, privacy and audit | `academy-platform-x09-governance-persona-oversight-study.png` | Yes — Approved |
| P11 | Persona oversight and denied requests | `academy-platform-x09-governance-persona-oversight-study.png` | Yes — **shared study** with P10 |
| P12 | Continuity and safety | `academy-platform-x10-continuity-reporting-study.png` | Yes — Approved |
| P13 | Operational reporting | `academy-platform-x10-continuity-reporting-study.png` | Yes — **shared study** with P12 |

**Platform note.** There are ten platform studies (`x01`–`x10`) and thirteen platform screens. Two
screens pair up, so two studies cover four screens: `x09` covers P10 and P11, `x10` covers P12 and
P13. Those four screens must be designed as two studies split into two screens each, or accepted as
combined screens. That decision is open.

## 6. Corrections to the supplied plan

Recorded so the discrepancy is not rediscovered later:

| Item | Supplied as | Actually in vault |
|---|---|---|
| S13–S14 account studies | 7 | **8** |
| S09 assessment studies | 7 | **8** |
| S10 professional review studies | 8 | **7** |
| Platform studies vs screens | implied one each | 10 studies for 13 screens; P05 has none |

The supplied counts for S06, S07, S08, S11, S12, S15, S16, B2B, B2C and lesson views all match.
No claimed study is missing from the vault except the P05 gap, which the plan itself declares.

## 7. Build sequence and what governs it

The plan's grouping is: **shell and entry first**, then **learner core**, then **assessment and
certificates**, then **B2B**, then **platform users**. That is a delivery order, not a phase order.

Two authorities outrank this plan and must not be broken by it:

1. **Phase scope.** Phase 3 covers T07, T09, T12 and T14–T16, and closes when the learner journey is
   tested end to end on synthetic accounts, WCAG 2.2 AA is recorded, and every screen runs on the
   live API. Screens outside that set do not start early merely because they appear here.
2. **The API gap.** S07, S08 and S11 have no endpoints yet; the route inventory records the tutor
   chat, practice and results routes as missing. They can be designed on fixtures but cannot run on
   the live API until those endpoints exist. This is the single largest scheduling risk in the plan.

## 8. Open items created by this register

| # | Item | Owner |
|---|---|---|
| G1 | P05 has no study — it needs one before design | Founder |
| G2 | P10/P11 share `x09`, P12/P13 share `x10` — split into separate screens or accept combined | Founder |
| G3 | Room-landing layouts (Nex, Lumi, Pris, Orbi) have backdrops but no vault study | Arena 1 to confirm with the Founder |
| G4 | The three stage-2 screens (S07, S08, S11) need endpoints before they can be live | Arena 1 / Platform |
| G5 | The plan is not yet approved as a schedule | Founder |

## Sources

The Founder's planned-activity list of 2026-12-12, and a filename audit of the vault's two `Approved/`
folders and `Concepts/persona-crops/` on the same date. [[academy-experience-design-start-v0.1|
The Academy experience design record]] remains the authority for what each study's approval meant.

## Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| v0.1 | 2026-12-12 | Recorded the Founder's screen build plan, verified every study reference against the vault, corrected three study counts, and recorded the P05 gap and the platform study/screen mismatch. The plan is not yet approved as a schedule. | Arena 1 prepared from the Founder's list. Founder approval of the sequence open. |
