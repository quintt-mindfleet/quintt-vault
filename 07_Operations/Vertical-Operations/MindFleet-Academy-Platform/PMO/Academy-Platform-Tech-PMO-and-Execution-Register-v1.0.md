---
title: "MindFleet Academy Platform — Tech PMO & Execution Register"
type: vertical-kb
status: living
version: v1.1
last_updated: 2026-08-12
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG) — sole approver"
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
governs: "Consolidated cross-repo epic-level execution status for all 5 MAP repos (academy-platform, academy-api, academy-tutor, academy-infra, academy-frontend), rolled up from the 5 per-repo PMOs plus session-recap evidence, with RAG status and completion metrics for at-a-glance readiness."
related:
  - "[[Academy-Platform-PMO-and-Master-Index-v1.0]]"
  - "[[PMO-academy-platform-v1.0]]"
  - "[[PMO-academy-api-v1.0]]"
  - "[[PMO-academy-tutor-v1.0]]"
  - "[[PMO-academy-infra-v1.0]]"
  - "[[PMO-academy-frontend-v1.0]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
vault_path: "Quintuple-KB/07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/Academy-Platform-Tech-PMO-and-Execution-Register-v1.0.md"
tags: [academy-platform, tech-pmo, execution-register, build-state, rag-dashboard]
---

# MindFleet Academy Platform — Tech PMO & Execution Register

> The EXECUTION register. Consumes the 5 per-repo PMOs (the epic/story source of truth —
> IDs, KB-cites, acceptance criteria) and never re-decides scope. Answers one question the
> 5 separate files cannot: **what is the true build state of the whole vertical, right now,
> at a glance.** Mirrors [[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]] (R33)'s two-register
> model: [[Academy-Platform-PMO-and-Master-Index-v1.0]] = design register, this = execution
> register.

---

## §0 — RAG Status Dashboard

**RAG is colored against Session-Evidence (§3), not the PMO `Status` field.** The five
PMOs' own `Status` columns are stale (see §1) — coloring against them would just repaint
the same false "nothing's built" picture in green/amber/red instead of fixing it. Every
color below is reconciled: it reflects what AP-S1–S3 actually proved, verified adversarially
where the recap says so.

**Legend**
- 🟢 **Green** — Done. Deployed and/or adversarially verified this cycle.
- 🟡 **Amber** — Partial, built-but-unverified, or genuinely unknown (no session evidence
  either way — needs a discovery pass, not assumed done or not-done).
- 🔴 **Red** — Confirmed not started. No ambiguity — checked, not just stale.

### Overall

| | 🟢 Green | 🟡 Amber | 🔴 Red | Total | % Green |
|---|---|---|---|---|---|
| **MAP vertical** | **12** | **10** | **13** | **35** | **34%** |

```
🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢 🟡🟡🟡🟡🟡🟡🟡🟡🟡🟡 🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴
```

### By repo

| Repo | 🟢 | 🟡 | 🔴 | Total | % Green | Scan |
|---|---|---|---|---|---|---|
| academy-tutor | 5 | 2 | 1 | 8 | 63% | 🟢🟢🟢🟢🟢🟡🟡🔴 |
| academy-api | 4 | 4 | 0 | 8 | 50% | 🟢🟢🟢🟢🟡🟡🟡🟡 |
| academy-platform | 3 | 3 | 2 | 8 | 38% | 🟢🟢🟢🟡🟡🟡🔴🔴 |
| academy-infra | 0 | 1 | 2 | 3 | 0% | 🟡🔴🔴 |
| academy-frontend | 0 | 0 | 8 | 8 | 0% | 🔴🔴🔴🔴🔴🔴🔴🔴 |

**Read this, not the individual PMOs, for "how much is done."** academy-tutor and
academy-api are genuinely furthest along despite both showing `Not Started` on every
single row in their own PMO files. academy-frontend is genuinely at zero — PMO and
reality agree there.

**Note on the count:** academy-infra is tracked as 3 grouped items (deploy targets /
CI+observability / pre-launch gates), not 8 discrete epics, because that's the level of
resolution session evidence actually supports — see §3. Don't read 35 as "35 equally-
sized units of work"; PL-E4 (curriculum ingestion, 🔴) alone is larger than several
Green rows combined. **RAG counts scale of tracking, not effort.**

---

## §1 — Why Two Status Columns Feed the RAG

Every one of the 5 PMOs was authored once (2026-06-04) and has had almost no story-level
`Status` reconciliation since — despite three substantial engineering sessions shipping
real, deployed, adversarially-verified work. Only one row across all five files has ever
been touched (`PL-E3-S3`, 2026-08-11). So §3 below keeps both columns — **PMO-Recorded**
and **Session-Evidence** — and §0's RAG is derived from the latter. Closing this gap with
a full per-story reconciliation pass across all 5 source PMOs remains the top item in §5;
until that happens, the underlying PMOs will keep giving a false "not started" read if
read on their own.

## §2 — [reserved — see Master Index for document-level status]

## §3 — Consolidated Epic Table (RAG-coded)

### academy-platform (PL-E)

| RAG | Epic | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|---|
| 🟢 | PL-E1 | Repo Scaffold & Dev Environment | Not Started | Done — repo exists, CI baseline present |
| 🟢 | PL-E2 | Core migrations 0001–0005 | Not Started | Done — live on hosted Supabase |
| 🟡 | PL-E3 | Extended migrations 0006–0010 (gamification, G5, assessor, signals, escalation) | 1 of 5 stories Done | Assessor domain shipped (0026–0029); gamification/G5/signals sub-parts unconfirmed |
| 🔴 | PL-E4 | Vector store + 7-step corpus ingest + blue-green swap + leakage-grep | Not Started | **Confirmed not started** — schema exists, no pipeline, no real curriculum indexed |
| 🟡 | PL-E5 | `@academy/contracts` + codegen + CI drift check | Not Started | Unknown — no session evidence either way |
| 🟡 | PL-E6 | Command-lane isolation + G5 verification | Not Started | Unknown — no session evidence either way |
| 🟢 | PL-E7 | Audit substrate + G2 hard-stop + C4 co-emit | Not Started | Done — G2 chain proven with a real DB row |
| 🔴 | PL-E8 | Open gates (AP-048, AP-049, AP-053, AP-045, launch checklist) | Not Started | Confirmed not started, all sub-items |

### academy-api (AP-E)

| RAG | Epic | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|---|
| 🟢 | AP-E1 | Foundation & C9 auth middleware | Not Started | Done — deployed, live |
| 🟢 | AP-E2 | G1 scoped-JWT mint | Not Started | Done — persistent RSA-2048 key fixed this session |
| 🟡 | AP-E3 | Core CRUD APIs | Not Started | Partial — assessor/viva surface built; broader CRUD unconfirmed |
| 🟢 | AP-E4 | Assessment engine integration (C1) | Not Started | Done — formative/summative/certificate live, adversarially verified |
| 🟢 | AP-E5 | Tutor invocation relay (C2/G2/C4) | Not Started | Done — full chain proven end-to-end |
| 🟡 | AP-E6 | Escalation queue (G3/C7) | Not Started | Unknown — no session evidence either way |
| 🟡 | AP-E7 | Payments & certificate issuance | Not Started | Partial — code-complete, merchant account available, never activated |
| 🟡 | AP-E8 | Observability, hardening, launch | Not Started | Partial — one schema-drift bug fixed; CI lint/build only, no tests |

### academy-tutor (TU-E)

| RAG | Epic | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|---|
| 🟢 | TU-E1 | Persona identity & corpus boundary | Not Started | Done — charter written, all 6 templates rewired |
| 🟢 | TU-E2 | 5-stage governance cycle | Not Started | Done — full pipeline wired, proven live |
| 🟢 | TU-E3 | G1 JWT consumption + C3 retrieval | Not Started | Done — proven against seed data |
| 🟢 | TU-E4 | 6 style modes | Not Started | Done — all 6 rewritten against the charter |
| 🟡 | TU-E5 | History (query_hash, DPDPA-clean) | Not Started | Unknown — no session evidence this session |
| 🟢 | TU-E6 | G2 hard-stop, audit co-emit | Not Started | Done — self-audit bug found and fixed |
| 🟡 | TU-E7 | C7 escalation emit | Not Started | Unknown — no session evidence either way |
| 🔴 | TU-E8 | RAGAS harness + CI gate | Not Started | **Confirmed not started** — no golden Q&A set, no baseline |

### academy-infra (IN-E, grouped)

| RAG | Group | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|---|
| 🟡 | IN-E1/E2 | Deploy targets (5 planned) | Not Started | Partial — 3 of 5 live (LiteLLM, tutor, api on Fly Mumbai); Supabase managed outside this epic's CI; frontend/CF Workers untouched |
| 🔴 | IN-E3–E7 | CI/CD, observability, RAGAS CI, ingest CI, E2E | Not Started | Confirmed not started — no CI beyond lint/build, no Langfuse/Metabase, no E2E harness |
| 🔴 | IN-E8 | Pre-launch gates (AP-053, alert thresholds, academy-qa split) | Not Started | Confirmed not started; AP-053 open, no live student data has touched Bedrock/Mantle to date |

### academy-frontend (FE-E)

| RAG | Epic | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|---|
| 🔴 | FE-E1–E8 | App shell, routing, 11 surfaces, design system, API integration | Not Started | **Not started — agrees with PMO.** Zero session activity across AP-S1–S3. Known drift risk: stubs expect richer shapes than the real API now returns |

## §4 — Launch-Blocking / Highest-Leverage Gaps (all 🔴 or 🟡-with-teeth)

1. 🔴 **PL-E4 — curriculum ingestion pipeline does not exist.** No curriculum content is
   in the pgvector index; only seed/test fixtures. Nothing else matters if there's
   nothing to teach from. Highest-leverage red on the board.
2. 🔴 **AP-053 — Bedrock DPA, LAUNCH-BLOCKING per ADR P-001.** Confirmed clean as of
   2026-08-12 (mock data only to date); still an open legal/counsel action.
3. 🟡 **ADR P-001 deviation** — live Bedrock Mantle infra serves open-weight models, not
   the locked Claude Sonnet/Haiku decision. Not a build gap — a canon-vs-reality gap.
4. 🔴 **TU-E8 / AP-045 — no RAGAS baseline, no golden Q&A set.**
5. 🔴 **academy-frontend — genuinely at zero,** all 8 epics.
6. 🟡 **PMO reconciliation itself** — until the 5 source PMOs are updated, every Amber
   row above stays Amber by default (no evidence ≠ no work — it means no visibility).

## §5 — Immediate Next Actions

1. Full reconciliation pass on all 5 PMOs against actual git/deploy state — converts
   Amber-by-default rows to their true color and removes the dual-column dependency.
2. Open PL-E4 as its own build epic.
3. Resolve the ADR P-001 deviation.
4. Re-run this dashboard after (1) and (2) — expect Amber count to drop sharply either
   way (reconciliation should split most Ambers into confirmed Green or confirmed Red).

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-08-12 | Added §0 RAG Status Dashboard (overall + per-repo, with visual scan strings and % Green) per AG request. RAG coded against Session-Evidence, not the stale PMO-Recorded column — explicit rationale in §1. Added RAG column to every epic table in §3. No change to underlying epic/story scope or source-PMO citations. | ctopod (Engineering) |
| v1.0 | 2026-08-12 | Initial authoring, built on the Edu-OS R33 pattern. Rolls up all 5 per-repo PMOs against AP-S1–S3 session evidence; introduces the PMO-Recorded / Session-Evidence dual-column model. Identifies PL-E4 (curriculum ingestion) as the top-ranked gap. | ctopod (Engineering) |
