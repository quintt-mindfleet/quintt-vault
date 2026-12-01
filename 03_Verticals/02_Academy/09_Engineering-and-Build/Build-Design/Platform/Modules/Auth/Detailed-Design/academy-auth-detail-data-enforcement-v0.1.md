---
title: "Academy Auth Detailed Design — Independent resource and database enforcement"
version: "0.1"
status: draft
---

# Independent resource and database enforcement

**Focused working design for BD-M01 / Auth.** Sources: [[academy-build-postgres-ownership-enforcement-v0.1]]; [[academy-technical-options-data-access-v0.1]]; [[academy-non-frontend-authoring-workflow-decision-v1.0|D-589]] records the Founder’s authoring direction. [[academy-authorization-architecture-v1.6|Locked Authorization v1.6]] and other applicable controlled authorities prevail.

## Design objective
The initial Platform uses one PostgreSQL database with module-owned records and restricted access. For protected data, policy must hold at the database boundary as well as API, worker, object/file and tool boundaries. Folder names, client filters, UI concealment and persona prompts are not security controls.

## Proposed enforcement responsibilities
1. Establish a trusted actor/context channel from the application to a narrowly privileged database execution path; untrusted client or model inputs must not set privileged policy context. Decide exact context propagation only after a threat model and selected data-access design.
2. Define per-module ownership and the permissible cross-module interfaces; direct cross-module writes or unrestricted owner credentials must not become a default. Separately protect files/object references and delegated tools; a DB policy does not automatically secure these paths.
3. Design migration, worker and service roles, pool reuse/reset, security-definer functions, owner, superuser and BYPASSRLS paths explicitly. Do not assume row-level policy protects privileged roles without separately verified controls.
4. Treat missing context or policy service failure as no permission for the protected operation. Recovery and audit of privileged access require the approved authority and protected evidence, not ad hoc bypass.

## Review criteria and unresolved decisions
Future synthetic direct DB, pooled connection reuse, worker, privilege bypass, file URL and delegated-tool tests must record actual role/configuration, expected and observed outcomes. No SQL, schema, data role, RLS policy, migration tool or test has been approved or executed. **Needs decision:** physical schema, trusted context and RLS implementation, credentials and emergency procedure.

## Scope and safety

No physical schema, provider, code, repository, policy grant or real data processing is approved by this draft. Candidate checks are unexecuted; Founder approval of the completed Tech PMO remains required before development in a separate chat, and release remains separate.
