---
title: "Academy — Trusted identity and operation context"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-infrastructure-identity-context-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-identity-context-v1.0.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Trusted identity and operation context

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-component-spec-identity-context-v1.0]]; [[academy-postgresql-enforcement-policy-design-v1.2]] §1–3; [[academy-contract-design-identity-policy-v1.1]].

## Required lifecycle

1. Authenticate the actual human or service using a mechanism selected and approved later; establish a persona, model and service credential as distinct attributable entities.
2. From trusted current sources, bind account, organisation where relevant, role/relationship, purpose, operation and target. A valid login, browser-selected organisation or service identity is not the full permission decision.
3. Evaluate current policy/entitlement/consent and independently convey unforgeable, operation-scoped context to the enforcement layer. The exact trusted binding and propagation mechanism remain open; do not rely on arbitrary client-supplied session variables.
4. Scope and reset context across transactions, error, pooling, revocation, delayed job, handoff and restart. Each receiving persona/service/tool checks independently; no inherited privilege or self-grant.
5. Record minimal permitted evidence, distinguish actual denial from unavailable check, and route every actual denied persona request to Founder via Nex/Masterpod. Missing required permission/trace blocks affected work.

**Candidate checks:** spoofed context, stale role after revocation, cross-account reuse in pool, delayed job after withdrawal, unrelated persona handoff and administrative bypass. **Open:** IdP, service authentication, proof format, context lifetime, revocation and audit implementation. No provider or SQL selected.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
