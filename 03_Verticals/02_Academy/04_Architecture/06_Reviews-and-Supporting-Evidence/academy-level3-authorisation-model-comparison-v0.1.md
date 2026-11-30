---
title: "Academy — Level 3 authorisation and model boundary comparison"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-level3-authorisation-model-comparison-v0.1.md"
tags: [academy, level-3, authorisation, persona, corpus, review, draft]
---

# Authorisation and model comparison

C matches named grouped wording, not every underlying source clause or a tested implementation. D denotes a pending draft; all role/action cells remain a separate source-to-Level 3 comparison. Do not claim these 11 grouped matches independently verify the 59 actions/272 cells. Legal, security, operational and test work is not completed.

| Group | Approved Level 2 evidence | Level 3 evidence | Finding | Status |
|---|---|---|---|---|
| AUT-01 | [[academy-l2-scoped-authorisation-boundaries-v1.0|Level 2 boundary]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-15]] | Default deny and explicit restrictions apply to current actor, action, scope, role, relationship, entitlement and conditions at each boundary. | C |
| AUT-02 | [[academy-l2-scoped-authorisation-boundaries-v1.0|Level 2 boundary]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-15]]; [[academy-persona-workforce-coordination-detailed-specification-v1.1|PW-01, PW-05, PW-06]] | Personas, people and credentials are distinct; read, advise, request, act and recipient handoffs are separately authorised. | C |
| AUT-03 | [[academy-l2-current-context-and-revocation-v1.0|Level 2 boundary]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-01, IA-03]] | Direct and sponsored accounts and scoped roles are covered; exact differentiation of platform, organisation, cohort, assignment and own scopes needs further comparison. | U |
| AUT-05 | [[academy-l2-secondary-email-verification-and-recovery-v1.0|Level 2 boundary]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-01, IA-04, IA-05, IA-09]] | Addresses are unique to an account, with at most two and one active; independent A/B proofs and applicable sponsored approval apply. | C |
| AUT-06 | [[academy-l2-secondary-email-verification-and-recovery-v1.0|Level 2 boundary]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-06, IA-07]] | Unused secondary expires after 30 days, with five-day reminder and expiry notice; direct renewal is limited to 15 days, not continuing verification. | C |
| AUT-07 | [[academy-l2-secondary-email-verification-and-recovery-v1.0|Level 2 boundary]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-08, IA-10]] | Recovery needs previously verified unexpired B; removing A requires added B verification; controlled address reuse is for a new account, never transfer of old records. | C |
| AUT-14 | [[academy-l2-organisation-seats-and-entitlements-v1.0|Level 2 boundary]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-13]]; [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-04, OE-05]] | Verification and applicable payment precede invitation; one reservation carries selected programme entitlements for seven days; resend needs fresh checks. | C |
| AUT-15 | [[academy-l2-organisation-seat-quote-and-payment-verification-v1.0|approved Level 2 evidence]] | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-12]] | Each request independently uses 25/26 seat threshold; custom-quote acceptance and manual payment verification precede invitation approval by default. | C |
| AUT-16 | [[academy-l2-organisation-seats-and-entitlements-v1.0|Level 2 boundary]] | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-13, OE-14, OE-15]] | Formal removal uses programme paid-content bands; separate credits, same-programme half-credit combination, and learner-seat versus entitlement distinctions apply. | C |
| AUT-17 | [[academy-l2-paid-programme-start-validity-and-expiry-v1.0|Level 2 boundary]] | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-16]] | Suspension/restoration are separate from formal removal/credit; original expiry does not automatically pause, absent an approved exception. | C |
| AUT-19 | [[academy-l2-persona-denial-decision-and-recheck-v1.0|Level 2 boundary]] | [[academy-persona-workforce-coordination-detailed-specification-v1.1|PW-05, PW-07, PW-09]]; [[academy-ai-teaching-knowledge-detailed-specification-v1.7|TK-10]] | Persona cannot grant itself authority or certify; every actual denial stays blocked and routes to Founder with fresh checks before independently authorised execution. | C |
| PER-21 | [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0|Level 2 boundary]] | [[academy-persona-workforce-coordination-detailed-specification-v1.1|PW-16]]; [[academy-ai-teaching-knowledge-detailed-specification-v1.7|TK-12]]; [[academy-infrastructure-operations-detailed-specification-v1.1|IO-03]] | Each model/fallback is separately assessed for persona/task/privacy/location; no learner-data training approved, India direction and narrowly fictional exception remain. | C |
| COR-05 | [[academy-l2-corpus-model-weight-authority-boundary-v1.0|approved Level 2 clarification]] | [[academy-corpus-model-weight-and-fallback-boundary-amendment-batch-v0.1|Draft source comparison and ten conditions]]; existing TK-12 and PW-16 already restrict training and model use. Exact weight-change and no-automatic-ingestion clarification awaits approval. | Model-weight non-authorisation is in approved Level 2; proposed Level 3 wording awaits review. | D |

## Reconciliation

The email lifecycle groups overlap identity, notices and sponsored account rules; AG/FDE seat and entitlement groups overlap Operating and Programme groups. Separate grouping counts do not represent independent atomic requirements. Review exact matrix cells AUT-08–13 separately; no cell is reclassified by this grouped comparison. Corpus weight authority is a source-derived targeted addition, not selection of a training policy or a provider.

**Subsequent decision:** D-495 approved the corpus model-weight batch; the prior D row documents its earlier review state. See the [[academy-level3-grouped-coverage-inventory-v0.1|current inventory]].
