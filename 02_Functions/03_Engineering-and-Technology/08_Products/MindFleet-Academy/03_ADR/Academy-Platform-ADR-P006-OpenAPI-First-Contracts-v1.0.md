---
title: "Academy Platform ADR P-006 — OpenAPI-First Contracts & Swagger"
doc_type: ADR
id: ADR-P-006
status: Accepted
version: v1.0
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "HTTP contract source-of-truth, codegen, API documentation (Swagger UI), and CI contract-validation across the 5 repos"
related:
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-API-Backend-Spec-v1.0]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# ADR P-006 — OpenAPI-First Contracts & Swagger
## Status
Accepted (v1.0). Founder-ruled 2026-06-03.
## Context
SPEC-CR-001 already designates L1 = OpenAPI 3.1 as the HTTP contract layer for all
inter-repo service contracts across the 5-repo Phase-1 surface (ADR P-004). However,
the workflow around it was never decided: whether `openapi.yaml` is the single source
of truth, where it lives, whether Swagger UI is served, whether types and clients are
generated from it, or how spec↔implementation drift is prevented.

Without this ruling, "OpenAPI" is a tag, not a practice. Hand-maintained
`@academy/contracts` types drift from the prose specs, there are no live interactive
docs, and the implementation can silently diverge from the contract. The Contract
Registry names L1/L2 layers but does not operationalise them. This ADR operationalises
the L1/L2 layers SPEC-CR-001 already named.
## Decision
**OpenAPI-first (contract-first) development across the 5-repo surface.**

**AP6.1 — SSOT & placement.** A single `openapi.yaml` is the source of truth for all
HTTP contracts. It is owned by and versioned in `@academy/contracts` (platform-owned,
ADR P-004). Prose specs (SPEC-AP-001, SPEC-AE-001) remain the design, behaviour, and
rationale layer; the yaml is the literal machine-readable contract. On conflict: the
yaml is authoritative for shape; the prose spec is authoritative for behaviour.

**AP6.2 — Codegen.** From the yaml, generate TypeScript types + a typed client
(consumed by academy-frontend) and server validators / route stubs (consumed by
academy-api). Generated types supersede hand-written `@academy/contracts` types where
coverage exists — making L1→L2 drift structurally impossible. The C8 shared types
(AssessmentItem, Citation, ErrorEnvelope, and peer types) migrate into the yaml's
`components/schemas` and are generated from there, replacing any hand-written
equivalents.

**AP6.3 — Swagger UI.** Swagger UI is served from the yaml. Dev and staging: always
on. Production: gated behind admin auth or disabled — the full API surface is not
publicly enumerable in production.

**AP6.4 — CI guard.** academy-infra CI lints and validates the yaml and runs
contract-conformance tests (implementation vs spec). Drift fails the build. This folds
into the infra contract-tests lane (ADR P-004).

**AP6.5 — Internal contracts too.** Service-to-service HTTP (C2 api→tutor, and any
future internal HTTP contracts) is expressed in OpenAPI as well — one contract language
and one toolchain across internal and external surfaces. Internal Swagger UI may be a
separate instance.
## Rationale
Contract-first development is the standard practice for keeping a multi-repo API
surface coherent with a small team: the contract is authored once, consumed
symmetrically, and enforced mechanically. Generated types eliminate the entire class
of integration bugs caused by L1→L2 drift. Swagger UI served from the SSOT yaml
gives the team (and future integration partners) live, accurate documentation at zero
maintenance cost — it cannot drift because it renders from the authoritative file.
CI validation converts spec↔implementation drift from a production surprise into a
build failure.

This ADR operationalises the L1/L2 format model SPEC-CR-001 already named (L1 =
OpenAPI 3.1, L2 = `@academy/contracts` shared types). It does not change what is
contracted; it changes how that contract is owned, enforced, and surfaced.
## Consequences
- `@academy/contracts` gains the `openapi.yaml` and a codegen step; it becomes the
  contract SSOT, not merely a types package.
- academy-api implements against generated server validators/route stubs; manual type
  definitions are retired where codegen covers them.
- academy-frontend consumes the generated typed client; manual API call construction
  is retired where the client covers it.
- academy-infra CI gains yaml-lint + contract-conformance test jobs; any drift between
  the yaml and the implementation fails the build.
- SPEC-CR-001 receives a note at the L1 layer definition recording this ADR's
  operationalisation of the OpenAPI SSOT, codegen, Swagger UI, and CI conformance.
- The prose specs (SPEC-AP-001, SPEC-AE-001) do not change — they map to the yaml;
  the yaml is their machine-readable projection.
- Swagger UI hosting (dev-on / prod-gated) is an infra and deploy concern governed
  in academy-infra; this ADR states the policy.

Risk: codegen tooling (openapi-typescript, oapi-codegen equivalent) adds build
infrastructure overhead. Mitigated by the academy-infra team owning it as part of
the contract-tests lane — no per-repo setup required.
## Alternatives considered
**Hand-written `@academy/contracts` types (no codegen)** — REJECTED. The L1/L2
split becomes a manual discipline that drifts under delivery pressure. Every schema
update requires a coordinated hand-edit across multiple files; divergence is a
matter of when, not if.

**Code-first (generate the yaml from api code)** — REJECTED. Couples the contract
to one repo (academy-api) and makes the yaml an implementation artefact rather than
a repo-neutral contract. The yaml must be consumed symmetrically by academy-frontend,
academy-api, and the infra test harness; code-first breaks that symmetry.

**No Swagger UI (Postman collection or static docs)** — REJECTED. Swagger UI
rendered from the SSOT yaml is live and costs nothing to maintain. Static docs or
Postman collections drift the moment the yaml changes. The yaml is already the SSOT;
serving it as interactive docs is a zero-marginal-cost win.
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-03 | Accepted. OpenAPI-first: openapi.yaml SSOT in @academy/contracts (AP6.1); codegen of types/client/server stubs, C8 types migrate to components/schemas (AP6.2); Swagger UI dev-on/prod-gated (AP6.3); academy-infra CI lint + contract-conformance, drift=build-fail (AP6.4); internal C2 contracts in OpenAPI too (AP6.5). Founder-ruled. | Anand Ganesan (Founder & MD) |
