---
title: Technical Standards and Practices v1.0.1
type: sop
status: locked
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-08-15
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - pmopod
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[SOP-Template-v1.0]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[8-Layer-Architecture]]"
  - "[[Build-Discipline-Framework-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Technical-Standards/Technical-Standards-and-Practices-v1.0.1.md
tags: [sop, engineering, technical-standards, coding, documentation, security, api, data-model, ratify-pending, v1.0.1]
---

# Technical Standards and Practices v1.0.1

> The codified engineering standards for Quintuple Technology — coding, documentation, security, API, and
> data-model. Authored against [[SOP-Template-v1.0]] as a §6.1 P0 child of [[Engineering-and-Technology-Blueprint-v1.0]].
> Stack-specific values are tagged `[RATIFY: <value>]` pending Founder/Mano ratification; the standard is
> complete and lockable with tags in place.

---

## §1 — PURPOSE & PARENT

**Purpose:** Codifies the engineering standards every Quintuple build adheres to, so quality is enforced by
documented standard rather than by Mano's per-review judgment — the externalisation of Engineering's tacit
standards into compounding institutional doctrine (the C in I = MC² for Engineering).
**Parent blueprint:** `[[Engineering-and-Technology-Blueprint-v1.0]]` — this document is its §6.1 P0 child.
**Owner:** Engineering function (Mano, Engineering Architect) + ctopod (institutional-memory holder).
When this document conflicts with the parent blueprint, the parent wins.

---

## §2 — SCOPE

### 2.1 In Scope
1. **Coding standards** — language conventions, style, structure, linting, formatting across the Quintuple stack.
2. **Documentation standards** — code-level, repo-level, and ADR documentation requirements.
3. **Security practices** — secrets handling, dependency hygiene, access control at the code layer.
4. **API conventions** — design, versioning, error-handling, contract discipline for internal and tenant-facing APIs.
5. **Data-model standards** — schema conventions, migration discipline, and the vector-memory schema boundary.

### 2.2 Out of Scope
1. CI/CD, testing, release protocol, technical-debt governance — governed by [[Build-Discipline-Framework-v1.0]].
2. Infrastructure/hardware and inference-runtime selection — governed by AI-ML-Infrastructure-Architecture (P1).
3. Security *architecture* (pen-testing, compliance engineering) — governed by Engineering-Security-Framework (P2, with legalpod).
4. Product roadmap and prioritisation — owned by [[pmopod]] / [[masterpod]].

---

## §3 — STANDARDS

> The substantive core. Five standard domains. Each is a hard rule unless marked guidance. Stack-specific
> values carry `[RATIFY]` tags. All five domains are bound by the [[8-Layer-Architecture]] and
> [[MindFleet-Architecture-Rules-v1.0]] where those apply.

### 3.1 Coding Standards

**Languages (current stack):** TypeScript/Node.js (application + services), Python (optimisation — OR-Tools), React (frontend). `[RATIFY: TypeScript ≥5.x, Node ≥20 LTS, Python ≥3.11]`
**Style & formatting:** enforced by tooling, not by review. `[RATIFY: ESLint + Prettier, shared base config in a quintuple-config package; Python: Ruff + Black]`. Formatting is non-negotiable and auto-applied on commit (see Build-Discipline pre-commit hooks).
**Structure:** feature-oriented module structure; no file exceeds `[RATIFY: 400 lines]` without a documented reason; functions single-responsibility.
**Naming:** `[RATIFY: camelCase variables/functions, PascalCase types/components, kebab-case files, SCREAMING_SNAKE constants]`.
**Type discipline:** strict mode on; `any` requires an inline justification comment. `[RATIFY: tsconfig strict: true, noImplicitAny: true]`.
**Determinism rule (canon):** per [[MindFleet-Architecture-Rules-v1.0]], the deterministic core is non-negotiable — intelligence layers on top of governed execution, never the reverse. Code that places non-deterministic AI calls inside a deterministic execution path is a Tier-1 architectural defect.

### 3.2 Documentation Standards

**Code-level:** every exported function/module carries a docstring stating purpose, inputs, outputs, and side-effects. Tier-3 documentation debt per Blueprint §5.5 governs staleness.
**Repo-level:** every repo carries a `README` (setup, run, test) and an `AGENTS.md`-equivalent build-instruction file for agent-assisted work. `[RATIFY: README + CONTRIBUTING + AGENTS.md per repo]`.
**ADR discipline (canon):** every architectural decision is committed as an ADR — context, options considered, decision, consequences — to `01_Canonical/Architecture/` (canonical) or `02_Functions/03_Engineering-and-Technology/` (function-level), per Blueprint §5.1 step 5. An undocumented architectural decision is a defect at both producer and reviewer (Blueprint §5.5).
**Vault linkage:** engineering documentation that constitutes doctrine is committed to the vault and carries compliant frontmatter per [[Vault-Master-Architecture-v1.2]] §8 — it is not left in code comments alone.

### 3.3 Security Practices (code layer)

**Secrets:** never committed to source. `[RATIFY: secrets via environment + a managed secrets store — Doppler or 1Password Secrets Automation; Supabase service keys never client-side]`. A hard-coded credential is a Tier-2 build defect (Blueprint §5.5) and blocks merge.
**Dependency hygiene:** lockfiles committed; automated vulnerability scanning on dependencies. `[RATIFY: npm audit / pip-audit in CI; Dependabot or Renovate for updates]`.
**Access control (code layer):** least-privilege; Supabase Row-Level Security enforced on all tenant-scoped tables (per Distributor-OS-Data-Model-and-RLS canon). `[RATIFY: RLS mandatory on every tenant table; no service-role key in application runtime]`.
**Audit (canon):** per [[MindFleet-Architecture-Rules-v1.0]] Rule 1, the immutable audit log is a hard requirement — code that performs a consequential action without emitting an audit event is non-compliant.
**Governance boundary:** code does not bypass the v1.0 Human-in-the-Loop constraints defined in persona charters (e.g., no auto-merge/auto-deploy path that circumvents [[MindFleet-Architecture-Rules-v1.0]] Rule 2).

### 3.4 API Conventions

**Design:** `[RATIFY: REST for tenant-facing; typed RPC (tRPC) or internal contracts for service-to-service]`. Consistency within a surface over cross-surface uniformity.
**Versioning:** explicit, never breaking silently. `[RATIFY: URI versioning /v1/ for external APIs; semver for internal contract packages]`.
**Error handling:** structured error responses with a stable error-code taxonomy; never leak stack traces or internal detail to tenant-facing responses.
**Contract discipline:** an API contract change follows the same Build-to-Blueprint discipline — contract is the spec, implementation conforms; breaking changes require a version increment and a migration note.
**Tenant isolation:** every tenant-facing endpoint is RLS-scoped and tenant-context-validated (per §3.3 access control).

### 3.5 Data-Model Standards

**Database:** PostgreSQL via Supabase (Distributor OS substrate). `[RATIFY: Supabase/PostgreSQL as the relational substrate]`.
**Schema conventions:** `[RATIFY: snake_case tables/columns, plural table names, UUID primary keys, created_at/updated_at on every table, soft-delete via deleted_at where audit requires]`.
**Migration discipline:** all schema changes via committed, reversible migrations — never manual production edits. `[RATIFY: Supabase migrations / a migration tool with up+down]`. A manual production schema edit is a Tier-1 defect.
**Push cadence (standing rule):** `git push` to the repo's remote at the end of every completed packet — not deferred to session boundaries, not batched. Rationale: AP-S8 (2026-08-15) found three of three touched code repos (academy-frontend, academy-api, academy-platform) with remotes stale or unpushed as far back as 2026-08-12/13, each discovered only when a cross-repo operation forced a fetch-and-compare. All were resolved as clean fast-forwards with nothing lost — but the pattern being three-for-three indicates it was never happening as routine practice, not an isolated incident. A `git push` after every packet closes this gap structurally rather than relying on it being caught incidentally.
**Vector-memory schema boundary (canon):** the persona-memory vector schema is governed by [[Vector-Memory-Architecture-ADR-v1.0]] (locked) — the relational data model does not duplicate or contradict the Qdrant schema; the boundary between relational state and vector memory is explicit. A data model that does not support the multi-model persona-memory pattern is a Tier-1 architectural defect (Blueprint §5.5 example).
**Tenant data (DPDPA):** personal data columns are classified and handled per the [[AI-Governance-Framework-v1.0]] §6 DPDPA framework; retention and erasure are schema-supported.

---

## §4 — PROCEDURE / OPERATING SEQUENCE

This is a standards document (framework shape), not a step-sequence SOP — §3 is the governing core. The
operating sequence for *applying* the standards is:

1. **At authoring time:** the engineer writes to the §3 standards; tooling (§3.1) auto-enforces style/format.
2. **At review time:** Mano (or ctopod in Advisory Mode, surfacing the relevant standard) checks against §3; a deviation is either corrected or recorded as classified technical debt (Blueprint §5.5).
3. **At decision time:** any standard *change* is an ADR (§3.2) and a minor amendment to this document (§7).
4. **At onboarding:** this document is required reading; ctopod serves it on standards queries (Advisory Mode).

---

## §5 — ROLES & HITL

| Role | Responsibility |
|---|---|
| **Mano (Engineering Architect)** | Owns the standards; approves deviations and debt classifications; sole human authority on standard changes pending an L2 hire. |
| **ctopod** | Holds and surfaces the standards (Advisory Mode); flags violations as technical risk; does not enforce autonomously. |
| **Engineers (Hema, Hari, future)** | Adhere to §3; raise deviations explicitly. |

**HITL:** per [[MindFleet-Architecture-Rules-v1.0]] Rule 2 and ctopod charter §4 — ctopod recommends and flags; it does not auto-correct code or auto-approve deviations. Mano reviews.

---

## §6 — COMPLIANCE & EXCEPTIONS

**Verification:** style/format compliance is machine-enforced (tooling, §3.1) — non-compliant code does not merge (gate lives in [[Build-Discipline-Framework-v1.0]]). Standards not machine-checkable are verified at review.
**Exceptions:** a deviation from a §3 standard is permitted only when recorded — as a classified technical-debt entry (Tier 1/2/3 per Blueprint §5.5) with a documented reason and, for Tier 1, a committed remediation plan. An *undocumented* deviation is itself a defect.
**Audit:** standard-change decisions and granted exceptions are logged to `07_Operations/Decision-Log/`; architectural ones additionally as ADRs (Rule 1 immutable audit log).

---

## §7 — VERSION CONTROL & AMENDMENT

| Increment | Trigger |
|---|---|
| **Minor (v1.x)** | A standard added/refined; a `[RATIFY]` tag ratified into a fixed value; a new tool adopted within an existing domain. |
| **Major (v2.0+)** | A standard domain added/removed; the language stack materially changed; the deterministic-core principle restructured. |

**Amendment authority:** Mano co-authors §3 standard changes; Founder approves. `[RATIFY]` ratifications are minor amendments (Mano sets the value; Founder confirms). **Archive discipline:** superseded versions to `09_Archive/Superseded-Versions/` per [[Vault-Master-Architecture-v1.2]]; never deleted.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-08-15 | Locked-doc patch-bump v1.0 → v1.0.1: added §3.5 **Push cadence** standing rule — `git push` to remote at the end of every completed packet (not session-batched), closing the three-for-three stale-remote pattern found in AP-S8 (2026-08-15). Authority: masterpod clearance (D-2026-08-15-vault-git-hygiene-AP-S8). v1.0 archived (Technical-Standards-and-Practices-v1.0-superseded-2026-08-15); inbound wikilinks swept to v1.0.1. | ctopod (Engineering) |
| v1.0 | 2026-05-27 | Locked at architect-ratified defaults. `[RATIFY]` tags preserved as audit markers per W2 Part 2 §2.1(c) — executing team tunes via v1.x amendment. | Founder via Cowork |
| v1.0-draft | 2026-05-27 | Initial Technical Standards authored against [[SOP-Template-v1.0]] as §6.1 P0 child of [[Engineering-and-Technology-Blueprint-v1.0]]. Five standard domains (coding, documentation, security, API, data-model) as §3 subsections. Stack-specifics tagged `[RATIFY]`, anchored to the known Distributor OS stack (TS/Node, Python OR-Tools, Supabase/PostgreSQL, React) where the canon provides it and standard practice where it does not. Canon bindings: deterministic-core, ADR discipline, Rule 1 audit log, Vector-Memory schema boundary. | Founder + Mano + AI Chief Architect |

---

*One standard, machine-enforced where possible, externalised into doctrine. The deterministic core is*
*non-negotiable; intelligence layers on top of governed execution, never the reverse.*
