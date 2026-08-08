---
title: "Session Recap — Edu OS Design Tier Complete (2026-06-20)"
type: session-recap
status: locked
version: v1.0
last_updated: 2026-06-20
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
---

# Session Recap — Edu OS Design Tier Complete

## §1 — RESUME HERE
**State:** Design-complete **draft**. 27/31 register items on disk. The full technical design is
authored at `draft`: vision (R03), ADRs (P001/P002/P003), architecture spine (R05/06/08/09/10),
data model (R21–23), contracts (R24), all six personas (R11–20), governance (R26 consent, R27
audit/risk), and both build guides (R28 refactor, R29 fresh-build DDL — 27 tables + 4 MVs). **Locked:**
ADR-P001 (R25), ADR-P003 (R32). **Living:** ADR-P002 (R07), R11, PMO (R01). HEAD `ccaaa28`.

**Next session — primary activity:** the **draft → development-ready (locked)** review pass over the
~22 stable drafts. **Then / interleaved:** the four remaining synthesis docs, which require the rest
locked — order is forced: **R30 (Environment/Config/Deployment) → R31 (Build Sequencing)**, with
**R02 (Market Intelligence)** in parallel and **R04 (Glossary)** last.

**Decisions to settle before authoring the four:**
- **Completion-path fork** — A lock-first / B draft-through-then-lock / C hybrid (lock unflagged-stable
  foundations now, author R30→R31 on them, hold R02/R04 + counsel-gated locks for a final pass).
  Brain leans **C**. Pressure-test fresh.
- **R02 scope ruling** — context-absorption of the existing intelligence brief only; must NOT import
  GTM/pricing/commercial (those live in the separate project).

**Lock prerequisites (gate the review pass):** counsel sign-off on R26 §3 (lawful-basis matrix) and
R27 §4/§5 (crosswalk + AI-risk register) — these two cannot lock on review alone. VMA v1.3
housekeeping (§4) should land before/with the lock pass.

## §2 — Decisions & Ratifications (with reasoning)
- **Data-model baseline:** R21's BUILT baseline = canonical SPEC-DM-001 (the target); live divergences
  annotated and routed to R23 (migration) + R28 (refactor), not resolved in R21.
- **Ruling A (faculty-effectiveness):** P2/P4 produce operational + aggregate only — no individual
  faculty performance score. Reason: faculty are users not subjects; behavioural scoring is an
  adoption/trust liability; consistent extension of comprehension-only to adults. Enforced
  structurally at P4 (aggregate-only + k-floor) and in R29 schema (no performance column).
- **Freeze-filename convention:** filenames carry the *birth* version, frozen; locks/bumps are
  frontmatter-only, no rename. Kills the rename-cascade (in-degree-sized blast radius) and matches
  the R11 precedent. Applied at the ADR-P003 lock.
- **Prove-then-lock:** ADR-P003 D-4 template locked at **8 fields** only after R16 (the reference
  instantiation) proved the original 5 were short by 3 (CapBAC binding, governed-data surface,
  output grain).
- **P5 evaluator-seam omission:** no applicant scorer — EU-AI-Act Annex III §3(a) high-risk
  avoidance; deterministic eligibility (`criteria_met boolean`) + human decision.
- **Moat ⊥ consent:** the government aggregate channel rests on **de-identification** (ADR-P001), not
  consent — independent of consent-withdrawal rates (R26 §3).
- **Invariants = compliance controls:** R27 §5 shows comprehension-only / HITL / no-autonomous-
  decisioning / no-behavioural-inference are the EU-AI-Act high-risk obligations satisfied by design.
- **Build-guide grain:** vault holds design (DDL + migration plan); executable migrations are
  generated into the code repo, not duplicated (anti-drift). Triad: **R23 sequence / R28 BUILT
  disposition / R29 FRESH DDL.**
- **Three disposition rulings:** `command_read_log` → R28 WIRE; `placement_outcomes` → R28 KEEP;
  `signals` → R28 KEEP-restricted + **write-time behavioural-exclusion gate** (kept, not deprecated —
  R11 remediation depends on it).

## §3 — Patterns & Operating Lessons
- **commit ≠ push.** OpenCode commits locally only; the founder pushes from terminal. OpenCode's
  "N commits ahead" is unreliable — trust terminal `git status`.
- **macOS grep:** use `grep -o '\[\[…\]\]' | sed 's/\[\[//;s/\]\]//'`, never `grep -oP` (BSD grep
  has no `-P`).
- **Forward-refs to unauthored docs** go in prose by register-ID, not wikilinks (keeps the
  dangling-link sweep clean).
- **Brain authors, Hands executes.** R20 was self-authored by the Hands without a Brain packet —
  verified OK post-hoc, but sensitive docs (consent/audit/governance) must come from Brain packets.
- **Coverage-check-first** for build guides — classify FRESH/BUILT before writing DDL (caught R28's
  incomplete inventory).
- **Recurring Hands slip:** ADR-P001/P002 ↔ R25/R07 mapping confusion — watch and correct.
- **Large docs → multi-packet** (R29 authored in 3: coverage+conventions / core DDL / persona DDL).

## §4 — Anomalies & Drifts → VMA v1.3 housekeeping (one packet)
- **Freeze-filename is in effect but unwritten** in the Authoring Protocol — record it.
- **PMO Ref-column normalization** — ADR refs version-less vs spec refs versioned; normalize to the
  full filename stem (Ref == filename == wikilink, one identifier). R25/R07 are the outliers.
- **R25 folder-column** reads `07_Governance` (logical) while the file lives in `03_ADR` (physical) —
  define folder-column = physical location.
- **type-enum D4 drift** — closed vocabulary lacks pmo/spec/architecture/schema tokens, so everything
  uses `vertical-kb`; amend the vocabulary.

## §5 — Open Threads
- Completion-path fork (A/B/C) — decide next session (Brain leans C).
- R02 scope ruling (context-absorption vs GTM).
- Counsel sign-off: R26 §3, R27 §4/§5 (external gate to locking those).
- The four synthesis docs R30→R31 / R02 / R04 — pressure-test fresh, then author.
- Deferred technical: R28/R29 → actual code-repo migrations; MV refresh cadences (reachable_scope_mv,
  faculty_ops_analytics_mv, kpi_aggregates); the `signals` write-time gate as a build control.
- Deep Research Vault absorption — still deferred (evidence, not authority).
