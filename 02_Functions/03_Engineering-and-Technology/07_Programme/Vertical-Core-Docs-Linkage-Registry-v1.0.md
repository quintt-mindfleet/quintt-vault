---
title: "Vertical ↔ Function Linkage Registry — Academy Platform"
type: registry
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Programme/Vertical-Core-Docs-Linkage-Registry-v1.0.md"
tags: [registry, linkage, academy-platform, vertical, engineering, governance]
related:
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[AI-Governance-Experience-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
  - "[[MindFleet-Academy-Platform-Technical-Status-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Academy-Platform-Master-KB-v1.0]]"
  - "[[Academy-Pilot-Readiness-Blueprint-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Academy-Platform-Infra-Spec-v1.0]]"
  - "[[Academy-Platform-Frontend-Spec-v1.0]]"
  - "[[Design-System]]"

persona_routing:
  - ctopod
  - pmopod
  - masterpod


# Vertical ↔ Function Linkage Registry — Academy Platform

`03_Verticals/03_MindFleet-Academy-Platform/` holds **thirty-six documents** — architecture, specs, six vertical ADRs, five build guides, six design records, and the pilot-readiness PMO. `02_Functions/03_Engineering-and-Technology/` holds the **current programme**: the delivery roadmap, the hosting ADR, the experience doctrine, the completion tracker and the build packets.

Until 30 October 2026 the two had never been reconciled. Nothing in the vertical pointed at the programme, nothing in the programme pointed at the vertical, and the two had begun to disagree about facts as basic as **where the product runs**.

This registry is the join. It states the authority rule, lists every vertical document with the function document that governs it today, and records the contradictions rather than quietly resolving them in one direction.

## §1 The authority rule

> **The vertical says what the product is. The function says what we are doing about it now.**

That is the whole rule, and it cuts both ways:

- **Durable truth lives in the vertical.** The data model, the RLS posture, the assessment integrity model, the corpus boundary, the repo topology, the tutor's retrieval design — none of this changes because a hosting decision changed. A function document that contradicts a vertical spec on *product substance* is wrong.
- **Dated decisions live in the function.** Where to host, which region, which palette, what ships first, what a demo must prove, which risk is open. A vertical document that states a dated decision as fact is **stale, not authoritative** — and it becomes stale silently, because nothing in the vertical knows the programme moved.

The failure mode this prevents is specific and has already happened once. The vertical's Infra Spec says the frontend deploys to **Cloudflare Workers**. The live system runs on **Fly.io**. The programme now targets **AWS**. Three documents, three answers, all still marked `Specified` or `living`, none of them wrong when written. That is not a documentation problem, it is a decision-history problem — and it is why the vertical documents now carry a programme-link banner rather than edited prose.

## §2 What changed on 30 October

| Decision | Before | After | Recorded in |
|---|---|---|---|
| Hosting | Fly.io | **AWS**, EC2 + ALB, lift-and-shift | [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] |
| DNS authority | Cloudflare (target), Fly (actual) | **Wix** — `quintt.co.in` is registered and managed there | ADR-ENG-002 v1.1 |
| Route53 | assumed required | **removed** — one CNAME to the ALB, ACM validated in Wix | ADR-ENG-002 v1.1 |
| Region | `sin` (Fly) | **`ap-south-1` Mumbai** | ADR-ENG-002 v1.1 |
| Palette | "no signal colour" taste judgement | **official Quintuple palette, measured for WCAG** | [[AI-Governance-Experience-v1.0]] v1.1 |
| Sequence | implicit | **Track A hosting → Track B experience**, B0–B6 | [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] |

Each of these contradicts at least one vertical document. None of those contradictions is a defect in the vertical document — they are the ordinary consequence of a governing decision landing after the document was frozen.

## §3 The document map

`Authority` is the function document that governs the vertical document today. `Divergence` names the specific statement that is no longer true.

### §3.1 Controlling documents (root)

| Document | Type · Status | What it decides | Authority today | Divergence |
|---|---|---|---|---|
| [[MindFleet-Academy-Platform-Blueprint]] | Foundation · v1.0 | The product's reason to exist, Phase 1 + Phase 2 shape, stack choices | Roadmap | none — still the strategic source |
| [[Academy-Platform-Master-KB-v1.0]] | vertical-kb · living v1.0.1 | The routing map into the vertical | this registry | none — but it routes to no function document |
| [[Academy-Pilot-Readiness-Blueprint-v1.0]] | PMO · v1.0 | **Gates, workstreams, verification backlog, load-test and DPDP plans** | Roadmap + tracker | **heaviest overlap in the vault** — see §4 |
| [[academy-platform-research-report-v1.0]] | research · v1.0 | Recon that preceded the build | — | historical; no action |
| [[curriculum-source-map-v1.0]] | map-of-content · draft v1.0 | Lesson → source mapping, 25 lessons | Independent | none |

### §3.2 Architecture

| Document | Type · Status | What it decides | Authority today | Divergence |
|---|---|---|---|---|
| [[Academy-Platform-System-Architecture-v1.0]] | vertical-kb · living v1.0 | The nine-layer topology; every layer and its owner | ADR-ENG-002 | **Cloudflare Workers** stated as the layer-1 compute and frontend runtime; §409 already carries a Fly reconciliation note that is itself now dated |
| [[Academy-Platform-Tutor-Architecture-v1.0]] | vertical-kb · living v1.0 | Retrieval, abstention, audit hard-stop | Independent | none |
| [[Lesson-Module-Architecture-v1.0]] | vertical-kb · living v1.1 | The lesson module and renderer | [[AI-Governance-Experience-v1.0]] | none in substance; B3 will change the presentation |
| [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] | vertical-kb · **locked** v1.0 | What may enter the corpus, and how | Independent | none |

### §3.3 Specs

| Document | Type · Status | What it decides | Authority today | Divergence |
|---|---|---|---|---|
| [[Academy-Platform-Spec-Registry-v1.0]] | registry · living v1.0 | The index of all nine specs | this registry | routes to no function document |
| [[Academy-Platform-Infra-Spec-v1.0]] | Spec · Specified v1.0.1 | CI/CD, deploy, secrets, observability, RAGAS-CI | **ADR-ENG-002** | **six Fly/Cloudflare statements.** Frontend deploy named as Cloudflare Workers; no AWS anywhere; no ALB, no ECR, no SSM |
| [[Academy-Platform-Frontend-Spec-v1.0]] | Spec · Specified v2.0 | Component inventory, routing, a11y, renderer | [[AI-Governance-Experience-v1.0]] | §197 correctly records Fly and `learn.quintt.co.in` — **the domain is wrong**, and B0–B6 supersede the visual posture |
| [[Academy-Platform-Platform-Spec-v1.0]] | Spec · Specified v1.0 | Migrations, deploy gate, org/programme dimensions | tracker (**R-1**) | silent on the `0061` vs `0099` ledger gap |
| [[Academy-Platform-API-Backend-Spec-v1.0]] | Spec · Accepted v1.0 | Routes, contracts, error model | Independent | none |
| [[Academy-Platform-Tutor-Spec-v1.0]] | Spec · Specified v1.0 | Tutor behaviour against ADR P-001/P-003 | Independent | none |
| [[Academy-Platform-Assessment-Engine-v1.0]] | Spec · Accepted v1.0 | Assessment integrity, item binding | Independent | none |
| [[Academy-Platform-Data-Model-and-RLS-v1.0]] | Spec · Accepted v1.2 | ~34 tables, RLS on all | Independent | none |
| [[Academy-Platform-Contract-Registry-v1.0]] | registry · Living v1.0 | OpenAPI contract registry | Independent | none |

### §3.4 Vertical ADRs

All six are decision records and **none of them is invalidated by the programme**. They are listed so the boundary is explicit: a locked ADR is superseded only by another ADR, never by a roadmap.

| ADR | Locks | Status | Still governs |
|---|---|---|---|
| [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] | LiteLLM as the inference seam; provider portability | locked | **yes** — and it is why GLM-only today is a configuration, not an architecture |
| [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] | Vector store choice | locked | yes |
| [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] | RAG pipeline shape | locked | yes |
| [[Academy-Platform-ADR-P004-Repo-Topology-v1.0]] | The five-repo topology | locked | **yes** — and it is the reason the relay is one repo at a time |
| [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]] | Assessment integrity | locked | yes |
| [[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]] | OpenAPI-first, drift = build fail | locked | yes |

**Note on P-001.** It names a LiteLLM host. The *seam* is the decision and it survives; the *host* moves to the EC2 instance with everything else. No amendment needed — a host is configuration.

### §3.5 Build guides

**The one real collision in this vault.** The vertical owns `BUILD-AP-001` … `BUILD-TU-001` — five build guides, one per repository. `02_Functions` owns `BUILD-CI-005`, `BUILD-CONTENT-008`, `BUILD-AWS-010`, `BUILD-FE-011`. Two families, the same idiom, different registries.

| Document | Guides | Relationship to the packet family |
|---|---|---|
| [[BUILD-AP-001-academy-api-v1.0]] | academy-api | the vertical build guide; packets are the *current work*, guides are the *standing shape* |
| [[BUILD-FE-001-academy-frontend-v1.0]] | academy-frontend | **closest neighbour:** `BUILD-FE-001` here and `BUILD-FE-011` in [[Build-Packets-Index-v1.0]] |
| [[BUILD-PL-001-academy-platform-v1.0]] | academy-platform | standing shape |
| [[BUILD-TU-001-academy-tutor-v1.0]] | academy-tutor | standing shape |
| [[BUILD-IN-001-academy-infra-v1.0]] | academy-infra | **superseded for the migration** by `BUILD-AWS-010` |

The numbering does not collide — `FE-001` and `FE-011` are distinct — but the *names* are one character apart, and both are prefixed `BUILD-FE`. The rule going forward: **vertical `BUILD-xx-NNN` guides describe how a repository is built; `02_Functions` packets describe work to be executed now and live in [[Build-Packets-Index-v1.0]] only.** A packet is never filed in the vertical.

### §3.6 Design

| Document | Type · Status | What it decides | Authority today | Divergence |
|---|---|---|---|---|
| [[Design-System]] | brand-design · living v0.3 | The 32 named tokens, type scale, the governance-first UI principles | **[[AI-Governance-Experience-v1.0]] §palette** | **missing `#9B6FC4` and `#3B82F6`.** Five of seven palette values and their darker steps are present; the brand primary and the signal colour are not |
| [[Academy-Platform-Frontend-Design-Thinking-AP-S6-2026-08-14]] | architectural · living v1.0 | Design thinking before mocks | AI-Governance-Experience | the "no signal colour" judgement is struck |
| [[Academy-Platform-Frontend-Phase2-Scope-of-Work-v1.0]] | plan · living v1.0 | Phase 2 frontend scope | Roadmap Track B | B0–B6 is the current scope |
| [[Academy-Platform-Frontend-Phase2-Kombai-Design-Instructions-v1.0]] | plan · living v1.1 | Tool-specific design instructions | AI-Governance-Experience | none |
| [[Academy-Platform-Onboarding-Wizard-Decision-AP-S7-2026-08-26]] | decision-log · approved | First-run role-based onboarding | Independent | mentions Fly in a dated context; correct when written |
| [[PH5-self-paced-curriculum-validation]] | release record | Self-paced conversion validation | Independent | historical |

## §4 The PMO overlap — the pilot blueprint is the one that needs work

[[Academy-Pilot-Readiness-Blueprint-v1.0]] is the most operationally specific document in the vertical: gates, workstreams, a verification backlog of numbered questions, a load-test protocol and a DPDP plan. Several of its open items were answered after it was written, and it has no mechanism to notice.

| Item in the blueprint | Current state | Where the answer now lives |
|---|---|---|
| **V-05** — `fly platform regions` for `bom` availability | **moot.** The question was whether Mumbai is possible *on Fly*. Fly is being left | ADR-ENG-002 — `ap-south-1`, on AWS |
| **V-07** — which Fly app serves `learn.quintt.co.in` | **answered and then invalidated.** Six apps inventoried; the domain itself is now the open question | ADR-ENG-002 v1.1 + **R-8** |
| **V-08** — production Fly secrets inventory | **answered.** Names only, inventoried 29 Oct; becomes SSM parameters | `BUILD-AWS-010` Step 4 |
| **C7** — residency gap, "move Fly and Supabase to Mumbai" | **half-answered.** Mumbai arrives with AWS; Supabase stays where it is | ADR-ENG-002; risk **R-3** accepted |
| **B3** — Fly health and headroom | **superseded.** Fly is not being kept healthy, it is being left | `BUILD-AWS-010` Steps 4–7 |
| **F1** — load test, 200 concurrent learners | **still open, and now the highest-value unrun test.** It is the only evidence for R-7 | Track A, after cutover |
| **F5a** — DPDP minimum: consent withdrawal, processor list, age declaration | **still open, and the processor list is now wrong** (it names Fly Singapore) | needs a new row |

That table is the argument for this registry existing. None of those items is wrong. They simply stopped being current, and nothing in the vault was watching.

## §5 Frontmatter compliance debt

Measured across all thirty-six documents on 30 October. **This is pre-existing drift and is recorded here, not fixed here** — a status is a judgement about a document's authority, and guessing it would coin authority that no one granted.

| Defect | Count | Documents |
|---|---|---|
| `status` not in the sanctioned enum `{draft, living, locked, superseded, archived}` | **21** | `Accepted` (6 specs/ADRs), `Specified` (4), `Living` (2), `PROPOSED` (1), `approved` (1), `Foundation…` (1), plus 6 with no status at all |
| `type` absent, or `doc_type` used in its place | **17** | the nine specs, five build guides, three design records — the vertical predates the §6.2 enum |
| `last_updated` absent | **17** | the same group |
| `vault_path` absent or not `Quintuple-KB/`-prefixed | 12 | the specs and build guides |
| No frontmatter at all | 2 | [[PH5-self-paced-curriculum-validation]], [[academy-platform-research-report-v1.0]] |

**Tracked as `N-82`.** It is mechanical work with a judgement component, and it is deliberately not folded into a documentation-linkage change: a sweep that rewrites thirty-four frontmatter blocks cannot be reviewed, and the one field that matters — `status` — is exactly the field that must not be inferred.

**One document was normalised on 30 Oct** — [[Academy-Pilot-Readiness-Blueprint-v1.0]], whose `status` was the prose sentence *"PROPOSED (Brain / masterpod) — for hand-off to Engineering (ctopod)"*. It now reads `status: draft` with the original string preserved verbatim in `status_note`, and gained `type: plan`, `last_updated`, `owner`, `classification`, `vault_path` and `tags`. That mapping is safe because the document says of itself that it is *"a planning artefact only"* and *"NOT canonical"* — `draft` is what it already claimed to be, in the vocabulary the vault actually sanctions. The remaining twenty documents are left alone because their status strings are judgements — `Accepted`, `Specified`, `Living` — and translating those requires knowing what authority was granted, which is the Founder's call, not a sweep's.

## §6 What was changed in the vertical on 30 October

Every one of the thirty-six documents gained a **programme-link banner** immediately below its frontmatter, naming the function documents that govern it. Where a document's frontmatter parses as valid YAML with a `related:` list, this registry was appended to that list.

**No prose was rewritten. No `status` was changed except the two named above. No figure, spec or decision inside a vertical document was altered.**

That is deliberate, and it is the point. The correct fix for a document that states a superseded fact is not to edit the fact — it is to make the supersession visible in both directions, so the next reader knows which document to believe and the next editor knows the document has a live relationship with the programme. Silent edits to locked specs are how a knowledge base stops being trustworthy.

## §7 The rule going forward

1. **A decision that changes a vertical document's facts is not finished until this registry has a row for it.** Not a rewrite of the vertical — a row.
2. **A new function document links to every vertical document it touches**, in its `related:` block, on the day it is created.
3. **A vertical document is never edited to reflect a dated decision.** It gains a banner and a registry row, because the next dated decision will supersede this one too.
4. **A packet never lives in the vertical.** `BUILD-xx-NNN` in `03_Verticals/` is a build guide; in `02_Functions/` it is a packet.
5. **The vertical wins on product substance. The function wins on what we do next.** When they disagree about that second thing, the function is right and the vertical is stale — and the banner is how you can tell.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial registry. Maps all thirty-six vertical documents to their governing function documents, records the three-way hosting contradiction (Cloudflare Workers · Fly · AWS), the answered-and-invalidated PMO items in the pilot blueprint, and the twenty-one-plus frontmatter defects as `N-82`. Establishes the authority rule: vertical for product substance, function for dated decisions. | masterpod (Strategy & Capital) |
