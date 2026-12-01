---
title: "Academy Quality Requirements — Independent security and least authority"
version: "0.1"
status: draft
---

# Independent security and least authority

**Cross-cutting build-design requirements draft.** Sources: [[academy-build-policy-resource-boundary-matrix-v0.1]]; [[academy-access-examples-batch-v0.1]]; [[academy-persona-interaction-batch-approval-v1.0|D-579]] approves persona briefs at discussion scope. Existing controlled requirements prevail.

| Concern | Candidate requirement or boundary | Future verification evidence |
|---|---|---|
| Trusted actor and context | Evaluate current identity, purpose, relationship, scope, skills and applicable policy at each protected action. | Later try forged client context, stale session, revoked membership and out-of-scope delegation using synthetic accounts. |
| Independent resource enforcement | Apply approved restrictions to database, object storage, workers and tools independently; UI and model instructions are not permission controls. | Later attempt direct DB/object/tool access, owner/BYPASSRLS and pooled-context leakage under approved test plans. |
| Secrets and supply chain | Secrets must not be committed or included in ordinary test fixtures; dependencies need provenance, licence and security review before selection. | Later inspect repository and build evidence for secret handling, transitive dependencies and approved versions; no package is selected here. |
| AI handoff and denial | A persona cannot inherit authority from a sender; each actual persona denial remains blocked and routes through Nex to Founder. | Later test separate recipient identity, protected denial evidence, retries and Founder-only decision; no test has run. |

**Open decisions:** Threat model, exact access technology, vulnerability thresholds and independent review responsibility remain open. No assurance of security or compliance follows from a draft.

**Status:** All verification is future candidate work, not a passed test, selected tool, quantitative target or release finding. Formalise applicable measurement, owner, evidence location and gate in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] before seeking Founder approval of the completed plan. No implementation or deployment is authorised.

**Further working detail:** [[academy-adversarial-assurance-scenarios-batch-v0.1|25 adversarial assurance scenarios]] are approved at working scope (D-635) and propose concrete misuse conditions, independent controls and unexecuted synthetic probes; they do not claim vulnerabilities, tested controls or security certification.
