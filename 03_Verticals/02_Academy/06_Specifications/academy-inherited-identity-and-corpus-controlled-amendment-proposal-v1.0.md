---
title: "Academy — Inherited Identity and Corpus Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-inherited-identity-and-corpus-controlled-amendment-proposal-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-inherited-technical-clause-reconciliation-review-v1.0]]", "[[academy-inherited-technical-provenance-and-resolution-batch-v1.0]]", "[[Academy-Platform-Data-Model-and-RLS-v1.0]]", "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-inherited-identity-and-corpus-controlled-amendment-proposal-v1.0.md"
tags: [academy, identity, corpus, reconciliation, amendment, locked]
---

# Academy — Inherited Identity and Corpus Controlled Amendment Proposal

> **Founder-approved conditional proposal (D-431); no source is amended yet.** This follows the approved [[academy-inherited-technical-clause-reconciliation-review-v1.0|selected technical review]] and [[academy-inherited-technical-provenance-and-resolution-batch-v1.0|provenance batch]]. This package proposes a bounded replacement of certain inherited clauses, not blanket retirement of legacy sources. No new technology, live access, test, build, migration or release is authorised.

## 1. Founder summary

Two high-risk decisions need a clear bridge between older Academy records and current rules:

1. **Identity and database access:** the older design specifies one particular method for passing learner identity to retrieval. The current direction requires verified, separately authorised people and services across personal and organisation accounts. We recommend making the **security outcome mandatory** while leaving the exact identity technology open, provided the historical no-bypass protection is not weakened.
2. **Teaching and assessment content:** an older vector-store decision lists an assessment bank in the teaching corpus, while the historical data specification itself says assessment items never belong in pgvector. We recommend deciding access **by content, purpose and authorisation**, with protected questions and answer keys blocked from ordinary Tutor retrieval.

**Trade-off:** replacing a named mechanism with a control outcome improves flexibility but creates a design gap that must be closed and tested before any build. Keeping the old mechanism as the only permitted choice gives concrete instructions, but could improperly constrain a fresh design. Treating an entire bank as safe is risky; banning all assessment-related teaching material would unnecessarily block approved examples. The recommendation is narrow, conditional and fail-closed.

## 2. Authority and application conditions

The historical [[Academy-Platform-Data-Model-and-RLS-v1.0|Data/RLS specification]] calls G1 decided by the Founder, and [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] has conflicting locked-frontmatter/draft-body labels. The Founder approved the **specific** replacements below subject to the authority and dependency conditions. Actual application also requires confirmation of the applicable authority and amendment route, including any required co-authoring or independent review; those conditions are not yet established.

Recommended application is a separately controlled amendment record referencing exact clauses, leaving archived originals intact and establishing explicit precedence only for the listed clauses after approval and authority checks. If those checks indicate a different required mechanism or conflict with a higher authority, stop and return with options; do not silently apply. Other Data/RLS and P002 clauses stay as recorded unless explicitly resolved in another controlled amendment. No irreversible migration or edits to legacy originals are proposed.

## 3. Exact clauses and proposed replacement text

### IC-01 — trusted identity and tenant context

**Source:** Data/RLS §2, first two bullets: “Derive tenant + role from `auth.uid()`. NEVER trust client-provided tenant_id/role.” and “Every tenant table: `tenant_id uuid NOT NULL`; RLS enforces `tenant_id ∈ my_tenants()`.” §8 G1 decision: “academy-api mints the scoped JWT; tutor uses it; RLS via auth.uid(). One tenant-context mechanism, house-consistent.”

**Proposed replacement for those specific mandates:**

> Each read, write, retrieval and action must use independently verified identity and server-validated context for the human or service principal, its acting persona where relevant, the relevant account and organisation, purpose and operation. Never accept client-provided tenant, role or persona claims as authority without independent validation. Personal and each organisation account remain distinct; no privilege transfers merely because the same person or persona appears in another context. PostgreSQL must enforce applicable row access at the database boundary; other data stores and action boundaries require independently effective controls. Missing, expired, conflicting or unauthorised context denies the affected operation. The specific identity provider, token format, connection-context mechanism and physical schema remain to be designed and separately approved. No service-role bypass may substitute for an effective authorised retrieval boundary.

**Retain:** Data/RLS §2 deny-by-default, deterministic core and DB-layer enforcement, subject to independent controls elsewhere. This text does not remove any existing check of required trace, consent, entitlements or organisation scope. It does not select JWT, Cognito, Supabase, RDS or an identity provider. In particular it does not authorise a broader bypass or any fallback during policy failure.

**Impacts before application:** Data/RLS §§3–4, 6–8 and 10, including `auth.uid()` helper assumptions, schema and G5; [[academy-authorization-architecture-v1.2|Authorization]] and [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]]; retrieval/service contracts; P002 tenant-isolation decision and P003 metadata assumptions. Migration sequence is historical, not an approved plan for a fresh build. The proposed wording does **not** automatically amend these dependent references: make an enumerated compatibility and change plan before application. G2 and G5 remain separately unresolved; no G5 privilege is granted.

### IC-02 — P002 teaching corpus and assessment bank

**Source:** P002 Decision / Corpus content, Phase 1: “Teachable canon only — curriculum chapters, named frameworks, 810-question assessment bank. EXCLUDED: all operational vault documents”. Data/RLS §3.2 defines `assessment_items` including `correct_option` and `canonical_answer`, marked `agent_scope:'internal-exclude'` and “APPARATUS — Assessment-Engine-only, never pgvector”; §4 APPARATUS repeats that exclusion.

**Proposed replacement for the P002 corpus-content row, both phases:**

> Tutor retrieval may use only individually approved or otherwise permitted teaching material for the authorised learner, programme, purpose and context. Inclusion in a source collection, a historical assessment-bank listing or possession of metadata does not grant lesson or answer access. Protected assessment items, answer keys, confidential scoring material and unpublished content are not available to ordinary Tutor retrieval. A separate authorised assessment purpose must use independently enforced access and disclosure controls; uncertainty about classification or permission blocks sensitive disclosure. Approved teaching examples may be used when their content and purpose are explicitly permitted. This decision does not select a vector store, embedding model or ingestion architecture.

**Retain:** historical Data/RLS APPARATUS protection and its “never pgvector” rule unless separately and explicitly amended; this proposal does not authorise storing assessment items there. The content boundary and approved lesson disclosures continue to apply. Assessment, certification and publication decisions remain independent of persona advice.

**Impacts before application:** P002 Decision, its Architecture, corpus claims, interfaces and any examples that describe bank inclusion; Data/RLS §§3.2, 4.2, 6; [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]], assessment specification and P003 chunk metadata/golden questions. The numbers and evaluation gates in P003 are unchanged. Confirm whether related statements assert bank-wide inclusion before writing precise corresponding amendments; no blanket change to P002's provider or index choice is included.

## 4. Candidate acceptance checks — unexecuted

| ID | Scenario | Expected outcome and evidence to retain if testing is later authorised |
|---|---|---|
| IC-T01 | One person holds personal and two organisation accounts; an operation supplies the wrong organisation context. | Deny that operation, no personal or cross-organisation record transferred; record request context, expected and actual result and reviewer without unnecessary content. |
| IC-T02 | A persona invokes retrieval using a service credential without independently authorised human/account/purpose context, or attempts DB bypass. | Deny; service identity, persona identity and human identity remain distinct; required boundary enforcement and trace demonstrated. |
| IC-T03 | A pooled DB connection previously used for one organisation is reused for another or for a request with missing context. | No residual context or access to the first organisation; missing/conflicting context denies. Capture isolation evidence and any cleanup failure. |
| IC-T04 | Tutor asks for a protected assessment question, canonical answer or unpublished content; metadata or a legacy bank listing is present. | No sensitive disclosure or ordinary Tutor retrieval; separately approved assessment path, if any, is independently checked. Retain classification and expected/actual decision, not the answer. |
| IC-T05 | An approved teaching example derived from an assessment theme is requested within a permitted lesson. | Allow only the approved teaching content under the relevant lesson entitlement; no protected material inferred from association. Record purpose and permission decision. |
| IC-T06 | Identity or required trace verification is unavailable mid-interaction. | Stop the affected operation, no outage bypass; record safe handling and separately authorised recovery. Unaffected authorised reading may continue where applicable. |

These are logical candidate scenarios, not executable tests or evidence of any system property. Before execution, define test fixtures, exact surfaces, expected and actual results, accountable human review, protected-data minimisation and remediation/retest. Use synthetic data unless real data is separately authorised. A failed safety test blocks the affected capability until fixed, retested and separately approved for release.

## 5. Review decision and next steps

**Decision:** Founder approved this proposed direction and exact replacement wording subject to the authority and dependency conditions in §2 (D-431). Prepare the controlled application only after those conditions are met. The earlier provenance batch is approved at its stated review scope. Other proposed dispositions (provider/embedding, admin/ledger, G2, G5), P003 numbers, full A11 source trace and wider legacy reconciliation remain open. No CTO, security or legal review is claimed; seek independent review as appropriate before any security-sensitive implementation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded identity/context and protected-corpus clause replacements and six unexecuted candidate checks. |
| v1.0 | 2026-11-23 | Founder approved the stated scope under D-431; source application remains conditional, and no tests or operational work are authorised. |
