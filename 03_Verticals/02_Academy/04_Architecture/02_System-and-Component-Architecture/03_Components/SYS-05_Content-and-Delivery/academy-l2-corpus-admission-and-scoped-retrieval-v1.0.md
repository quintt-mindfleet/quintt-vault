---
title: "Academy Level 2 — Corpus admission and scoped retrieval"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-corpus-admission-and-scoped-retrieval-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-programme-and-content-architecture-v1.3]]", "[[academy-sys-05-content-delivery-architecture-v1.0]]", "[[academy-sys-06-ai-teaching-knowledge-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-corpus-admission-and-scoped-retrieval-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Corpus admission and scoped retrieval

> **Founder-approved at stated scope (D-473).** Logical responsibilities supplement the approved initial system architecture and named foundations; they do not amend or supersede locked sources or authorise implementation. Open decisions remain open.

## Purpose and scope

[[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] §§1–4 and [[academy-programme-and-content-architecture-v1.3|Programme and Content]] §§4–8 require a governed transition from source material to authorised persona knowledge. SYS-05 and SYS-06 initial files state broad content and retrieval duties but do not describe admission, scoped use and withdrawal together. This draft assigns these to existing CMP-09 and CMP-14 and does not authorise ingestion or a particular vector store.

## Logical lifecycle

| Stage | Required responsibility | Boundary |
|---|---|---|
| Source and classify | CMP-09 records candidate source, version, provenance, rights, programme/purpose and approval/classification for human review. Separate approved English lesson, its Tutor script and dependent assets. | Vault presence, a label or a filename is not approval. Preserve classification and agent-scope requirements; unknown approval or access remains denied. |
| Review and admit | Authorised human approves the material for its purpose; distinguish learner content, ordinary tutoring, support, ethics, faculty and protected assessment. Govern transformation into production representation with source/version and approval lineage. | Authoring vault is not assumed runtime. Protect answer keys, private assessor guidance, private chats, internal governance and unrelated organisation records. No automatic import. |
| Retrieve for task | CMP-14 asks for only relevant approved material for the actual persona, learner, programme, activity and purpose; CMP-03 independently checks access at the source boundary. | Permissions are not inherited from sender or another persona. Metadata alone does not enforce access. Prior lesson access follows entitlement and programme rules. |
| Use and explain | Lumi grounds teaching in approved material and may use permitted general model knowledge to explain; distinguish curriculum, learner input and inference and acknowledge uncertainty. Orbi and Pris use only their own task-authorised support or audit material. | General knowledge is not Academy policy, unrestricted internet or vault access. Citation and fluent output do not prove correctness; no claim of perfect prevention of model leakage. |
| Correct or withdraw | Reports and detected change go to authorised humans; review affected lesson, scripts, translations, audio, practice, assessments and learners. Approve controlled correction or withdrawal and preserve lineage. | Do not silently rewrite or automatically regenerate everything; version transition, notice, rollback and review authority remain open. |
| Retire and verify | Preserve appropriate scoped evidence of approved, excluded and rejected material, and evaluate permissions and corrections. | Review retention, disposal and lawful basis; do not claim indefinite storage or executed tests. |

## Dependencies and checks

SYS-01 independently checks actor and data access; SYS-05 governs approved versions; SYS-06 conducts scoped retrieval and explanation; SYS-07 protects assessment; SYS-09 traces access and SYS-11 provides separately controlled interfaces. Model/provider, conversion pipeline, indexing, embedding, storage, evidence formats and production data flows are not selected. Apply India learner-data storage and processing direction and separately assess provider terms. Candidate tests include unknown approval, unapproved lesson, protected key, cross-organisation query, handoff without recipient access, withdrawal and corrected-version lineage; they have not been performed. Legacy Academy technical ADRs are historical by default under D-435; applicable non-legacy canon and approved current obligations still need controlled review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 logical architecture from the named Level 1 sources; checks are proposals, not results. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-473); open decisions and unexecuted checks remain. |
