---
title: "Academy Dependency Plan — Workspace, package ownership and release hygiene"
version: "0.1"
status: draft
---

# Workspace, package ownership and release hygiene

**Decision preparation only.** [[academy-technical-options-batch-v0.1|Existing options]], [[academy-tech-dependency-candidate-register-v0.1|candidate metadata]], [[academy-retrieval-design-batch-v0.1|retrieval design]] and controlled requirements apply. Recommendations are comparison baselines, not approved technology, a version pin, a deployment, an installed dependency or authorisation to develop. No product tests or benchmarks have run. Verify compatibility, current support, security, legal terms and actual operating cost before selection.

## Proposed repository workspace
The already approved repositories are Platform and Infra, with vault separate and local `Quint-Academy` umbrella not itself assumed to be a Git repo. Recommend evaluating **one Platform workspace and one reviewed lockfile** with declared app/module/package boundaries; compare separate lockfiles if independent release or dependency isolation materially benefits. `apps/api` and `apps/workers` consume shared contracts; reusable Auth and Persona stay modules, not automatically separately deployed services. Infra has its own toolchain and lifecycle. [[academy-api-platform-repository-decision-v1.0|D-606]] keeps the API in Platform initially; future extraction needs separate approval.

| Dependency group | Intended ownership / dependency direction | Review gate |
|---|---|---|
| Apps | API and workers depend on versioned contracts and domain interfaces; must not directly couple to unrelated module tables. | Boundary/import and negative authorisation checks. |
| Domain modules | Each owns its data, operations, events and allowed queries; no shared package imports domain internals. | Ownership and cycle analysis, contract versioning. |
| Shared packages | Schema, safe utilities and limited infrastructure adapters; no policy bypass or hidden business authority. | Minimise dependency surface; changes review all consumers. |
| Database and migrations | Reviewed SQL, migration runner and isolated roles. | Transaction, privilege and rollback/forward-repair evidence. |
| Test/tooling | Synthetic fixtures and purpose-specific tools, separate from runtime where possible. | CI/Intel compatibility and no accidental sensitive data. |
| Infra | Environment definitions and independently controlled tools, providers and policy. | Infrastructure design after build requirements, separate release and credentials. |

Before authorising package selection capture exact package/version and source integrity, owners, runtime/peer/OS requirements, licences, known vulnerabilities and transitive dependencies. Use a lockfile and immutable install strategy appropriate to chosen tool; review scripts executed during installation, update cadence, provenance and emergency security fixes. Generate a software inventory where feasible and review it; no scanner or policy is selected here. Remove or replace abandoned/unmaintained dependencies via the agreed change process. Never commit credentials, real learner data or local database state.

**Open:** workspace manager, exact dependency graph and pins, licences, vulnerability acceptance authority, repository protection and CI identity. **Unexecuted:** tampered dependency, unexpected install script, incompatible peer update and leaked secret checks.
