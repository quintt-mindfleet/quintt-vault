---
type: session-recap
status: locked
version: v1.0
session_id: S-49
date: 2026-07-02
stage: 3 (Development)
phase: 6 (Frontend) — OPEN, gate NOT run
resumed_from: S-48
scope: Edu OS only
---

# Session Recap S-49 — Tutor Chat Wire + Defect-2a Citation Carry

## RESUME-HERE
- **Next action:** Defect-2b (frontend) — replace the `⛨ governed\n` text-prefix
  hack in TutorChatModal with a properly styled governed-abstain bubble, THEN
  eyeball the abstain path on screen (photosynthesis / off-curriculum query).
  The answer path is browser-proven; the abstain path has NEVER been watched render.
- **Before first packet:** confirm a working executor is available.

## HEADs (this window)
- edu-os-frontend: `fe511e2` (tutor chat wire) ← also carries S-49 prior `36dfefa`, `5bb1da1`
- edu-os-tutor:    `4b9d1f2` (Defect-2a chapter_id carry)
- Unpushed carry (from S-48, still owed a push): edu-os-api 15 commits ahead of remote;
  edu-os-platform prior-carry commits.

## Completed ledger (this window)
1. **Tutor chat wire — COMMITTED & browser-proven** (`fe511e2`)
   - Real `tutorRelay()` in queries.ts → governed `/v1/tutor/relay`; TutorChatModal
     Learning tab swapped from setTimeout mock to real fetcher. Eng/Support tabs kept
     mock by design (B2C residue, governed tutor would abstain on all non-curriculum).
   - session_id minted once per modal-open (crypto.randomUUID); history sliced last-6.
   - Answer path rendered clean in browser (real §2.1 corpus, inline citations footer).
   - Abstain path rendered as `⛨ governed` text (hack — see Defect-2b, PENDING eyeball).
2. **Defect-2a (citations) — COMMITTED & RUNTIME-PROVEN** (`4b9d1f2`, 8 files)
   - `chapter_id` carried SELECT (vector+keyword) → RRF fusion → citation build → relay.
   - `[Source N]` regex RETIRED → one citation per above-floor grounding chunk, deduped.
   - Tutor-side `Citation` type aligned chunk_id→chapter_id (aligned TO frozen T-6.2
     api contract; frozen contract NOT changed).
   - Runtime proof: live turn returned decision=answer, 4 citations each with real
     chapter_id UUID, one-per-grounding-chunk (§2.1/§1.4/§2.2/§9.11), scores
     0.849/0.797/0.771/0.761 all above floor, model=tutor-default, latency 8412ms.
     Consistent citations ↔ retrieved_chunk_ids ↔ similarity_scores. NOT a mock.
3. **DB integrity — VERIFIED end-to-end** (S-48 corruption hypothesis CLOSED with proof)
   - Referential integrity zero orphans (6 checks); RLS force=t on all 6 governed tables;
     corpus intact; embeddings null=0/wrongdim=0.
   - Backup `eduos-verified-20260701-232021.sql` (7.1MB) restored to throwaway DB —
     all 11 tables MATCH on count + md5 checksum. Backup is faithful and restorable.
   - Verdict: recovery did NOT corrupt/erase. "Every frontend touch breaks" = integration
     debt surfacing for the first time (all surfaces were mock-built, never integrated).

## Decisions / rulings (this window)
- **Defect 1 (raw 0x0a in relay JSON) — CLOSED as NON-DEFECT.** Browser client parses raw
  newlines fine (proven on screen); only Python strict json.tool chokes (diagnostic artifact).
  Hono c.json() escapes correctly in isolation; no middleware re-touches body. DO NOT "fix" —
  a relay string-replace hack was proposed and REJECTED (over-fix trap). DD-hardening note only:
  if a strict downstream consumer is ever added, fix serializer at relay then.
- **AR-Q3 → Option 2:** concept-loop as centrepiece; module-complete derived; sections without
  native assessment items render read-only. Pacing = invisible soft-gate (no visible timer —
  locked minor-protection invariant).
- **Lesson 4-block content fork:** render-only-certified chosen for now. Options (b) authored-
  pedagogy content-op + amendment / (c) runtime-generate REJECTED (moat breach) remain AG's
  future call. LessonRenderer was dormant BUILT (SPEC-P003 §3), not a vault gap.
- **Citation source_path** = internal corpus anchor (`class11-cs.md#2.1`) — correct provenance
  ref for demo/DD, NOT a browsable URL. "Click citation → open lesson section" logged as future
  frontend feature, not a defect.

## Carries / open threads
- **[SAFETY] Backup off-machine: UNSURE** — copy `eduos-verified-20260701-232021.sql` off the
  machine; unconfirmed as of S-49. The one open safety gap.
- **[INFRA] Persisted-volume fix** — durable S-48 root cause (bind-alias not persisted; naive
  supabase stop/start can mount empty). Own careful packet, not yet done.
- **[INFRA] Fly credential-rotation** (litellm-master + Bedrock-bearer + DATABASE_URL) — a
  DELIBERATE future task. NOTE: a stray rotation command surfaced from paste buffer this session
  but did NOT execute (no fly output) — hosted secrets UNTOUCHED, no accidental state change.
- **[CORPUS] 2 zero-vector chunks + 1 orphan chunk + §1.2 dirty-data duplication** — corpus
  re-ingest lane (edu-os-platform); pre-existing, survives restore (proves it's ingestion
  artifact not corruption).
- **[FRONTEND] AR-Q3 conditional** — api needs `has_assessment` signal so "Continue to
  Assessment" renders conditionally (currently section payload has no assessment field).
- **[GIT] Push debt:** api 15 commits ahead; platform prior-carry.
- **AG PENDING vault call:** 4-block authored-pedagogy content-op + amendment vs single
  ContentBlock sufficient for demo.

## Phase-6 gate
NOT run. 0/10 rows gate-closed (correct — R33 cadence flips rows at PHASE GATE only, never
per task). No R33/R36 status flips this session.
