---
title: Build Discipline Framework v1.0
type: framework
status: locked
version: v1.0
canon_version: v1.0
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - pmopod
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[SOP-Template-v1.0]]"
  - "[[Technical-Standards-and-Practices-v1.0.1]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[ctopod-Scope-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Discipline/Build-Discipline-Framework-v1.0.md
tags: [framework, engineering, build-discipline, cicd, testing, release, technical-debt, ratify-pending, v1.0]
---

# Build Discipline Framework v1.0

> How code moves from written to shipped at Quintuple — CI/CD, testing, release protocol, and technical-debt
> governance. Authored against [[SOP-Template-v1.0]] as a §6.1 P0 child of [[Engineering-and-Technology-Blueprint-v1.0]].
> The companion to [[Technical-Standards-and-Practices-v1.0.1]]: standards define quality; this framework
> enforces it at the gates. Stack-specifics tagged `[RATIFY: <value>]` pending Founder/Mano ratification.

---

## §1 — PURPOSE & PARENT

**Purpose:** Codifies the gated path from commit to production, so release quality is enforced by automated
gate rather than by individual diligence — and so the path is auditable, repeatable, and (forward-looking)
operable by a supervised agent at the Option-B end-state without re-architecting the gates.
**Parent blueprint:** `[[Engineering-and-Technology-Blueprint-v1.0]]` — §6.1 P0 child.
**Owner:** Engineering function (Mano) + ctopod. Parent wins on conflict.

---

## §2 — SCOPE

### 2.1 In Scope
1. **CI/CD** — the automated pipeline from commit to deployable artefact; the gates that block bad code.
2. **Testing standards** — coverage expectations, test types, what must be tested before merge.
3. **Release protocol** — how a change reaches staging and production; who approves; rollback.
4. **Technical-debt governance** — the Tier 1/2/3 classification, tracking, and remediation cadence (Blueprint §5.5).

### 2.2 Out of Scope
1. Code style, security practices, API/data-model standards — governed by [[Technical-Standards-and-Practices-v1.0.1]].
2. Infrastructure provisioning, inference-runtime deployment — AI-ML-Infrastructure-Architecture (P1).
3. Product release *decisions* (what ships when) — [[pmopod]] / [[masterpod]]; this framework governs the *mechanism*, not the priority.

---

## §3 — STANDARDS

> Four domains. Each gate is a hard rule. Stack-specifics carry `[RATIFY]`. Gates are structured to be
> **HITL-boundary-aware** per [[MindFleet-Architecture-Rules-v1.0]] Rule 2 and [[ctopod-Scope-v1.0]] §3.3 —
> the same gate operates under manual review (v1.0) and, later, under supervised-agent operation (Option-B
> end-state) without structural change. No repo architecture is inherited here; the *gates* are the canon.

### 3.1 CI/CD

**Source control:** `[RATIFY: Git on GitHub; trunk-based with short-lived feature branches]`. Protected `main`; no direct pushes.
**Branch protection (canon-aligned with HITL):** merge to `main` requires green CI + at least one human review approval. **No auto-merge path bypasses human review in v1.0** — this is the [[MindFleet-Architecture-Rules-v1.0]] Rule 2 boundary applied to code; an auto-merge that circumvents it is a Tier-1 defect.
**Pipeline gates (in order, each blocks on failure):** `[RATIFY: (1) lint+format check (ESLint/Prettier/Ruff per Technical-Standards §3.1); (2) typecheck; (3) unit tests; (4) build; (5) integration tests; (6) dependency vulnerability scan]`.
**Pre-commit hooks:** format auto-applied; secrets scan blocks a commit containing a credential (Technical-Standards §3.3).
**CI platform:** `[RATIFY: GitHub Actions]`.
**Audit (canon):** every pipeline run and every merge emits an audit record per [[MindFleet-Architecture-Rules-v1.0]] Rule 1 — the build history is part of the immutable audit log.

### 3.2 Testing Standards

**Coverage:** `[RATIFY: ≥80% line coverage on critical paths; 100% on deterministic-core execution logic; UI/experimental code exempt from a hard threshold but not from tests]`. Coverage is a gate (§3.1), not a report.
**Test types required before merge:** unit (every non-trivial function); integration (every API contract and every tenant-scoped data path — RLS must be tested, per Technical-Standards §3.3); `[RATIFY: e2e on critical user journeys]`.
**Determinism testing (canon):** the deterministic core is tested for determinism — given the same input, the same output. AI/non-deterministic components are tested at their boundaries (contract + guardrails), not for exact output.
**Test discipline:** a failing test blocks merge; a skipped test requires an inline justification and a tracked debt entry (§3.4). A missing test on a critical path is a Tier-2 build defect (Blueprint §5.5).

### 3.3 Release Protocol

**Environments:** `[RATIFY: local → preview/staging → production]`.
**Promotion gates:** staging → production requires green CI on the release candidate + explicit human approval. **No autonomous deploy to production in v1.0** (Rule 2 boundary; ctopod charter §3.3 — ctopod does not auto-deploy).
**Approval authority:** `[RATIFY: Mano approves production releases; Founder approval for releases affecting the live MYLK Factory tenant or any tenant-data-migration release]`.
**Rollback:** every production release has a defined, tested rollback path before it ships; an irreversible release (e.g., a destructive migration) is Founder-gated (Tier-3 per ctopod charter §4.4).
**Release record:** every production release logged to `07_Operations/Decision-Log/` with version, contents, approver, and rollback plan (Rule 1 audit).
**Forward-compatibility (Option-B):** the promotion gates are structured so a supervised build agent could later execute the Research→Build→Test→Review→PR loop *within* these gates — the human-approval gate becomes the supervision point, not a removed step. The *architecture* of any such agent is a P1/Phase-7 decision ([[AI-ML-Infrastructure-Architecture-v1.0]]); this framework only guarantees the gates survive that transition.

### 3.4 Technical-Debt Governance

Per [[Engineering-and-Technology-Blueprint-v1.0]] §5.5 — the three tiers govern:

| Tier | Definition | Handling |
|---|---|---|
| **Tier 1 — Architectural** | Deviation from [[8-Layer-Architecture]] / canon; a schema that breaks the persona-memory pattern; a forked vertical config. | Founder + Mano joint assessment; committed remediation plan with date; **cannot be deferred indefinitely**; surfaced in monthly masterpod synthesis. |
| **Tier 2 — Build** | Implementation shortcut creating rework risk (hard-coded credential, critical-path test gap, missing integration test). | Mano schedules within 1–2 sprints; reported to masterpod weekly. |
| **Tier 3 — Documentation** | Missing/stale docs (an unwritten ADR, missing docstrings, a stale README). | ctopod tracks via vault hygiene; remediated in hygiene sessions; no per-instance Founder escalation. |

**The disclosure rule (canon):** documented-and-scheduled Tier-1 debt is **not** a defect; *undocumented* Tier-1 debt is a defect at both the producer (Engineering) and the surface (the review that missed it). Every debt entry is logged (`07_Operations/Decision-Log/` or the engineering debt register) and classified at creation.

---

## §4 — PROCEDURE / OPERATING SEQUENCE

The commit-to-production sequence:

1. **Branch** off `main` (short-lived). **2. Commit** — pre-commit hooks format + secrets-scan. **3. Push + open PR** — CI runs the §3.1 gate chain. **4. Review** — human approval required (§3.1); ctopod may surface relevant standards/risk in Advisory Mode. **5. Merge** to `main` on green CI + approval. **6. Promote** to staging; **7. Promote** to production on the §3.3 approval gate. **8. Record** the release (Rule 1 audit). Any deviation at any step → classified debt entry (§3.4) or it blocks.

---

## §5 — ROLES & HITL

| Role | Responsibility |
|---|---|
| **Mano** | Owns the gates; approves merges and production releases; sole human release authority pending an L2 hire. |
| **ctopod** | Build Coordination Mode — tracks build streams, surfaces blockers and debt; **does not auto-merge or auto-deploy** (charter §3.3). |
| **Engineers** | Adhere to the gates; classify and log debt explicitly. |
| **Founder** | Approves Tier-1 debt remediation; approves MYLK-Factory-affecting and irreversible releases (Tier-3 release decisions). |

**HITL:** the human-approval gate at merge and at production is the Rule 2 boundary — non-negotiable in v1.0, and the supervision point in any future Option-B operation.

---

## §6 — COMPLIANCE & EXCEPTIONS

**Verification:** the gates are machine-enforced — non-compliant code cannot merge or deploy. Gate bypass is impossible by default (branch protection); a one-time bypass requires Founder authorisation and is logged.
**Exceptions:** a skipped test, deferred gate, or accepted debt is permitted only as a classified, logged entry (§3.4). An undocumented bypass is a defect.
**Audit:** pipeline runs, merges, releases, and exceptions all emit Rule 1 audit records; release decisions to `07_Operations/Decision-Log/`.

---

## §7 — VERSION CONTROL & AMENDMENT

| Increment | Trigger |
|---|---|
| **Minor (v1.x)** | A gate added/refined; a `[RATIFY]` tag ratified; a new CI tool adopted; coverage threshold adjusted. |
| **Major (v2.0+)** | The HITL human-approval gate relaxed (Option-A → Option-B activation — Major, Founder-only); a release-environment model change; debt-tier model restructured. |

**Amendment authority:** Mano co-authors gate changes; Founder approves. Relaxing the human-approval gate is a **Major, Founder-only** amendment (it is the Rule 2 boundary). **Archive discipline:** superseded versions to `09_Archive/Superseded-Versions/` per [[Vault-Master-Architecture-v1.2]].

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-27 | Locked at architect-ratified defaults. `[RATIFY]` tags preserved as audit markers per W2 Part 2 §2.1(c) — executing team tunes via v1.x amendment. | Founder via Cowork |
| v1.0-draft | 2026-05-27 | Initial Build Discipline Framework authored against [[SOP-Template-v1.0]] as §6.1 P0 child of [[Engineering-and-Technology-Blueprint-v1.0]]. Four domains: CI/CD (§3.1), testing (§3.2), release protocol (§3.3), technical-debt governance (§3.4, per Blueprint §5.5 three-tier model). Gates structured HITL-boundary-aware (Rule 2) and forward-compatible with the Option-B supervised-agent end-state without inheriting repo architecture. Stack-specifics `[RATIFY]`-tagged (GitHub/Actions/coverage anchored to known stack + standard practice). | Founder + Mano + AI Chief Architect |

---

*Standards define quality; gates enforce it. The human-approval gate is the governance boundary — manual*
*today, the supervision point tomorrow, never removed.*

## ADDENDUM — Edu-OS Build-to-Deploy Evidence (2026-08-27)

This is a cited implementation example of the existing Build Discipline doctrine, not a new global rule and not a rewrite of the locked body.

| Existing gate pattern | Edu-OS implementation evidence |
|---|---|
| Build → test-gate → deploy → health-check → rollback | `03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Environment-Config-Deployment-v0.1.md` §6 defines the per-repo pipeline and mandatory test gate; `Edu-OS-Tech-PMO-and-Execution-Register-v0.1.md` records the orchestrator dry-run proof and the terminal-deploy deferral. |
| Contract drift blocks incompatible release | Edu-OS Tech PMO T-0.5 records frozen `openapi.yaml`, generated types, and a contract-drift CI gate. |
| Compliance invariants are part of the test gate | Edu-OS Tech PMO T-0.6 records RLS/tenant-isolation, aggregate-only, no-behavioural-inference, consent-gate, and RAGAS gate evidence. |
| Deployment is not completion without hosted verification | Edu-OS Tech PMO records local and hosted Mumbai proof, with terminal deployment deliberately gated by the current programme sequence. |

The example confirms the existing human-approval and rollback discipline. It does not make Edu-OS’s hosting provider, route names, RAG thresholds, or vertical compliance fields universal.

### CHANGELOG ADDENDUM

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-08-27 | Added a cited Edu-OS build-to-test-gate-to-deploy worked example; no new rule introduced. | Engineering / ctopod |
