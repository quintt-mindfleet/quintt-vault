---
title: Session Recap — Edu OS A1 Lock (Data Governance ADR) + Tooling — 2026-06-20
type: session-recap
status: locked
version: v1.0
last_updated: 2026-06-20
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [masterpod]
related:
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-Vault-Authoring-Protocol-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/03_MindFleet-Academy-Platform/00_Recon/Session-Recap-2026-06-20-edu-os-a1-lock.md
tags: [session-recap, continuity, edu-os, a1-lock, data-governance]
---

# Session Recap — Edu OS A1 Lock (Data Governance ADR) + Tooling — 2026-06-20

> Generated at window-switch. The next window reads the RESUME HERE block first.
> Method/posture lives in project instructions + the canon, not here.

## Anchor
- Phase: Edu OS Persona-1 critical path — A1 (Data Governance & Fiduciary) LOCKED; A2 (Tenancy & Role Model) next.
- Date / window: 2026-06-20
- Model + setting: Opus 4.8 (high)

## Current State (what is true now)
- Committed & verified this session (HEAD = 15780c5):
  - `4cac1c6` — relocate Data-Governance ADR to Edu-OS vertical (`03_Verticals/08_Edu-OS/03_ADR/`)
  - `4e371cf` — restore .gitignore deny-list; untrack stray LibreOffice lock file
  - `a45f23b` + `a94db8d` — untrack + ignore `_CENSUS/` (local census toolkit; kept on disk)
  - `149cfbd` — LOCK Edu-OS-ADR-P001 v1.0 (R1/R2/R3 confirmed)
  - `c6f7ac4` — tighten AGENTS.md (explicit-path staging; .gitignore authoritative; path-prefix convention; Academy reference-only guard)
  - `93aa4fe` — AIGF §2.2 cross-reference to ADR-P001 (v1.0.4)
  - `15780c5` — correct erroneous status note in AIGF v1.0.4 CHANGELOG row
- Locked / decided:
  - Edu-OS-ADR-P001 LOCKED v1.0: institution-as-Data-Fiduciary (Edu OS scoped — R1); minor/guardian consent pipeline; aggregate-only government channel (R2 — individual cross-institutional tracking foreclosed); Academy C6 read-lane re-scope (R3).
  - AIGF §2.2 (company canon, status `living`) cross-references the ADR — per-product-line fiduciary scoping; existing four-category classification unchanged.
  - Strategy: Edu OS = stratified refactor of Academy (KEEP / WIRE / EXTEND / REBUILD). Persona-1 critical path first; green set A1–A6. Minister demo = Persona-1 only.
  - Academy Platform folder (`03_Verticals/03_MindFleet-Academy-Platform/`) = REFERENCE-ONLY, untouched; Edu OS authoring is additive into `08_Edu-OS/`.
  - Frontend-for-demo: wire the existing local `lesson/` system for the minister demo; Emergent rebuild for the angel demo.
  - Drift gate: reconcile live Supabase ↔ migrations before the A2/A4 schema-refactor build.
- On disk & verified by Brain: ADR-P001 v1.0 + AIGF §2.2 (PK-verified); AGENTS.md + .gitignore (OpenCode disk-verified — root tooling, not PK-syncable); git status clean.

## In-Flight (mid-stream at switch)
- None. A1 complete; no open execution loop.

## Open Questions / Unresolved
- Naming wording: VMA §7 / Protocol §6 / AGENTS.md rule 5 say "kebab-case" but practice is Title-Case hyphenated → fold into Protocol v0.2 canon pass.
- Commit-scope vocab gap: `feat(edu-os)/fix(edu-os)/chore(vault)` doesn't cover company-canon edits → Protocol v0.2.
- Academy B2B fiduciary status: §2.2 keeps it Quintuple-Fiduciary; may be institution-as-Fiduciary under the same logic — latent Academy/Legal question, out of ADR-P001 scope.
- Coaching-centre carve-out (ADR Q-EduOS-4): qualify as "educational institutions" for the DPDP consent carve-out? Resolve before the 0–90-day sales conversation.
- ADR-P001 carried Q-EduOS-1..5.
- Protocol v0.2 bundle: 4-folder Edu OS substructure (`01_Architecture/02_Specs/03_ADR/04_Build-Guides`), root-tooling-exemption fold-in, §5 placement wording, naming wording, scope-vocab.

## Decisions This Session (the "why")
- A1 placed in the Edu-OS vertical, not `01_Canonical` — Edu-OS-specific governance is a vertical application (Academy-Platform-ADR analog); company canon gets only a cross-reference.
- Government channel aggregate-only (R2) — the only DPDP-survivable Layer-1; constrains the moat to aggregate intelligence, not individual profiles (deliberate foreclosure).
- Persona-1 critical path before "everything" — runway ~3 months, minister ~1 month.
- Academy reference-only over migration — lower-risk; additive refactor into Edu OS.

## RESUME HERE  ← new window starts here
- Next step: Open **A2 — Tenancy & Role Model ADR** (`03_Verticals/08_Edu-OS/03_ADR/`). Strategise the decision spine FIRST (institution-as-tenant; 8-role taxonomy; capability-layer rendering pattern; minor/guardian link; how the role model reshapes RLS without a rewrite). Pressure-test before converting to a packet.
- Read first: [[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]] (locked — A2 inherits the fiduciary boundary + minor/guardian pipeline); the cross-repo audit `01_platform.md` (schema: `tenants` + 3 flat roles student/trainer/admin; 44 RLS policies bound to `is_trainer/is_admin/is_student`; no institution table; no minor/guardian path); the locked Edu OS role taxonomy.
- Do NOT re-litigate: A1 + R1/R2/R3; the two-layer moat; comprehension-vs-behavioural line; teacher-augmentation; institution-as-tenant; Academy = reference-only; green set A1–A6; Persona-1-critical-path-first; the Brain/Hands gated loop.
