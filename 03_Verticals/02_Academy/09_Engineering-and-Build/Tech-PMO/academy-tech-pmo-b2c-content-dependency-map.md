---
title: "Academy Tech PMO — B2C content dependency map, T13–T28 (v0.1, draft)"
type: vertical-kb
status: draft
version: v0.1
date: 2026-12-04
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, b2c, content, dependency, seed]
---

# B2C content dependency map, T13–T28 (v0.1, draft)

Purpose: show which B2C tasks can be built now against the seed content, which need the held content reviewed first, and which need Founder decisions unrelated to content. This is a planning map. It does not approve any seed, publish any content, or change the task plan.

Source: `academy-content-seed-manifest-v0.1.tsv` (corrected 2026-12-04, see its change record in the seed instructions). Counts below use the corrected decisions.

## 1. Content state at this date

| Group | Seed (load now, unpublished) | Held for review | Blocked on Founder or other |
|---|---|---|---|
| AG learner lessons | 16 | 9 (lesson-token review) | 25 AG "internal guidance" companion files (faculty-internal, not learner) |
| FDE learner lessons | 34 | 2 (lesson-token review) | — |
| AG practice, activities and cases | 0 | 31 (non-lesson review, includes tutor guidance) | — |
| FDE practice and scenarios | 0 | 52 (non-lesson review) + 14 draft (incl. 12 industry scenarios) | — |
| Assessment and certification | 0 | AG 5 review-needed, 3 review; FDE 8 review-needed, 6 review | 5 protected assessor files, never learner-visible |
| FQP (`05_Faculty-and-Delivery`) | 0 | 18 faculty-internal (AG 12, FDE 6) | 49 FQP files await Founder confirmation |
| Audio | not seeded (separate team) | — | Audio keys from dictionary v0.3 |
| Persona and charter | not seeded | — | T17 Founder decision |

Lesson-token review (11 files) includes AG M1 L3 "understanding an AI use case", AG M4 L2, AG M5 L1, L2 and L4, AG M6 L1, AG M8 S01 to S03, FDE M1 U2 L3 and FDE M2 U3 L1. Several are learner lessons. Arena 1 decides each before loading.

## 2. Task-by-task map

| Task | Needs from content | Status | Can start now? |
|---|---|---|---|
| T13 Curriculum publish and read interface | Versioned lesson records with lineage (manifest path, Drive ID, MD5, version) | Seed 50 lessons ready to load, unpublished | Yes. The interface can be built and tested on the 50 seeded lessons. Publishing stays a separate step. |
| T14 Discovery, free preview, entitlement path | First two AG lessons (`ag-m01-l01`, `ag-m01-l02`) and first two FDE lessons (`fde-m01-u01-l01`, `-l02`) | All four are in seed | Yes. FDE beyond preview needs verified AG completion, which is logic, not content. |
| T15 Lessons, audio interface, progress and recovery | S05/S06 sequence, lesson text, audio object keys | Lessons in seed. Audio not seeded. | Partly. The written fallback must work without audio. Learner release needs approved English audio. |
| T16 Formative practice and FDE scenario selection | AG lesson-practice activities; FDE lesson activities (F1–F5); 12 industry scenarios | Activities held for review. Scenarios are `draft`. | No, for scenario selection. Scenarios need Arena 1 review and a status change. Practice can use a stub until then. |
| T17 Persona audience, charter and source boundaries | Founder decision | Not content | No. Founder decision. |
| T18 Lumi interaction and optional memory | Entitled lesson content (from T15) and T17 decision | Depends on T15 and T17 | No, until T17. Simulate with fixture content. |
| T19 Orbi support and human route | Support content, T17 decision | Not seeded | No, until T17. |
| T20 Persona denial, Nex, safe-stop | Governance rules | Not content | Partly. Rules are in the vault. |
| T21 Offer, terms, sandbox provider | Price, terms and provider | Founder and provider decisions | No. Not invented. |
| T22 Orders and payment evidence | T21 | Blocked | No. |
| T23 Entitlements, validity and expiry | Programme structure (`00_Programme-Definition` held) | Programme definition held | Partly. Logic can be built with fixtures. |
| T24 Plans, checkout, communications | T21–T23 | Blocked | No. |
| T25 Protected submissions and receipts | Applied project brief, S09 content | Held (review-needed and hold) | Partly. Build with fixtures; content follows review. |
| T26 Recorded AI-conducted Professional Review | Professional Review content, AI conversation guide | Held (review-needed) | No, until review. Notice text needs Founder approval. |
| T27 Human assessment path, outcome and certificate | Independent Human Decision standards, certificate proposal | Review-needed. Certificate proposal is a proposal, not an approved design. | No. |
| T28 Self-funded FQP candidate placement | FQP files (49) | Founder decision on FQP scope and placement | No, until Founder confirms. |

## 3. What this means for sequencing

1. **Now, no content dependency:** T13 (interface and lineage on the 50 seed lessons); T14 (preview and entitlement logic); T23 logic with fixtures; T25 and T26 build against fixtures; T15 written fallback.
2. **After Arena 1 review (one pass):** the 11 lesson-token files, the AG and FDE activity and practice files (T16), and the 12 FDE scenarios (T16 scenario selection). This is the priority review because it unblocks T16.
3. **After Founder decisions:** T17 (persona charter), T21 (offer and terms), T28 (FQP scope), and the FQP content (49 files).
4. **Not content work:** protected assessor materials are never loaded. Certificate issuance and assessment decisions are human-controlled.

## 4. Risk notes

- FDE scenario selection depends entirely on the 12 industry scenarios, which are `draft`. If the Founder wants T16 without review, a stub must be labelled as a stub, never seeded as approved content.
- The first manifest overstated the seed count (197). The corrected count is 50. Any earlier message or plan row that quoted 197 is superseded.
- Fixture content used for tests must be labelled synthetic and kept out of learner-visible stores.

## 5. Change record

| Revision | Change |
|---|---|
| v0.1 (2026-12-04) | First version. Mapped T13–T28 against the corrected seed manifest (seed 50; FQP and internal holds separated). Draft for Founder review. |
