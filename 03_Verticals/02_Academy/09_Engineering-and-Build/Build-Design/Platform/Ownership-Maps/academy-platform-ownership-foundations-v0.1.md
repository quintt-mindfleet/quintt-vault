---
title: "Academy Platform Ownership Map — Packages, data, tests and tooling"
version: "0.1"
status: draft
---

# Packages, data, tests and tooling

**Proposed responsibility map**, not a code tree creation instruction. Sources: [[academy-local-design-batch-v0.1]]; [[academy-quality-requirements-batch-v0.1]]; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope only. Approved logical repository structure and controlled decisions prevail.

| Approved location / boundary | Candidate responsibility | Must not infer | Open design or future verification |
|---|---|---|---|
| `packages/contracts` / `packages/shared` | Versioned inter-module contracts and carefully scoped reusable utilities. | Shared types do not validate untrusted input or grant access; shared utilities must not bypass ownership. | Actual dependency manifest, versioning and package boundaries remain to be approved. |
| `database/migrations` / `database/development` | Reviewed migration and synthetic local-data design after physical decisions and green flag. | No SQL/role/schema selected; never assume ability to modify an existing PostgreSQL service. | Record physical owner, policy and independent enforcement before executing future migrations. |
| `tests/integration` / `tests/end-to-end` | Later store approved integration/journey verification with synthetic fixtures and reproducible evidence. | Candidate scenarios are unexecuted; a passing UI check does not prove direct DB, file or tool isolation. | Select tools/environments and record actual revisions, expected/observed results and reviewer later. |
| `tooling/local` / `docs` / `.github` | Later contain approved local workflow, maintainable engineering documentation and repository automation. | No commands, credentials, packages, repository or CI are created by this draft; keep vault separate. | Founder’s Intel Mac and supplied path are unverified; old MVP repositories remain untouched. |

## Boundary

Locations are logical placements in the proposed Platform repository, not claims that code, services or folders currently exist. A folder is not a security boundary, separate deployment or standalone repository. Exact internal files, contracts, schema, versions, policies and test cases need approval; no development, test execution or data use is authorised.
