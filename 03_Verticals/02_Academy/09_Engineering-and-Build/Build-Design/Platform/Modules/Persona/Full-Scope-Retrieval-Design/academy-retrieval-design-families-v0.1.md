---
title: "Academy Full-Scope Retrieval — Full-scope source and purpose matrix"
version: "0.1"
status: draft
---

# Full-scope source and purpose matrix

**Working design, not implementation authority.** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Locked corpus v1.2]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|L2 admission and retrieval]], [[academy-authorization-architecture-v1.6|authorisation architecture]] and later controlled amendments prevail. Source families below are candidates for individually approved purposes, not blanket ingestion or new permission. Unknown approval, classification, policy or access fails closed. No provider, embedding model, index, package, deployment or development is selected. Scenarios are unexecuted.

This matrix identifies source *families for design*, not a complete inventory or admission approval. For each specific source, complete [[academy-retrieval-design-admission-v0.1|admission]] and independently check current access. Structured owner operations may be safer than an index for mutable facts.

| Source family / authoritative owner | Candidate purpose and logical access path | Explicit boundary / unresolved issue |
|---|---|---|
| Published curriculum, lessons and scripts / Curriculum | Learner teaching or study, governed approved version and programme context; retrieve authorised lesson text and separately controlled assets. | Earlier lessons require entitlement and programme rules. Free preview does not grant teaching persona access. Drafts and other programme versions are not automatically eligible. |
| Practice, formal assessments, standards and evidence / Assessment | Learner-facing exercise only when separately approved; assessment evidence and standards only for the independently authorised assessment task. | Protected keys and private assessor guidance excluded from ordinary teaching knowledge; formal decisions remain assigned human decisions. Search must not imply permission for project ZIP or review recording. |
| Learning progress, entitlements and clocks / Learning and Entitlements | For a permitted task, ask owning module for scoped current facts, not infer status from a semantic excerpt. | Differentiate saved progress, paid entitlement, completion, certification and expiry. No learner or sponsor blanket access. |
| Accounts, roles, organisations, invitations / Auth and Organisations | Bounded current structured lookup where the independently authorised task requires it. | Membership, manager role, email, possession of ID or invitation never grants private account or cross-organisation data. |
| Orders, payments, credit / Payments and Entitlements | Narrow owner query for permitted case or decision. | No raw provider payload or broad transaction history; verified payment differs from entitlement; restrict sponsor and same-pathway credit facts. |
| Support cases and interactions / Support | Case-specific authorised handoff, with applicable user approval and minimisation. | No blanket chat transfer, access exception to persona or unrestricted case search. Legal basis and data-use consent where applicable remain open. |
| Persona memory and learner inputs / Persona and privacy | Optional, separately governed personalisation for the relevant user and purpose. | Not a complete learner profile; sensitive facts are not automatically durable. Memory withdrawal is distinct from progress, assessment or required audit. |
| Governance, audit, security and internal policy / Governance/Auth | Only approved specific operational or oversight tasks and separately authorised scoped access. | Internal governance and security details are not ordinary teaching knowledge; a high role or persona designation is not an unrestricted grant. |
| Faculty/qualification and certificate records / Qualifications | Current specific status for authorised candidate or reviewer, via owner. | Qualification is not assignment; personal evidence and private notes stay restricted. |
| Files, recordings, audio and external reference material / each owner | Independently authorised object access, with applicable source rights and version linkage. | Object IDs and storage permission do not grant domain access; external source rights and provider handling require review. |

**Unexecuted probes:** a sponsor asks for private learner chat; a learner searches for an assessment key; an authorised assessor asks for an unrelated organisation's evidence; a persona attempts to use a payment notice as proof of current entitlement. Each must be checked at the specific source and purpose, not by source family label alone.

**Open:** enumerate actual sources, fields, rights and purposes with owners; decide which are admitted, which require live lookup and which must never be indexed for a given purpose.

**Further working detail:** [[academy-retrieval-source-family-contracts-batch-v0.1|25 source-family contracts]], approved at working scope (D-617), propose candidate purpose-specific search or owner lookups with independent checks. They do not admit any source or approve a provider.
