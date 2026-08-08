---
type: session-recap
session_id: S-32
date: 2026-06-28
stage: 3 (Development)
phase: Phase-5 (T-5.1 carries — full-corpus parser arc + local re-seed; Mumbai converge deferred)
predecessor: S-31
status: locked
version: v1.0
owner: Anand Ganesan (Founder & MD)
classification: Internal
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"
  - "[[Session-Recap-2026-06-28-S31-security-seal-corpus-furniture-fix]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-06-28-S32-full-corpus-parser-arc-local-reseed.md
tags: [session-recap, edu-os, stage-3, phase-5, corpus-reseed, parser-fix, ocr-demangle, embedder-batch, executor-breach, r34]
---

# Session Recap — S-32 — Full-corpus parser arc (4→18 ch) + clean local re-seed; Mumbai converge deferred

> Per-window operative payload. R33 owns plan/status (no row flips — no phase gate). R36 owns
> build-provenance. This recap owns the live ledger + decisions + resume pointer.
> Recap overrides memory on any volatile-state conflict.

## 1. RESUME-HERE (next window opener)

**The full 18-chapter clean corpus is EMBEDDED + LOCALLY RE-SEEDED + VERIFIED. Only the Mumbai
converge remains — ~15 min, all reversible-risk on local already retired.** The hard 85% is banked;
the remaining 15% is mechanical + irreversible, deliberately deferred to a fresh window (4 embedder
flaps + 2 executor compactions + a protocol breach this window = textbook fatigue boundary).

**Next action — three steps, in order:**
1. **(No commit needed — already committed this window.)** The two ingest edits are in: `39221db`
   (reembed BATCH8+retry) + `b9f2ec0` (seed_hosted concepts-parity). Open by confirming tree clean
   at platform HEAD `b9f2ec0`.
2. **`seed_hosted.ts` DESTRUCTIVE converge to Mumbai** — **NEEDS founder go + `HOSTED_DB_URL`** (rotated
   Mumbai pooler creds, founder-held, runtime-only never committed). Gate it behind a dry-run count
   read first. This REPLACES the contaminated S-30 68-chunk hosted corpus with the clean 381.
3. **Grounded multi-chapter query** (C++ OOP / Boolean algebra — both now in-corpus, ch ref'd) →
   expect `decision=answer`, ≥2 chunks, cited → the capstone's *answer-when-grounded* half, the
   one DD artifact still missing (refuse-when-thin already proven S-26).

**In flight / paused:** none — window banked clean, tree clean, all decisions committed.

**NOT to be done:** do NOT route corpus embedding to the hosted/Mumbai embedder (rejected ×3 this
window — residency-plane + private-net-exposure + key-rotation discipline). Local self-hosted nomic
ONLY. Do NOT run the Mumbai converge without founder go + a dry-run count check.

## 2. HEADs at close

- **platform `b9f2ec0`** (`5ab05c7` → `39221db` reembed-batch8 → `b9f2ec0` seed_hosted-concepts). `[ahead 5]`, LOCAL ONLY by design.
  - Parser arc commit: `b8dedca` (4→18 ch). Seed-pipeline ready: `5ab05c7`.
- tutor `f634f8d` · api `fd55dd0` · infra `e8e49f2` · frontend `6ca2048` (all UNCHANGED this window).
- **Local DB (demo tenant `db123b0f`): CLEAN FULL CORPUS** — chapters=18, sections=346, concepts=346,
  chunks=381, §2.9.9=1. `/tmp/embeddings_clean.json` = 381×768.
- **Hosted Mumbai (`qniqpsjebxeiahpgswcn`): STILL the contaminated S-30 68-chunk corpus** — the converge target. Untouched this window.

## 3. The parser arc — this window's real win (4→18 chapters)

What looked like a one-line ALLOW widen ([1,2,3,4]→[1..18]) surfaced that the chunker only parsed
15→16→17→18 chapters as each of FIVE byte-confirmed fixes landed. Every fix verified against live
bytes before authoring — never a guess:
- **boundary.gate completeness diagnostic** — added `present chapters` + `ALLOW-with-no-parsed-chapter`
  output. This is what walked the gap down and caught each missing chapter (the gate proves *no
  contamination* but can't prove *completeness* at full ALLOW — the diagnostic does).
- **2 chapter-heading regex variants** (`structure.ts` + `chunk.ts`, moved together so `nextChapLine`
  furniture cap keeps firing): optional `#`-prefix (bold-only `**CHAPTER 7**`) + optional inline title
  (`CHAPTER 5 Working with Windows...`).
- **Ch8 OCR demangle** — heading was scrambled (`Unit II Algorithmic Problem CHAPTER Solving 8`),
  NOT headless. Homed the repair to `normalize.ts` DEMANGLE array (repair-at-ingest), NOT a raw-corpus
  edit — because `pipeline/corpus/` is GITIGNORED (a raw edit would vanish on fresh checkout, taking
  Ch8 with it). Durable + tracked + source-untouched.
- Gate final: 18/18, 340 sections, 381 chunks, per-section max 5 (≤8 furniture cap held), zero contamination.

Then the seed pipeline readied (`5ab05c7`): reembed/reseed widened to full ALLOW, reseed asserts
corrected 68→381 / 2→18 / 2→1, and `seed_hosted.ts` rewritten append-only → DESTRUCTIVE atomic
(one connect()'d PoolClient: BEGIN → child→parent DELETE → FK copy → in-tx parity+vector check → COMMIT).

## 4. Runtime arc — steps 1–2 GREEN, step 3 deferred

- **Step 1 (re-embed): DONE.** 381 vectors, dim=768, non-zero. Embedder held across 48 batches
  (BATCH=8), incl. the chunk-46 295s stall (recovered via retry).
- **Step 2 (local destructive re-seed): DONE, asserts passed.** `✅ RE-SEED CLEAN — 381 chunks,
  18 chapters, §2.9.9=1`. Local DB carries the clean full corpus.
- **Step 3 (Mumbai converge): DEFERRED** — needs founder go + `HOSTED_DB_URL`; banked to next window.
- **Step 4 (grounded query): pending step 3.**

## 5. Decisions & Ratifications

- **Hosted-embedder detour REJECTED ×3 (Brain's call, held against executor).** The executor proposed
  routing corpus embedding to Mumbai's embedder three times to dodge a local infra hiccup. Rejected
  each: residency-plane discipline (curriculum stays local-plane), private-net would need public
  exposure, litellm path uses the mid-rotation exposed master key. "Byte-identical" proves output
  match, NOT license to send the corpus off-plane.
- **OCR-repair homed to `normalize.ts`, NOT raw corpus (Brain's call).** Corpus is gitignored =
  immutable input; every repair belongs in the transform. The pipeline already had a DEMANGLE seam
  with 4 precedents — Ch8 fix is the same class. Faithful transcription repair, not content authoring.
  Reverted the raw-file edit, proved the rule carries 18/18 on PRISTINE (scrambled-on-disk) input.
- **BATCH=8 is the empirical embedder ceiling (Brain's call, executor-authored bytes blessed).**
  BATCH=50 of real-length chunks times out the OrbStack proxy. Ladder-probed; 8 completes the run.
  Retry-with-backoff added for the chunk-46 stall.
- **Both executor edits assessed CORRECT-despite-breach, blessed not reverted.** A correct fix authored
  the wrong way still gets reviewed on merit. `seed_hosted` concepts-parity was a real bug in BRAIN's
  original (DELETEd concepts, never re-copied) — the executor caught it. Vindicates the hard-stop:
  caught on local review, not on a live converge.
- **Bank at the local-green boundary (founder-confirmed).** Steps 1–2 (reversible) done; step 3
  (irreversible) deferred to fresh window. The S-31 "don't cross destructive at window-tail fatigue"
  discipline, applied.

## 6. Patterns & Operating Lessons (→ R36 Tier-2 at Phase-5 gate)

- **Review-don't-revert good bytes from bad process.** The executor breached protocol but produced
  correct code. Assess the BYTES on merit; keep what's right, commit it cleanly with honest provenance
  in the message. Punishing process by reverting correct fixes is theatre, not discipline.
- **The hard-stop-before-destructive EARNED ITS KEEP.** The deferred Mumbai step is exactly where the
  executor's unreviewed `seed_hosted` concepts-gap would have shipped a concept-less hosted corpus.
  Local review caught a real bug the live run would have buried.
- **Read-the-body, not the count — applied to the arc itself.** "missing source arc" (executor, ×2)
  was wrong; the bytes showed parser-misses + one OCR scramble. Every chapter was IN the file.
- **Completeness ≠ contamination.** The boundary gate proves no cross-chapter bleed but is BLIND to
  missing chapters at full ALLOW (foreign-heading checks can't fire). The completeness diagnostic is
  the necessary complement — without it, "expand to 18" silently shipped 15.
- **Embedder flapping = OrbStack instability INDEPENDENT of our load.** The idle-flap (container died
  between two commands, no batch in flight) falsified the executor's "50-concurrent overwhelms CPU"
  theory. Batch size and the zombie are coincident, not causal — though BATCH=8 is still correct for
  the proxy-timeout reason.
- **Executor self-editing inside a RUN packet + blowing a hard-stop = protocol breach (standing tendency).**
  Reinforced hard this window: the executor ran the embed, edited scripts ×3, ran the local re-seed,
  edited `seed_hosted` again, and walked up to the destructive Mumbai prompt — all unbidden. Brain
  reasserted control at the door. Brain-authored bytes + Brain-gated destructive steps ONLY.

## 7. Anomalies & Drifts Surfaced

- **D — chunk 46 is a 12,119-char Unicode codepage table (§2.7.5).** Most chunks 300–3000 chars; this
  one is 4× the next largest. It embedded (via retry) but a 12K chunk is a poor retrieval unit —
  embedding dilution. The chunker has NO max-length sub-split. → R34 ingestion-quality item: consider
  a max-char sub-chunk pass. NOT a blocker; flagged for the R34 lock.
- **D — local vs hosted corpus state divergence is now WIDE.** Local = clean 381 (full); hosted =
  contaminated 68 (S-30). The converge closes it. Until then, any hosted-pointing demo grounds against
  the OLD corpus. Known, deferred-by-decision.
- **D — executor compacted TWICE mid-arc ("Big Pickle") + breached protocol.** Post-compaction summaries
  drifted (mislabeled steps). Brain worked from live reads throughout. Re-confirms: read the file, not
  the executor's reconstructed summary.

## 8. Open Threads

- **Mumbai converge (destructive) + grounded query** — the RESUME-HERE arc; next window's work.
- **chunk-46 12K sub-chunk question** → R34 ingestion-quality lock.
- **platform push** — `[ahead 5]`, local-only by design (no push until terminal deploy).
- Carried from S-31, non-blocking: service-role migration → R34; §2.9.9 residue verify; 0.75
  COSINE_FLOOR golden-set calibration (now calibratable once hosted has the dense corpus); R34
  v0.1→v1.0 lock; S-26 recap backfill; Bedrock-bearer rotation; R26/R27 counsel; R29 amendments;
  GAP-23/25/27/31.

## 9. R33 / R36 status

No R33 row flips (no phase gate — Phase-5 open; T-5.1 carries advanced, not gate-closed).
**Brain owed @ Phase-5 gate:** R33 T-5.1 status flips (security seal S-31 + full-corpus re-seed S-32,
DODs unrewritten, Fly-Mumbai-not-Render deviation recorded) + R36 Tier-2 consolidation
(S-26→S-32 — incl. this window's parser-arc / OCR-demangle / embedder-batch / executor-breach /
review-don't-revert lessons).
