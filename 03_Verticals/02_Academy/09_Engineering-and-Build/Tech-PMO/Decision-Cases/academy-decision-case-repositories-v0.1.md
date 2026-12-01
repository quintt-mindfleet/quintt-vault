---
title: "Academy Decision Case — API repository placement and change control"
version: "0.1"
status: draft
---

# API repository placement and change control

> **Current decision update:** D-606 selects the API inside Platform initially; future extraction needs deliberate approval. [[academy-api-platform-repository-decision-v1.0|Decision]].

**Decision-preparation draft, not a decision or implementation authority.** The stated recommendation is for review, not an approved default. Controlled sources and later amendments prevail. Examples are synthetic and unexecuted; dates, amounts and actors are illustrative. Business choices need the authorised decision-maker, and privacy/legal matters require appropriate qualified input. No package, provider, development, product test or release is authorised.

## Existing direction and question
The approved logical Platform tree includes `apps/api`, `apps/workers`, shared contracts and reusable Auth/Persona modules. Platform and Infra are the two approved independent repositories, vault separate. A separate API repository remains unresolved; these folders do not by themselves prescribe deployment topology.

**Recommendation for Founder review:** keep the API in the Platform repository initially and revisit extraction only when a concrete independently owned lifecycle, security boundary or team need justifies its cross-repository overhead. This is a proposed decision, not an assertion that the separate-repository question has already been resolved.

| Alternative | Benefits | Costs / constraints |
|---|---|---|
| `apps/api` inside Platform (recommended) | One versioned change can coordinate contracts, modules, tests and migrations; fewer local workflows for the reported Intel Mac. | Still requires logical ownership, least privilege and modular dependency checks; one repo does not grant access to all data. |
| Separate API repository | Can support separate ownership and release/access controls. | Needs explicit contract versioning, compatibility coordination, multiple CI pipelines and cross-repository rollout. It is a material change to the current direction and needs approval. |
| Split into multiple services/repositories immediately | Separate scaling/deployment possible in some cases. | More operations and partial-failure complexity; not required by approved modular application. |

**Decision owner/dependencies:** Founder after review of ownership and release trade-offs; technical/security input on boundaries. Preserve old MVP repositories; no new repository is created now. Routine fixes do not automatically need an ADR, but approved architecture or repository changes require the agreed controlled process. The umbrella path and local tools are Founder-reported, not verified.
