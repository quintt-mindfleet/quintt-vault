---
title: "Academy — scoped access and shared isolation boundary batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Identity-and-Access/academy-scoped-access-and-shared-isolation-boundary-batch.md"
tags: [academy, level-3, authorisation, identity, isolation, locked]
---

# Scoped access and shared isolation — approved batch

> **Founder-approved exact batch (D-508), not implemented.** Twelve source-derived conditions distinguish five scopes, account relationships and infrastructure boundaries. Existing Level 3 clauses already cover many controls; this is not twelve missing documents, a new permission or a deployed isolation design. No resource access, infrastructure change, migration, operational testing, implementation or release is authorised.

## Source comparison

Compared [[academy-authorization-architecture|approved Authorization §§2–2.2]], [[academy-l2-current-context-and-revocation|approved Level 2 current-context boundary]] and [[academy-l2-data-service-and-operational-boundaries|approved Level 2 data/service boundary]] with selected [[academy-identity-account-access-detailed-specification|Identity v2.4]], [[academy-infrastructure-operations-detailed-specification|Infrastructure and Operations v1.1]], [[academy-organisation-programme-entitlement-detailed-specification|Organisation]], [[academy-assessment-faculty-certificate-detailed-specification|Assessment]] and [[academy-content-learning-delivery-detailed-specification|Content and Learning]] clauses. IA-01/03/15 already protect separate accounts, current scopes and default deny; IO-02 requires separately enforced protected data and service boundaries. The selected generic IA clauses do not explicitly list all five source scopes or the pooled-versus-isolation qualification. This draft makes those conditions traceable; it is not a complete role-matrix or downstream security audit.

Actual data classification, relationship, entitlement, purpose, exceptions and source action/role conditions remain separately applicable. Shared infrastructure and common programme content are not proof of isolation. PostgreSQL-enforced controls apply where protected data is held there, with separate independent controls elsewhere; no single product, policy engine, network layout or implementation is selected here.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3T-01 | Platform scope | Platform scope concerns Quintuple-wide administration, subject to applicable sensitive-data restrictions; a platform role does not confer access to every resource. | IA-03/15 already require current role, action and scope; the source explicitly names platform scope. |
| L3T-02 | Organisation scope | Organisation scope concerns one B2B organisation and its authorised resources; a sponsor does not obtain another organisation or personal B2C records by that role. | IA-01/03 and approved organisation role matrix already protect separate accounts and sponsor boundaries. |
| L3T-03 | Cohort scope | Cohort scope concerns an explicitly delegated group of learners; verify the current delegation and action before access. | IA-03/15 require current scope; the source names cohort as a distinct boundary. |
| L3T-04 | Assignment scope | Assignment scope concerns specific teaching, support or assessment work; qualification or a faculty title alone does not confer assessor assignment. | IA-03 and AF-03/19 already require appropriate current role and assignment. |
| L3T-05 | Own scope | Own scope concerns an individual’s own account, learning or support request, subject to applicable action and evidence restrictions. | IA-01/03 and the approved role matrix distinguish accounts and learner-own actions; own scope is not unrestricted access. |
| L3T-06 | Separately held roles | Assess each actual role grant independently for the requested action and its scope; faculty is not automatically assessor or learner, and an administrator is not automatically entitled to study. | IA-03/15 and L3K/L3L matrix rows already require separate learner and assessor authority. |
| L3T-07 | Revocation and current context | A revoked, expired or invalid grant or assignment does not authorise subsequent dependent actions. Recheck current conditions; preserve independently authorised work where applicable. | IA-15/26 and L3I/L3M cover current role/access and selected revocation actions; session propagation and races remain open. |
| L3T-08 | Separate account relationships | A person has separate direct B2C and each sponsored B2B account, with different associated emails. Records are not merged or transferred across those accounts; no inherited organisation authority follows. | IA-01 already preserves distinct accounts, addresses and histories; programme/account-specific privacy rules remain separate. |
| L3T-09 | Shared content is not shared records | Shared programme content does not make learners’ records shared, and shared infrastructure does not itself share authority or prove organisation isolation. | IA-01/15 and IO-02 protect current context and independent controls; explicit pooled/shared-content qualification supplements them. |
| L3T-10 | Pooled direction and no extra mandate | Pooled infrastructure with logical organisation isolation is the recommended starting direction. Dedicated infrastructure and hierarchical sub-tenancy are not approved launch requirements; tenant representation and isolation mechanisms remain open. | IO-01 leaves topology open; no new deployment, hierarchy or product is selected. |
| L3T-11 | Independent access boundaries | Check relevant protected data, file, tool, API and action boundaries independently using trusted actor, purpose, relationship and scope; a client claim, prompt, title or pool is not an access grant. | IA-15 and IO-02 already require trusted independently enforced access; mechanism and assurance require later design. |
| L3T-12 | Storage directions are not deployment | Fresh local PostgreSQL and AWS-first/S3 directions do not select a production database, exclusive store, live resource, migration or cutover. Any production choice and external operation require separate review and authority. | IO-01/05/07 and CD-01 already separate local direction, S3 intention, governed content and production decisions. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3T-T01 | A platform administrator requests private learner content solely because of the platform title. | Check the specific action, sensitive-data restriction and separately held authority; the title alone is not blanket access. |
| L3T-T02 | An organisation owner requests another organisation’s learner record. | Deny access through the owner role; assess any independently held authority separately. |
| L3T-T03 | A coordinator requests learners outside the delegated cohort. | Do not grant through that delegation; require current action and cohort scope. |
| L3T-T04 | Qualified faculty without assessor assignment attempts to review a formal submission as assessor. | Do not infer an assessor assignment; check separately approved role, current assignment and purpose. |
| L3T-T05 | A learner requests a different account’s support case as their own. | Do not treat another account as own scope; establish actual account and independently authorised resource. |
| L3T-T06 | A faculty member attempts learning or formal assessment using faculty role alone. | Require separate learner entitlement or authorised assessor grant and assignment as applicable. |
| L3T-T07 | An assignment is revoked mid-session while separately authorised work continues. | Stop affected dependent access and independently evaluate permitted unrelated work; do not assume all actions are undone. |
| L3T-T08 | A person has a direct account and two sponsored accounts. | Maintain distinct applicable account and email associations; no automatic transfer of histories or authority. |
| L3T-T09 | Two organisations use the same lesson on pooled infrastructure. | Do not share learner records or infer isolation from shared content or pooling; independently enforce boundaries. |
| L3T-T10 | A proposal says the source mandates dedicated infrastructure or hierarchical sub-tenancy at launch. | Do not infer either requirement; pooled logical isolation is a direction and exact design remains open. |
| L3T-T11 | A client or prompt asserts a grant to a protected file or database row. | Apply independently enforced trusted checks at the actual boundary; do not accept the assertion as authority. |
| L3T-T12 | A team assumes a local PostgreSQL direction or intended S3 means a production deployment is approved. | Do not infer an exclusive store, live resource, migration or cutover; require separately authorised design and decisions. |

## Integration and limits

D-508 integrated the exact rows and checks into [[academy-identity-account-access-detailed-specification|Identity v2.5]], preserving its predecessor and original draft and coordinating with Infrastructure, data, files, tools, assessment and relevant system specifications. Source role/action matrix entries remain independently governed and their downstream consumers still need comparison. No organisation, role, grant, provider or tenant structure is appointed or selected. Technical implementation, isolation verification, legal/privacy review and release authority remain open; candidate checks have not been executed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared scoped role and isolation sources with selected Level 3; drafted twelve conditions and unexecuted checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-508; integrated into controlled Identity successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
