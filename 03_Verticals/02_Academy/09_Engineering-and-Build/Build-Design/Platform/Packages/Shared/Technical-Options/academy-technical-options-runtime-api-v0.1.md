---
title: "Academy Technical Options — Runtime and API framework"
version: "0.1"
status: draft
---

# Runtime and API framework

> **Current decision update:** [[academy-api-platform-repository-decision-v1.0|D-606]] decides the API remains inside Platform initially. Earlier open-status language below is historical; later extraction needs a separate decision.

**Decision-preparation draft** for DT-02, DT-03, DT-06; expands [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] and [[academy-tech-dependency-candidate-register-v0.1|candidate dependency register]]. Comparisons are logical trade-offs, not verified vendor claims or selected products. Existing approved decisions and locked ADRs prevail.

| Option | Potential benefit | Cost or risk to evaluate |
|---|---|---|
| TypeScript/Node with a focused HTTP framework | Shared typed contracts across web/API/workers; one language for much application work. | Shared types do not validate untrusted inputs; runtime lifecycle, framework support and dependencies must be checked. |
| TypeScript/Node with a more batteries-included framework | More prescribed organisation and integrations may help a larger team. | Additional abstractions and dependency surface; verify module boundary and policy transparency. |
| Separate language/runtime for API | Could fit specific team capability or domain needs. | Extra toolchains and contract generation; increases local and operational complexity. |

**Provisional evaluation direction:** prefer the simplest maintainable modular API that meets the full scope and team capability; use typed, versioned boundary contracts and explicit server-side validation/authorisation. Node/TypeScript and Fastify are candidates, not a decision. Persona and auth remain logically reusable Platform modules, not separate repositories or independent services by default.

**Evidence before choosing:** current supported runtime and library lifecycles; Mac Intel/Tahoe and CI/container compatibility; input validation and error contract; worker compatibility; observability/redaction; licence, vulnerability and transitive dependency review; build/recovery cost. Test synthetic request, revoked access and pooled context after authorisation. No benchmarks have been run.

**Dependencies / hold:** identity/policy and database enforcement design precede protected endpoints; choose and document runtime and package pins together, not from registry latest alone. API separate-repository question remains unanswered; this comparison does not alter the approved initial `apps/api` structure.

## Approval boundary

Before selection, record the actual option versions, supported environments, evidence/date, trade-offs, costs, security/privacy, deciding authority, affected sources and controlled ADR or amendment as applicable. This brief authorises no installation, data use, development, testing, infrastructure or release.
