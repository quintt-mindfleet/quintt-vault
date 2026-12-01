---
title: "Academy Dependency Plan — Decision order and integration handoff"
version: "0.1"
status: draft
---

# Decision order and integration handoff

**Decision preparation only.** [[academy-technical-options-batch-v0.1|Existing options]], [[academy-tech-dependency-candidate-register-v0.1|candidate metadata]], [[academy-retrieval-design-batch-v0.1|retrieval design]] and controlled requirements apply. Recommendations are comparison baselines, not approved technology, a version pin, a deployment, an installed dependency or authorisation to develop. No product tests or benchmarks have run. Verify compatibility, current support, security, legal terms and actual operating cost before selection.

## Decision graph, before development
1. **Locked requirements and authority:** preserve the controlled decisions and reconcile P001–P003 and other inherited canon; define actual source admission, privacy and account-recovery requirements. Do not replace unresolved Founder/business/legal decisions with package choices.
2. **System boundaries:** finish domain operations, data ownership, trusted context, API contracts, external-effect outcomes and file/retrieval controls; use [[academy-retrieval-design-batch-v0.1|full-scope retrieval]] for source-family boundaries. Confirm API repository placement only if changed from approved logical `apps/api`.
3. **Candidate set:** compare runtime/API and DB/access/migration together; then workers, identity, model and retrieval against the same platform/operational constraints. Keep frontend technology pending Founder-led experience work. Evaluate exact package versions/peer graph and local Intel/macOS support as a set.
4. **Service and infrastructure decisions:** once build requirements are sufficiently defined, derive Infra environment, identity, networking, data, observability, provider and cost choices. Do not treat a conceptual S3 direction or AWS preference as a deployed service.
5. **Approval preparation:** document recommendation, alternative, compatibility and support evidence, protected-data terms, risks, dependencies, open decisions, intended authority and change/rollback for each choice. Resolve legal and business choices with appropriate qualified owners; update completion criteria and full-scope trace.
6. **Separate product and green flag:** complete the Founder-led frontend/onboarding discussion, finish the Tech PMO and obtain explicit Founder approval before development in a separate chat. Release separately follows required security, privacy, operational and independent human assessment evidence; optional external assurance is deferred (D-550).

## Dependency package completeness check
Inventory runtime, build, API, authentication, policy, data access, migration, queue, validation, model/embedding, content transformation, storage, communications/payment clients, logs, observability, security, tests, accessibility, CI and Infra. Each needs an owner, candidate(s), exact version once proposed, licence and compatibility evidence, data-access scope, transitive review and disposition; provider SDKs are not selected without provider approval. Unneeded dependencies may be explicitly excluded with a reason. See [[academy-dependency-plan-metadata-v0.1|observed metadata]], which covers only a subset.

**Not done:** no stack decision, approved manifest/lockfile, local installation, benchmark or security assessment. Exact task sequencing in the provisional Tech PMO needs reconciliation once decisions are made; routine fixes do not automatically require an ADR, but changes to approved architecture/decisions follow the agreed control process.

**Further working detail:** [[academy-external-service-boundary-contracts-batch-v0.1|25 external-service boundary contracts]] are approved at working scope (D-634) and specify operation-specific data, evidence, failure handling and candidate gates; they do not select or verify a provider.
