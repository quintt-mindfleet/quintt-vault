---
title: "Academy Build Design — API runtime and language decision preparation"
version: "0.1"
status: draft
---

# API runtime and language decision preparation

> **Decision-preparation draft, not an approved stack, package selection or development authority.** Applies [[academy-record-integrity-design-packs-approval-v1.0|D-563]] at its stated scope. Previously approved Academy requirements and later controlled amendments remain authoritative.

## Decision to make

Recommend **TypeScript on a supported Node.js runtime, with Fastify as an API candidate**, for the approved modular platform. A single primary language can simplify a solo-founder workflow and typed contracts shared with the frontend. An alternative is Python/FastAPI, which may suit some AI tooling but creates a two-language handoff if the frontend remains JavaScript/TypeScript. A separate AI service is not required by either choice. This is a **recommendation, not an approved stack or installation**.

| Criterion | TypeScript + Fastify candidate | Python + FastAPI alternative |
|---|---|---|
| Contract discipline | Shared TypeScript types are convenient, but do not validate or authorise runtime input automatically. | Validation and OpenAPI tooling are available, but clients still need their own generated or reviewed contracts. |
| Persona and model support | Verify required provider SDKs, streaming, local tooling and security per task. | Verify the same requirements and any additional language integration cost. |
| Developer workflow | One primary app language may reduce tooling burden. | Two languages may be justified by real capability and staffing needs. |
| Safety | Both must enforce server-side and independent DB/file/tool policy; framework choice does not supply authorisation. | Same. |

Before selection verify compatibility and support policy with the Founder's Intel Mac and proposed runtime versions; package licence, maintenance, provider SDKs, streaming, accessibility of errors and costs; and protected-data/India processing constraints. Do not assume a framework solves audit, idempotency, multi-tenant isolation or external-effect reliability. Deliver concrete routes, payload and operation mapping after choice; retain [[academy-build-api-operation-envelope-matrix-v0.1|semantic operation matrix]] as input. No version, API protocol, infrastructure, production provider, code or release is approved here.
