---
title: "MindFleet Academy Platform — Tech PMO & Execution Register"
type: vertical-kb
status: living
version: v1.0
last_updated: 2026-08-12
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG) — sole approver"
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
governs: "Consolidated cross-repo epic-level execution status for all 5 MAP repos (academy-platform, academy-api, academy-tutor, academy-infra, academy-frontend), rolled up from the 5 per-repo PMOs plus session-recap evidence. The holistic build-state view."
related:
  - "[[Academy-Platform-PMO-and-Master-Index-v1.0]]"
  - "[[PMO-academy-platform-v1.0]]"
  - "[[PMO-academy-api-v1.0]]"
  - "[[PMO-academy-tutor-v1.0]]"
  - "[[PMO-academy-infra-v1.0]]"
  - "[[PMO-academy-frontend-v1.0]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
vault_path: "Quintuple-KB/07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/Academy-Platform-Tech-PMO-and-Execution-Register-v1.0.md"
tags: [academy-platform, tech-pmo, execution-register, build-state]
---

# MindFleet Academy Platform — Tech PMO & Execution Register

> The EXECUTION register. Consumes the 5 per-repo PMOs (the epic/story source of truth —
> IDs, KB-cites, acceptance criteria) and never re-decides scope; it exists to answer one
> question the 5 separate files cannot answer on their own: **what is the true build state
> of the whole vertical, right now.** Mirrors [[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]
> (R33)'s two-register model: [[Academy-Platform-PMO-and-Master-Index-v1.0]] = design
> register, this = execution register.

---

## §1 — Why Two Status Columns

Every one of the 5 PMOs was authored once (2026-06-04) and has had almost no story-level
`Status` reconciliation since — despite three substantial engineering sessions (AP-S1,
AP-S2, AP-S3) shipping real, deployed, adversarially-verified work. Copying the PMO
`Status` fields into a rollup would misrepresent the vertical as far behind where it
actually is. Copying only session-recap claims would misrepresent it as far more
tracked than it actually is (session recaps are narrative, not the epic/story ledger).

So every row below carries both:

- **PMO-Recorded** — the `Status` field as it currently reads in the source PMO file.
- **Session-Evidence** — what AP-S1/S2/S3 recaps actually demonstrate, independent of
  whether the PMO was ever updated to match.

Where these disagree, the disagreement itself is the finding. **Closing this gap — a
full reconciliation pass across all 5 PMOs — is the first item in §5 and should be
treated as real engineering-adjacent work, not bookkeeping.**

## §2 — Holistic Summary (as of 2026-08-12)

| Repo | Epics | PMO-Recorded: Done | PMO-Recorded: Not Started | Session-Evidence: functionally live/proven |
|---|---|---|---|---|
| academy-platform (PL-E) | 8 | 1 of 8 stories reconciled (PL-E3-S3) | ~7 of 8 epics at template-default | Migrations 0001–0029 live on hosted Supabase; certs, RLS, consent model working |
| academy-api (AP-E) | 8 | 0 | 8 of 8 | Deployed, `/health` green, G1 JWT minting fixed to persistent key, relay proven end-to-end |
| academy-tutor (TU-E) | 8 | 0 | 8 of 8 | Deployed, side-effect-free, real retrieval proven against seed data; persona charter written |
| academy-infra (IN-E) | 8 | 0 | 8 of 8 | Fly.io Mumbai stood up for 3 of 5 planned targets (litellm, tutor, api); frontend + CF Workers target untouched |
| academy-frontend (FE-E) | 8 | 0 | 8 of 8 | **Zero session activity of any kind.** Frontend is the one repo where PMO-Recorded and Session-Evidence agree — both are Not Started. |

**Read this table as:** four of five repos have live, deployed, working infrastructure that their own PMOs don't reflect. The fifth (frontend) genuinely hasn't been started — that part of the PMO is accurate.

**The single most consequential gap is not a status-tracking one:** the curriculum
ingestion pipeline (`PL-E4`, all 5 sub-stories) has never been built, in either the PMO
or in reality. There is no path from vault curriculum content to the pgvector index yet.
This is covered in §4.

## §3 — Consolidated Epic Table

Legend: **PMO-Recorded** = source-of-truth `Status` field, verbatim. **Session-Evidence**
= what AP-S1–S3 actually proved. `—` = no session evidence either way (untouched).

### academy-platform (PL-E)

| Epic | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|
| PL-E1 | Repo Scaffold & Dev Environment | Not Started | Done — repo exists, CI baseline present |
| PL-E2 | Core migrations 0001–0005 | Not Started | Done — live on hosted Supabase |
| PL-E3 | Extended migrations 0006–0010 (gamification, G5, assessor, signals, escalation) | 1 story (PL-E3-S3) Done; rest Not Started | Substantially done — assessor domain shipped via 0026–0029; migrations run to 0029 total |
| PL-E4 | Vector store + 7-step corpus ingest + blue-green swap + leakage-grep | Not Started (all 5 sub-stories) | **Not started — confirmed, not just stale.** `chunks` table + HNSW index exist (schema only); no ingest pipeline, no scope-gate, no leakage-grep, no real curriculum content indexed |
| PL-E5 | `@academy/contracts` + codegen + CI drift check | Not Started | Unknown — not directly evidenced in recaps |
| PL-E6 | Command-lane isolation + G5 verification | Not Started | Unknown — not directly evidenced |
| PL-E7 | Audit substrate + G2 hard-stop + C4 co-emit | Not Started | Done — G2 audit chain proven with a real DB row (AP-S3) |
| PL-E8 | Open gates (AP-048, AP-049, AP-053, AP-045, launch checklist) | Not Started | Not started — all sub-items genuinely open |

### academy-api (AP-E)

| Epic | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|
| AP-E1 | Foundation & C9 auth middleware | Not Started | Done — deployed, live |
| AP-E2 | G1 scoped-JWT mint | Not Started | Done — persistent RSA-2048 keypair fixed this session (was ephemeral, regenerating on every boot) |
| AP-E3 | Core CRUD APIs (enrollment, curriculum, progress, gamification) | Not Started | Partial — assessor assignment + viva submission surface built (AP-S3); broader CRUD surface unconfirmed |
| AP-E4 | Assessment engine integration (C1) | Not Started | Done — formative/summative/certificate endpoints live, adversarially verified |
| AP-E5 | Tutor invocation relay (C2/G2/C4) | Not Started | Done — full chain proven end-to-end with real DB evidence |
| AP-E6 | Escalation queue (G3/C7) | Not Started | Unknown — not directly evidenced |
| AP-E7 | Payments & certificate issuance | Not Started | Partial — code-complete, Razorpay merchant account available, never activated |
| AP-E8 | Observability, hardening, launch | Not Started | Partial — `system_errors` schema drift found+fixed; CI still lint/build-only, no tests |

### academy-tutor (TU-E)

| Epic | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|
| TU-E1 | Persona identity & corpus boundary | Not Started | Done — charter written (`persona/charter.ts`), all 6 templates rewired to derive from it |
| TU-E2 | 5-stage governance cycle | Not Started | Done — full pipeline wired, proven live |
| TU-E3 | G1 JWT consumption + C3 retrieval | Not Started | Done — retrieval proven working against seed data |
| TU-E4 | 6 style modes | Not Started | Done — all 6 templates rewritten against the charter |
| TU-E5 | History (query_hash, DPDPA-clean) | Not Started | Unknown — not directly evidenced this session |
| TU-E6 | G2 hard-stop, audit co-emit | Not Started | Done — self-audit bug found and fixed (was double-auditing against a dead endpoint); now correctly side-effect-free |
| TU-E7 | C7 escalation emit | Not Started | Unknown — not directly evidenced |
| TU-E8 | RAGAS harness + CI gate | Not Started | **Not started — confirmed.** No golden Q&A set (AP-045), no RAGAS baseline of any kind |

### academy-infra (IN-E)

| Epic | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|
| IN-E1/IN-E2 | Deploy targets (5 planned: frontend/CF Workers, platform/Supabase, LiteLLM/on-prem, api, tutor) | Not Started | Partial — 3 of 5 live (LiteLLM gateway, academy-tutor, academy-api on Fly.io Mumbai); Supabase managed directly (not via this epic's CI); frontend CF Workers target untouched |
| IN-E3–IN-E7 | CI/CD, observability, RAGAS CI, ingest CI, E2E | Not Started | Not started — no CI beyond lint/build; no Langfuse/Metabase; no E2E harness |
| IN-E8 | Pre-launch gates (AP-053 DPA, alert thresholds, academy-qa split) | Not Started | Not started — AP-053 still open, confirmed no live student data has touched Bedrock/Mantle to date |

### academy-frontend (FE-E)

| Epic | Name | PMO-Recorded | Session-Evidence |
|---|---|---|---|
| FE-E1–FE-E8 | App shell, routing, all 11 surfaces, design system, API integration | Not Started | **Not started — agrees with PMO.** Zero session activity across AP-S1–S3. Known drift risk flagged in AP-S2: frontend stubs already expect richer shapes than the real (now-corrected) API returns; `dashboard.tsx` calls a collection endpoint that doesn't exist |

## §4 — Launch-Blocking / Highest-Leverage Gaps

Ranked by what actually blocks a credible launch claim, not by PMO epic order:

1. **PL-E4 — curriculum ingestion pipeline does not exist.** No curriculum content is in
   the pgvector index; only seed/test fixtures. This is the actual product core and has
   no build activity against it in any session to date. Ranked #1 because nothing else
   matters if there's nothing to teach from.
2. **AP-053 — Bedrock DPA, LAUNCH-BLOCKING per ADR P-001.** Confirmed clean as of
   2026-08-12 (mock data only to date), but remains an open legal/counsel action and
   currently gates connecting Bedrock to any live student data.
3. **ADR P-001 deviation — live Bedrock Mantle infra serves open-weight models
   (GLM-5, GPT-OSS-20b), not the locked Claude Sonnet/Haiku decision.** Needs either a
   classic-Bedrock+IAM fix or a PROPOSAL packet to Strategy amending the ADR.
4. **TU-E8 / AP-045 — no RAGAS baseline, no golden Q&A set.** Blocks any Sarvam-vs-
   Bedrock quality comparison and any regression gate.
5. **academy-frontend — genuinely at zero.** Every other repo has a PMO/reality gap;
   this one doesn't, because there's no reality to gap against yet.
6. **PMO reconciliation itself** — five files need a real pass so this register's
   PMO-Recorded column stops needing a Session-Evidence column to be trustworthy.

## §5 — Immediate Next Actions

1. Run a full reconciliation pass on all 5 PMOs against actual git/deploy state
   (Vault Agent packet — mechanical, but real work; ~30+ story rows across 5 files).
2. Open PL-E4 as its own build epic — the ingestion pipeline is the top-priority build,
   not a documentation task.
3. Resolve the ADR P-001 deviation (see Master Index §6, item 3).
4. Decide whether `IN-E1` (deploy targets) should be marked partially Done given 3 of 5
   targets are live, or left as-is pending the reconciliation pass in item 1.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-12 | Initial authoring, built on the Edu-OS R33 pattern per AG request. Rolls up all 5 per-repo PMOs against AP-S1–S3 session evidence; introduces the PMO-Recorded / Session-Evidence dual-column model to make the tracking gap itself visible rather than papering over it. Identifies PL-E4 (curriculum ingestion) as the top-ranked gap. | ctopod (Engineering) |
