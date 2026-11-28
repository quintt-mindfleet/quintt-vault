---
title: "Academy — Decision Trace Batch D-001–040"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-decision-trace-batch-001-040-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, cfopod, ethicspod, legalpod, pmopod]
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-authoring-completeness-and-readiness-register-v0.1]]", "[[academy-programme-entry-assessment-gaps-specification-v1.0]]", "[[academy-test-and-readiness-gate-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/academy-decision-trace-batch-001-040-v1.0.md"
tags: [academy, pmo, traceability, decisions, locked]
---

# Academy — Decision Trace Batch D-001–040

> **Founder-approved initial working trace; not a full Academy audit or proof of build readiness.** This first batch compares the decision rows in the authoritative [[academy-pmo-master-index-v0.1|Master Index]] with named requirement IDs in the current detailed documents. It checks the principal direction of each row, not every underlying programme clause, historical revision or cross-reference; exact requirement/test completeness and qualified review remain open. `Partial` means at least one identified detail needs further specification, review or evidence. Candidate checks are not executed. The [[academy-programme-entry-assessment-gaps-specification-v1.0|approved initial gap requirements]] propose additional wording without amending locked documents.

**Requirement key:** IA = [[academy-identity-account-access-detailed-specification-v1.0|Identity]]; OE = [[academy-organisation-programme-entitlement-detailed-specification-v1.0|Organisation and Entitlement]]; CD = [[academy-content-learning-delivery-detailed-specification-v1.0|Content and Delivery]]; TK = [[academy-ai-teaching-knowledge-detailed-specification-v1.0|AI Teaching]]; AF = [[academy-assessment-faculty-certificate-detailed-specification-v1.0|Assessment and Faculty]]; SG = [[academy-support-governance-trace-safety-detailed-specification-v1.0|Support and Safety]]; PC = [[academy-payments-communications-detailed-specification-v1.0|Payments and Communications]]; IO = [[academy-infrastructure-operations-detailed-specification-v1.0|Infrastructure]]; GAP = approved initial targeted gap requirements. Component owner references are the [[academy-system-component-tracker-v0.1|logical component inventory]], not a claim of implementation.

| Decision | Topic / component | Requirement / review result | Remaining verification |
|---|---|---|---|
| D-001 | Vault structure and historical relocation | PMO/vault control decision, not a product runtime requirement. | Confirm historical relocation evidence when assessing vault changes; no new reorganisation implied. |
| D-002 | Existing learner continuity — CMP-24/25 | IO-07. | Retention/migration deferred; records and reported paid users unverified. |
| D-003 | Fresh local database — CMP-24 | IO-01; [[academy-postgresql-enforcement-policy-design-v1.0|enforcement design]] §6. | Exact topology and production replacement open. |
| D-004 | Fresh development — CMP-24/25 | IO-07; [[academy-architecture-reconciliation-register-v0.1|Reconciliation]] §1. | Old code is historical; development authority separate. |
| D-005 | B2C/B2B + AG/FDE + FQP launch scope — CMP-04/06/16 | OE-07–09, OE-18–19 and AF-11–12 address main boundaries. | Full first-release journey and all programme/FQP requirements require detailed trace, not demonstrated by these links. |
| D-006 | Organisation verification — CMP-04/05 | IA-11; OE-01; LD-03 in [[academy-logical-data-lifecycle-specification-v1.0|logical data]]. | Evidence, initial owner and abuse controls open; no universal PAN/GST requirement. |
| D-007 | Email verification, free text/audio, 24-hour direction — CMP-01/04/10 | IA-02, IA-11; OE-02/09; CD-03. | Calendar, organisation timeline, notice and capacity unresolved; not a proven SLA. |
| D-008 | Quote threshold — CMP-07/22 | OE-12; PC-02. | Price, quote contract and operational controls open. |
| D-009 | Multi-entitlement invitation / seven days — CMP-05/07 | IA-13; OE-04–05. | Clock, race, resends and availability evidence open. |
| D-010 | Shared learner seat, independent AG removal — CMP-07 | OE-14; LD-05. | Detailed credit/accounting mechanics open. |
| D-011 | English audio and device direction — CMP-10/26 | CD-10; CD-12–14. | Actual device and accessibility test, audio/rights evidence open. |
| D-012 | Sponsored faculty nomination/allowance — CMP-05/07/16 | OE-18. | Seat eligibility, reductions, selection, role assignment and human capacity open. |
| D-013 | AG purchase/FDE learner bundle — CMP-06/08/22 | OE-08–09; PC-06. | Later D-377–381 adds AG-completion gate; pricing and FDE FQP remain separate. |
| D-014 | Custom quote/manual invoice verification — CMP-22/05 | OE-12; PC-03. | Authorised proof, exceptions, operational controls and quote lifecycle open. |
| D-015 | Hybrid support — CMP-18 | SG-01/03–04; [[academy-orbi-persona-charter-v1.0|Orbi charter]] §§1–4. | Earlier wording named Tutor; later approved Orbi support scope must be read alongside it. Define channels and appropriate email follow-up and reconcile any actual conflict, not remove free human support. |
| D-016 | Working calendar and delayed verification — CMP-04/23 | IA-11; OE-02. | Calendar, pause and human capacity remain open; no timeout approval. |
| D-017 | Faculty bundle discount direction — CMP-16/22 | **Partial:** no complete explicit detail found in selected detailed rows; GAP-01 approved. | 7+ years across teaching disciplines; no approved numerical price/discount or automatic entitlement. |
| D-018 | AG FQP and experienced FDE FQP entry — CMP-08/16 | OE-19; AF-11–12. | Verify full source clauses, practical pre-check, evidence and assignment. |
| D-019 | FQP purchase routes — CMP-16/22 | **Partial:** OE-19 covers distinctions but not all purchase route wording; GAP-02 approved. | FQP-only pathway and experienced-entry purchase/terms need programme-source review. |
| D-020 | Self-funded eligibility before payment — CMP-16/22 | **Gap:** GAP-03 approved; selected approved detailed rows do not fully state this ordering/evidence rule. | Verify evidence alternatives, privacy and provisional bundle interplay; no invented prices. |
| D-021 | Free progress and purchase — CMP-06/10 | OE-10–11; CD-08. | Programme version and saved-progress mechanics need design. |
| D-022 | Per-programme one-year validity/certificate — CMP-06/17 | OE-10/17; PC-07; LD-06. | Start action, clocks, renewal and independent certificate delivery open. |
| D-023 | Enrolled version, correction and save — CMP-09/10 | OE-11; CD-08/15. | Actual device/save behaviour, notice and transition review open. |
| D-024 | Provisional faculty bundle, AG FQP gate — CMP-08/16/22 | OE-19; AF-11. | Verify conditional eligibility and programme-specific validity start. |
| D-025 | Suspension ≠ removal credit — CMP-04/06/07 | OE-16; LD-05. | Scoped restoration, exception and notice need design. |
| D-026 | FDE scenario change — CMP-09/10/15 | **Gap:** GAP-04 approved. | Exact consequences, evidence and programme-specific process remain. |
| D-027 | FDE ZIP revision — CMP-15 | **Partial:** AF-06 identifies ZIP evidence, not explicit before/after formal-review revision; GAP-05 approved. | Evidence version/cutoff, safe handling and authorised corrections remain. |
| D-028 | Account correction/deletion route — CMP-04/18 | IA-18. | Applicable rights, identity proof and legal retention review open. |
| D-029 | Activities after teaching, practice/retry — CMP-10/13 | CD-06 and TK-04. | Verify programme-specific authored activity/response and retry safeguards; formal assessment distinct. |
| D-030 | Approved FDE scenario packs — CMP-09/10 | **Gap:** GAP-06 approved. | Inventory all approved packs individually; no release-readiness assertion. |
| D-031 | Online-only first release — CMP-10/26 | **Gap:** GAP-07 approved. | Connectivity, accessibility and saved-work behaviour need specification. |
| D-032 | AI Professional Review in window — CMP-15/16 | **Partial:** AF-02 covers asynchronous review but not all window/recording/assignment ordering; GAP-08 approved. | Verify approved assessment materials, notices, capacity and evidence. |
| D-033 | Inspect/correct/remove Tutor memory — CMP-13 | TK-06–07. | Lawful basis, deletion workflows and retained required records open. |
| D-034 | Accessibility aims — CMP-10/26 | CD-10. | Define and run specific accessible-device acceptance checks; no compliance claim. |
| D-035 | Faculty work area / prior assessor assignment — CMP-15/16/26 | **Partial:** AF-03 covers assignment but selected requirements omit explicit evidence-collection ordering/work area; GAP-09 approved. | Define authorised assignment, scope, capacity and conflict checks. |
| D-036 | FDE ZIP/audit packet/local review — CMP-15 | **Partial:** AF-06 states ZIP and run/test but does not fully state recorded audit packet/local assessor review; GAP-10 approved. | Verify packet, integrity, provider/location and human access. |
| D-037 | Outcome, challenge and sponsor visibility — CMP-15/17/26 | AF-04/08; OE-03. | Explicit Academy delivery, disclosure and accessibility need UI/contract detail; no default raw evidence sharing. |
| D-038 | Assignment conflict/self-assessment — CMP-15/16 | AF-03. | Define conflict disclosure, reassignment and solo-Founder fallback. |
| D-039 | Significant governed events — CMP-20 | SG-08–09; [[academy-logical-data-lifecycle-specification-v1.0|LD-12/14]]. | Complete event-by-event inventory, lawful retention/access; no blanket chat logging. |
| D-040 | AI/audio provider rights, location and privacy — CMP-24 | IO-03–04; CD-18. | Independently verify actual service/terms/data flows and qualified review; no production provider chosen. |

## Next batches and status

- This batch has **40 decision rows reviewed for principal direction**, with targeted gaps/partial coverage called out above. It is not proof of full clause-level programme or legal review.
- D-041 onward and further decisions are **not systematically traced in this register**; see [[academy-decision-trace-batch-041-080-v1.0|next working batch]]. Continue in bounded groups; check later decisions that modify earlier directions. Do not assign an overall completion percentage based on row count alone.
- Integrate the approved initial GAP requirements through controlled amendments to locked detailed specifications when approved; original decisions stay authoritative in the meantime.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Traced first 40 PMO decision rows to selected requirement IDs or explicit gaps, with targeted follow-up draft. |
| v1.0 | 2026-11-23 | Founder approved the initial batch at its stated scope; draft preserved. Complete clause trace, controlled integration, tests and development authority remain open. |
