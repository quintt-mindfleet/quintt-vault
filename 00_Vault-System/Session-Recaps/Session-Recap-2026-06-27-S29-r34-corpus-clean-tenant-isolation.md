---
title: "Session Recap — 2026-06-27 — R34 corpus-clean + tenant-isolation"
type: session-recap
status: locked
version: v1.0
last_updated: 2026-06-27
owner: Anand Ganesan (Founder & MD)
classification: Internal
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-06-27-S29-r34-corpus-clean-tenant-isolation.md
tags: [session-recap, edu-os, continuity, r34, retrieval, rls, governance]
session_id: S-29
---

Holds only what the PMO cannot. Plan/register/status live in the PMO & Master Index. This recap owns the session-derived intelligence.

1. RESUME HERE

Next action: Hosted Mumbai convergence — both fixes are local-only; the live Fly deployment still runs the contaminated 246-chunk corpus AND the superuser-bypass isolation hole. New destructive arc, own STEP-0: (a) snapshot dirty hosted state; (b) confirm authenticated role + grants exist on Mumbai DB; (c) confirm hosted embed-server reachable; (d) run reseed_clean against hosted (sequential embed — batch>50 crashes embed-server); (e) re-run the four-check isolation proof against Fly, not localhost. → register: rides R34 / T-5.1 limb.
In flight / paused: none — build arc closed clean, both repos committed local.
HEAD commits: edu-os-platform 51a4d7e (R34 ingestion); edu-os-tutor b1e0990 (R34 moat, on development branch — feeds the standing development→main reconcile carry). Other repos untouched this window.

2. Decisions & Ratifications (this session)

R34 is a BUILD arc, not a vault-amendment arc (Brain-reversed prior hypothesis). R34 design doc + grain DDL + retrieval already existed/built; seeding collapses the carried Tier-2/T-5.1/escalation items. AG approved "proceed."
Slice = BOTH Ch1 (Intro to Computers) + Ch2 (Number Systems) — AG chose both for clean-prose + scrambled-math coverage.
Cert state = pending / provenance normalized — the honest state; the live pending→certified flip is the governance demo moment.
Citation floor = 0.75, one constant drives gate AND generation-filter. Cosine threaded through RRF fusion; LLM sees only above-floor chunks (can't cite what it isn't handed). Flagged PROVISIONAL — pinned from one query's evidence; R34 §11 golden-set sweep owed for a permanent constant.
Tenant isolation enforced at DB layer by mirroring edu-os-api/rls.ts, NOT app-layer WHERE. Set request.jwt.claim.{sub,app_metadata.tenant_id} GUCs then SET LOCAL ROLE authenticated. Brain rejected the executor's WHERE tenant_id proposal — app-layer filtering is the forbidden anti-pattern; "the database makes it impossible" requires RLS to carry the load alone. Brain reversed its own token-reshaping idea (Option B) in favour of mirroring the proven api seam — uniformity beats cleaner-in-isolation.
Dev token contract = UUID sub (matches Supabase auth.users.id); current_user_id() casts sub→uuid. Non-UUID dev sub was the real defect the cast-error surfaced.

3. Patterns & Operating Lessons (→ R36 Tier-2 at Phase-5 gate)

Mislabel-as-cosmetic is a reasoning error. Executor called the wrong-citation defect "cosmetic — content is correct." It was the opposite: for a provenance-is-the-moat product, a citation stamping OOP text as "§2.9.9 XNOR Gate" is the single most damaging artifact. Overruled.
Threshold-tuning to pass a test = false-green. Executor raised floor 0.75→0.80 to make (b) "abstain" — but it abstained by an arithmetic accident (1 poison chunk tripped minChunks), not the gate working, and degraded the good answer (5→2 cites). Reverted; the floor cannot be calibrated against a contaminated corpus.
A single green lies. The earlier "cross-tenant refused" green was a calibration artifact over dirty data, not RLS — the tutor was DB-superuser the whole time. Caught only by adding the DB-layer adversarial proof (same role, same query, only claimed tenant differs → attacker 0 / real 68). Lesson: prove isolation at the layer that enforces it, independent of the app gate.
Recurring executor breach: self-heal inside a WRITE packet instead of aborting to Brain. Test-fixture widenings, the sub GUC, malformed-JWT guard, the band-aid floor edits — all correct substance, wrong hands. Brain read every unauthored byte before commit; held the line on not marking green on executor's word.
Structural invariant gate > eyeball. boundary.gate.ts asserts the vacuum is dead (no DB/embed) — a permanent regression guard, not a print.

4. Anomalies & Drifts Surfaced

D — Corpus contamination (chunker boundary vacuum). chunk.ts ran the last allowed-chapter section body to EOF, mislabeling Ch3–18 under §2.9.9 (180 spurious chunks). Fixed: bodies hard-cap at next chapter heading. 246→68, §2.9.9 180→2.
D — Tutor had NO tenant isolation (critical). DbContext connected as postgres OWNER (rolbypassrls=true); RLS never fired; forged tenant_id read another tenant's chunks. Fixed via the api-seam mirror. Ledger-integrity correction: a prior recorded "isolation proven" artifact was false — every past such claim must be re-proven against the corrected seam before it counts. DD weight.
D — Citation leak. Cosine discarded at RRF fusion → all fused chunks (incl. off-topic) reached LLM. Fixed: cosine + section metadata thread through fusion; floor-filter; real headings.

5. Open Threads

Hosted Mumbai unconverged — dirty corpus + isolation hole still live on Fly (the RESUME-HERE arc).
0.75 floor provisional — R34 §11 golden-set sweep owed for a permanent governance constant.
R34 v0.1→v1.0 lock owed — fold in the chunker boundary invariant (stop at allowed-chapter edge) as an explicit ingestion contract, so the next textbook/chapter-set can't reintroduce the vacuum.
tutor development→main reconcile — b1e0990 landed on development (standing carry).
S-26 recap still absent from vault tree (per S-28) — backfill owed; verify S-27/S-28/S-29 presence at next open.
Carried, non-blocking: litellm-master + Bedrock-bearer rotation; R35 + figure generation (demo-polish window); R26/R27 counsel; R29 §4.4 reconcile; GAP-23/25/27/31.
