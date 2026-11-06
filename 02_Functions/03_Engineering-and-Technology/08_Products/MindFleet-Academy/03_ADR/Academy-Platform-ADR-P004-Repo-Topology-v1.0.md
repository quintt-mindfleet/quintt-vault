---
title: "Academy Platform ADR P-004 — Repository Topology"
doc_type: ADR
id: ADR-P-004
status: Accepted
version: v1.0
date: 2026-06-02
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG)"
agent_scope: internal-exclude
supersedes: "Step-3 Handoff §6 — proposed 9-repo topology (unlocked)"
related:
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[MindFleet-Academy-Platform-Programme-Charter-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# ADR P-004 — Repository Topology
## Status
Accepted (v1.0). Founder-confirmed 2026-06-02. Supersedes the proposed 9-repo
topology in the Step-3 Handoff §6, which was never locked.
## Context
The platform build-spec wave (3.3.B → 3.3.G) is gated on a repository-topology
decision. The handoff proposed nine repos (frontend, api, tutor, corpus,
platform, infra, qa, command, admin). Two questions required resolution before
lock: (1) is nine the right count for a ~5-engineer, pre-launch team, and
(2) which boundaries genuinely earn separation.
Evidence (Cowork recon, 2026-06-02):
- Distributor OS — the production precedent at 220+ shops — runs EIGHT repos,
  layer-per-repo: frontend, api, routing, ai, platform, staff, infra, qa.
- Distributor has NO command repo and NO corpus repo. The proposed Academy
  "9" was a fresh re-derivation that invented `corpus` and `command` and split
  `admin` out — none inherited from precedent.
- Distributor's evolution history (start count, splits/merges) is undocumented;
  its 8 is a production steady-state, not a confirmed greenfield starting point.
- The Academy PMO (Charter + Tracker, AP-001..034) is repo-count-agnostic;
  no WBS task or workstream references repo names. Right-sizing costs zero rework.
## Decision
Five Phase-1 platform repositories:
| # | Repo | Owns | Absorbs | Distributor analog |
|---|------|------|---------|--------------------|
| 1 | academy-frontend | Student UI (React 19 / TanStack / CF Workers): module nav, Tutor chat, assessment delivery, certificates, gamification | — | frontend |
| 2 | academy-api | Application backend: enrollment, modules, progress, mastery gating, Assessment Engine (apparatus consumer), certificates, escalation queue, gamification | — | api |
| 3 | academy-tutor | The moat: LiteLLM gateway, Brain (Bedrock), Eyes (retrieval), per-turn Governance Cycle runtime, abstention/citation/audit | — | ai |
| 4 | academy-platform | Foundation: Supabase auth, tenant context, RLS, data model + migrations, audit substrate | corpus dual-ingest (/ingest); @academy/contracts package; command-centre isolated cross-tenant read-path (service-role views in migrations) | platform |
| 5 | academy-infra | Reliability: Cloudflare/Supabase deploy, CI/CD, observability (Langfuse/Metabase), RAGAS CI gate, runbooks, E2E harness; deploys the thin command-centre dashboard/aggregation layer | qa test-plumbing (contract tests + E2E) | infra (+qa) |
Phase-2 seam: `academy-admin` (customer trainer/college portal, tenant-scoped,
RLS-bounded) — contracts provisioned Day-0, code deferred to Phase 2.
Out of scope: `routing` (no async worker-pool need in Phase 1).
Orthogonal: the content vault repo (quintt-mindfleet/quintt-vault) is the
canon source-of-truth, not a platform runtime repo.
## Folded concerns — isolation preserved by design, not by repo
- corpus → academy-platform `/ingest`: batch producer writing to platform-owned
  tables (pgvector C3 + assessment tables). The Two-Consumer Split is preserved
  as a write-path module boundary (/ingest/canon → RAG; /ingest/apparatus →
  assessment), with leakage-grep + MANIFEST as data-integrity guards. It was a
  write-path separation, never a deploy separation; corpus is a job, not a service.
- command → academy-platform read-path + academy-infra dashboards: trust
  isolation is enforced by RLS + an audited, Quintuple-only service-role read
  path designed into migration 1 — never by a git boundary. Phase-1 surface =
  Metabase/Langfuse + a thin aggregation layer deployed from infra. Distributor
  runs production multi-tenant ops with no command repo, confirming none is needed.
- contracts → academy-platform `@academy/contracts` package: neutral foundation
  that every surface already imports, resolving contract ownership without a repo.
  Contract tests and E2E live in academy-infra.
## Day-0 scale provisions — all survive the consolidation
| Provision | Lives in (post-consolidation) | Changed? |
|-----------|-------------------------------|----------|
| tenant_id + RLS on every table | academy-platform (migration 1) | no |
| LiteLLM as the only inference path | academy-tutor | no |
| Dual-ingest separation | academy-platform /ingest module boundary | repo→module; logic intact |
| Immutable audit substrate | academy-platform | no |
| Command cross-tenant isolated read path | academy-platform migrations + infra dashboards | no — RLS + service-role, not the repo |
| Structured assessment item schema | academy-platform schema + @academy/contracts | no |
| RAGAS eval gate in CI | academy-infra, wired to tutor/corpus paths | no |
| Phase-2 admin seam | @academy/contracts, Day-0 | no |
## Binding constraint on 3.3.C (Data Model & RLS)
Folding the command-centre read-path into academy-platform RAISES the bar on
3.3.C. The cross-tenant superuser path MUST be a controlled, audited,
Quintuple-only service-role lane, designed into the first migration, never
reachable from any customer surface. Co-location with the data layer makes this
discipline mandatory, not optional. 3.3.C must specify and test this isolation.
## Distributor-OS alignment
The 5 map 1:1 onto Distributor's frontend/api/ai/platform/infra. The repo
structure embodies the 8-Layer Architecture at the scale Phase 1 actually has —
dropping the layers Phase 1 lacks (routing/staff) and not inventing repos the
precedent never needed (command/corpus).
## Growth path (start lean, split at maturity)
Distributor's 8 is a maturity destination reached by iteration, not a greenfield
start. academy-infra and the folded qa test-plumbing are explicitly earmarked to
split into a standalone academy-qa repo as contract surfaces and IaC volume grow
toward the house 8-repo steady-state. Folding-now-splitting-later is cheap and
reversible; the reverse is not.
## Deferred sub-decision (DSD-P004-01)
Whether to split qa out now (→ 6 repos, strict Distributor consistency) or keep
it folded into infra (→ 5, this ADR's working default) is deferred to CTO
(engineering-cadence call). Default stands at 5 until ratified otherwise; a
qa split is a non-breaking addition requiring only a version bump to this ADR.
## Consequences
Positive: inter-repo contract surfaces reduce from ~12-15 pairwise to 4 that
matter (frontend↔api, api↔tutor, command↔platform cross-tenant read,
@academy/contracts); ~1.0 repos/engineer; zero PMO rework; the Contract Registry
ceases to be a systemic single point of failure.
Risk: academy-platform is the busiest repo (foundation + ingest + contracts +
command read-path) — mitigated by enforced internal module boundaries.
Risk: command isolation now rests on migration discipline rather than physical
repo separation — mitigated by the binding 3.3.C constraint above.
## Alternatives considered
- 9 repos (rejected): invented corpus + command without precedent; ~1.8
  repos/engineer; Contract Registry as a load-bearing SPOF for a 5-person team.
- 4 repos, merge api+platform (rejected as default): lowest overhead but couples
  a stable data foundation to fast-changing application logic. Valid lean option;
  not chosen to keep the foundation isolated.
## Impact on build sequence
None adverse. 3.3.B defines contracts between responsibilities (unchanged);
consolidation only repackages where contracts live and shrinks their count.
3.3.D per-repo specs go from ×8/×9 to ×5 (frontend, api, tutor, platform, infra).
3.3.C inherits the binding command-isolation constraint above.
