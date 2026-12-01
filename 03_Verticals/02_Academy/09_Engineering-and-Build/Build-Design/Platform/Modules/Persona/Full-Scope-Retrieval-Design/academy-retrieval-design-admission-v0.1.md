---
title: "Academy Full-Scope Retrieval — Source registry and admission"
version: "0.1"
status: draft
---

# Source registry and admission

**Working design, not implementation authority.** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Locked corpus v1.2]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|L2 admission and retrieval]], [[academy-authorization-architecture-v1.6|authorisation architecture]] and later controlled amendments prevail. Source families below are candidates for individually approved purposes, not blanket ingestion or new permission. Unknown approval, classification, policy or access fails closed. No provider, embedding model, index, package, deployment or development is selected. Scenarios are unexecuted.

## Candidate admission procedure
1. The owning domain identifies a source and exact version, originating authority, rights/provenance, classification, allowed purposes and applicable user/persona and organisation boundaries. A source reference or vault presence alone is not a grant. Source owner and reviewer are functional responsibilities; exact people and review evidence remain open.
2. An authorised human explicitly approves the exact version for each specific knowledge use and confirms rights, policy, applicable vault `agent_scope` and source-specific constraints. If approval, classification or rights are unknown, retain the candidate outside the usable corpus. Approval for one purpose does not imply approval for another or for any model training.
3. Define permitted transformation and destination, data minimisation, location, use, retention and model/provider terms before a copy is made. Actual India learner-data storage and AI-processing direction applies; the limited US/EU exception for fictional educational project processing is not general permission for learner data. Determine whether structured lookup is preferable to an indexed copy.
4. Record the source-to-representation lineage and validate extracted content, classification and appropriate separation. Only after required review and publication checks may the exact representation be marked eligible. A partial extraction, failed scan or unknown destination cannot silently become available.
5. Withdraw, suspend or supersede only through the owning authority. Prior approval does not make a later version eligible. Maintain scoped evidence of approved, excluded and rejected material without making evidence a secondary disclosure path.

**Unexecuted probes:** an approved lesson's new draft arrives; a vault document has a permissive filename but unknown `agent_scope`; a provider region or processing term is unverified. All remain outside usable retrieval until the applicable conditions are satisfied.

**Open:** reviewer assignment and capacity, source-rights evidence, admission granularity and policy terms, India location verification, transformation, retention and conflict resolution with locked legacy corpus ADRs.
