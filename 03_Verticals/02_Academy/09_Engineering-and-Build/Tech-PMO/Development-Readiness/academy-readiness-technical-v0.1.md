---
title: "Academy Development Readiness — Technical decisions and dependency evidence"
version: "0.1"
status: draft
---

# Technical decisions and dependency evidence

**Draft component of TP-04; not a green-flag submission.** Sources: [[academy-technical-options-batch-v0.1]]; [[academy-tech-dependency-candidate-register-v0.1]]; [[academy-local-design-batch-approval-v1.0|D-586]] approves local design at working scope only. Existing controlled decisions prevail.

**Purpose:** Present the actual proposed runtime, packages, identity, data access, background work, models, source retrieval and provider choices together with evidence and the decisions needed to implement safely.

**Evidence to assemble:** exact proposed versions and supported runtime/platform ranges; peer/transitive dependencies, licence and security review, Intel Mac/local/CI compatibility, model/provider and region/data-handling terms, cost/operating burden, alternatives and human decision authority. Identify how existing inference/vector/retrieval ADRs are reconciled rather than silently superseded.

**Current starting point:** the npm candidate register records point-in-time `latest` metadata, not approved versions, a complete manifest, compatibility proof or a security assessment. Node/React/Fastify/pg/vector options are candidates; no chosen runtime, package manifest, model or provider follows. PostgreSQL is the approved initial database direction, not a physical schema.

**Hold and decision:** recheck current support and provider terms at selection time. Do not install from a draft or treat approval of a comparison as product selection. Scope and risk of any changes to locked architecture/ADRs require controlled decisions.

## Required status discipline

This component describes information to assemble, not proof the information exists or is approved. Link actual dated evidence and responsible humans in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]] when available. No code, environment, data use, testing or release is authorised.
