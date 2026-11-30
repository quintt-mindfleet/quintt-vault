---
title: "Academy — Level 3 shared data and operating boundaries comparison"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-level3-shared-data-and-operating-boundaries-comparison-v0.1.md"
tags: [academy, level-3, identity, data, coverage, review, draft]
---

# Shared data and operating boundaries — selected comparison

Compared ten named groups against [[academy-authorization-architecture-v1.2|Authorization]], [[academy-operating-architecture-v1.1|Operating]], [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]], [[academy-tutor-architecture-v1.2|Tutor]], and the approved Level 2 boundaries in the [[academy-level3-grouped-coverage-inventory-v0.1|group queue]]. Selected current Level 3 evidence: [[academy-identity-account-access-detailed-specification-v2.4|Identity]], [[academy-infrastructure-operations-detailed-specification-v1.1|Infrastructure]], [[academy-content-learning-delivery-detailed-specification-v1.7|Content]], [[academy-ai-teaching-knowledge-detailed-specification-v2.1|AI Teaching]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|Organisation]], [[academy-payments-communications-detailed-specification-v1.2|Payments and Communications]] and [[academy-support-governance-trace-safety-detailed-specification-v1.9|Support]]. C matches named grouped wording only, not all atomic obligations or deployed controls; D is partial pending review. No security/privacy testing, implementation or release is claimed.

| Group | Selected Level 3 evidence | Finding | Status |
|---|---|---|---|
| COR-09 | CD-01; L3G-02; IO-01, IO-05 | Governed content and file directions are separate from automatic runtime ingestion; intended S3/local PostgreSQL do not select production deployment. | C |
| TUT-10 | IO-01, IO-07 | Fresh local PostgreSQL is direction, other justified stores remain possible, and production/cutover remain separate decisions. | C |
| OP-31 | CD-01, CD-02, CD-13, CD-15; L3G-02 | Authoring vault is not assumed runtime; controlled source, audio and correction lineage are specified at grouped scope. | C |
| OP-32 | IO-01, IO-05 | AWS-first and PostgreSQL-centred are directions; local PostgreSQL and intended S3 do not establish selected production or live resources. | C |
| OP-36 | IO-13; L3G-10 | D-435 makes old Academy technical ADRs historical by default while applicable current obligations and non-legacy canon require review. | C |
| OP-08 | TK-06, TK-09, TK-13, TK-20, TK-22; SG-08 | Optional memory, private conversation, learning-session/formal evidence and minimised trace have distinct purposes and access. | C |
| OP-12 | PC-01; OE-04, OE-10, OE-13, OE-14 | Payment, one seat, multiple programme entitlements, programme validity and programme-specific removal credits are distinct. | C |
| OP-13 | CD-02, CD-06, CD-07; L3E-07 | Approved written teaching, prepared audio, activities and revisits follow programme rules; prepared audio is not live conversational voice. | C |
| AUT-03 | IA-01/03/15; [[academy-scoped-access-and-shared-isolation-boundary-batch-v0.1|L3T-01–08]] | Current scopes and separate accounts exist; explicit five-scope wording drafted. | D |
| AUT-04 | IA-15; IO-02; [[academy-scoped-access-and-shared-isolation-boundary-batch-v0.1|L3T-09–12]] | Independent controls exist; pooled-isolation and no dedicated/hierarchy mandate drafted. | D |

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared ten data and operating groups: eight grouped matches and two partial drafts. |

**Subsequent decision:** D-508 approved the scoped access and isolation clarifications in [[academy-identity-account-access-detailed-specification-v2.5|Identity v2.5]]. D rows above record their prior review state; see the [[academy-level3-grouped-coverage-inventory-v0.1|current inventory]]. Actual enforcement and independent assurance remain unverified.
