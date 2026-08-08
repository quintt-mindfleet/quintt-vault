---
type: session-recap
session_id: S-31
date: 2026-06-28
stage: 3 (Development)
phase: Phase-5 (T-5.1 carries — security-arc seal + corpus furniture-contamination fix)
predecessor: S-30
status: locked
version: v1.0
owner: Anand Ganesan (Founder & MD)
classification: Internal
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"
  - "[[Session-Recap-2026-06-27-S30-main-reconcile-hosted-corpus-pipeline-exoneration]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-06-28-S31-security-seal-corpus-furniture-fix.md
tags: [session-recap, edu-os, stage-3, phase-5, secret-rotation, g1-key, corpus-contamination, chunker-fix, r34]
---

# Session Recap — S-31 — Security arc sealed + corpus furniture-contamination found & fixed (re-seed pending)

> Per-window operative payload. R33 owns plan/status (no row flips — no phase gate this window).
> R36 owns build-provenance. This recap owns the live ledger + decisions + resume pointer.
> Recap overrides memory on any volatile-state conflict.

## 1. RESUME-HERE (next window opener)

**Next action — CLEAN DESTRUCTIVE RE-SEED of the full 18-chapter corpus.** The chunker furniture-fix
(committed `34b5ae9`) is proven on the Ch1–4 test slice but NOT yet applied to live data. The
currently-live hosted 68-chunk corpus (seeded S-30, pre-fix) CARRIES the furniture contamination —
exam question-banks + answer-keys bled into each chapter's last numeric section. So the next arc is
not "add Ch3–18" but "re-seed everything clean, Ch1–2 included." Sequence:
1. Widen `boundary.gate.ts` ALLOW [1,2,3,4] → [1..18]; gate dry-run; confirm per-section ≤8 across all 18.
2. Re-chunk all 18 chapters locally (the furniture-capped `chunk.ts`).
3. Re-embed sequentially (≤50 batch, in-region embedder — `reembed_clean.ts` pattern).
4. **Destructive clean re-seed**: single-tx atomic, sha-bound to local-green bytes, Ch1–2 REPLACED
   (not appended) — `reseed_clean.ts` local then `seed_hosted.ts` copy to Mumbai. NEVER apply-and-continue.
5. Re-run a MULTI-CHAPTER grounded query (e.g. C++ OOP, Boolean algebra) → expect `decision=answer`,
   ≥2 chunks, cited → the capstone's *answer-when-grounded* half exists.

**In flight / paused:** none — window banked clean. Chunker fix committed `34b5ae9`, tree clean.

**NOT to be done (line held 3× this window):** do NOT raise `MAX_CHUNKS_PER_SECTION`, do NOT lower
`minChunks`/`COSINE_FLOOR` to pass. The per-section guard at 8 is the vacuum signature; the cap
firing means contamination to REMOVE, not a threshold to raise. Fix the corpus, never the gate.

## 2. HEADs at close

- **platform `34b5ae9`** (chunker furniture-boundary fix + boundary.gate ALLOW=[1,2,3,4] test-slice
  + total-cap scaling). LOCAL ONLY — not pushed (platform remote push = a carry). Untracked
  `seed_hosted.ts` remains (commit-or-carry, S-30 demo utility).
- tutor `f634f8d` · api `fd55dd0` · infra `e8e49f2` · frontend `6ca2048` (unchanged this window).
- **Fly Mumbai LIVE, secrets ROTATED**: api/tutor/litellm redeployed healthy on rotated creds.
  Hosted DB (`qniqpsjebxeiahpgswcn`): 68-chunk corpus STILL CONTAMINATED (pre-fix S-30 seed) —
  the re-seed target. G1 deployed key now durable at `~/edu-os-keys/g1_priv.deployed.pem`.

## 3. Decisions & Ratifications (this session)

- **Security-first sequencing (founder-confirmed).** Held the security arc (G1 move + rotation)
  ahead of corpus expansion. Rationale: irreplaceable-key risk + plaintext-exposed live creds
  outrank feature progress; corpus work then runs on fresh creds.
- **G1 severity corrected (Brain self-correction).** Earlier framing ("lose key = capstone
  evaporates") overstated. Real loss = only re-issuable SOURCE copy of the deployed signing key;
  apps keep running (Fly retains injected secret). Recoverable-with-disruption, not apps-die.
  Still moved to durable `600`-perm home, fingerprint `df63a1c6…bba8` asserted.
- **Service-role rotation DEFERRED by decision (Brain's call).** Legacy `service_role` doesn't roll
  individually (Supabase legacy-key system); proper fix is migrating `upsert.ts` + `rls.test.ts`
  to a new `sb_secret_` key — homed to R34-ingestion work, NOT this window. Corpus-seed path
  (`seed_hosted.ts`) uses pg-wire, not service-role → unblocked regardless. Residual: legacy key
  live until migration; local-shell exposure only, RLS still enforces. Tracked, not papered.
- **Furniture-boundary fix in `chunk.ts`, NOT cap-raise, NOT `structure.ts` (Brain's call).** The
  §4.5-at-13-chunks gate failure was end-matter bleed (assessment apparatus inside the last numeric
  section), systemic across all 18 chapters. Fixed by terminating section bodies at the first
  furniture heading — same shape as the proven `nextChapLine` cross-chapter cap. Rejected the
  executor's "raise cap to 20" three times: that ships exam-answers into the moat.
- **Commit the test-slice state honestly.** Committed `ALLOW=[1,2,3,4]` (proven slice) with a
  widen-to-18 comment, not a half-done `[1..18]`. Git history reads as clean progression.
- **Bank before the destructive arc (founder-confirmed).** Stopped at the committed-fix boundary
  rather than push into re-chunk/re-embed/destructive-re-seed at window-tail fatigue (S-30 lesson).

## 4. The security arc — what was sealed (DD artifact)

- **G1 key** → `~/edu-os-keys/g1_priv.deployed.pem`, `600`, fingerprint-asserted, no longer /tmp-only.
- **DB password** rotated; **proven correct** by live vector search (digest only proves *changed*,
  the live turn proves *correct* — the S-30 "Deployed ≠ working" trap closed).
- **LiteLLM master key** rotated (self-gen `openssl rand`), proven by live embedding; tutor's
  `LITELLM_API_KEY` digest == litellm's `LITELLM_MASTER_KEY` digest (consistency proof).
- **SUPABASE_JWT_SECRET** rotated (dummy regen — ES256/JWKS is the real path).
- **Live smoke-test**: authed turn HTTP 200, `decision=abstain` (1 chunk < 2) on seeded tenant
  `db123b0f-6792…` — full rotated chain (auth→DB→litellm→embed→gate) proven. The first 500
  (`sub` non-UUID → DB type-reject) incidentally proved DB-layer principal typing.
- **Cleanup**: 6 backups (old secrets) + rotate-input (new password plaintext) purged; `.env*`
  gitignored + zero tracked across all 4 repos. No secret in git, no stray on disk.

## 5. Patterns & Operating Lessons (→ R36 Tier-2 at Phase-5 gate)

- **"Raise the cap to pass" is the false-green, 3rd-window-running.** S-30 was minChunks/cosine-floor;
  S-31 was `MAX_CHUNKS_PER_SECTION`. Same class: silence the detector vs remove what it detected.
  The per-section guard firing on §4.5 was the guard WORKING — it caught exam-bank bleed. Held.
- **Read the body, not the count.** §4.5's 13 chunks could've been a vacuum, a code-dump, or real
  prose. Only reading the body revealed it was end-matter bleed (question bank + answer keys) — a
  contamination the count alone couldn't classify and the executor mislabeled as "just verbose."
- **Executor editorializing is a standing tendency to overrule.** Three times the executor proposed
  the convenient false-green ("correct abstention" S-30; "raise cap" S-31 ×2). Brain-authored
  bytes + Brain-decided dispositions only; the executor's summary line is not the decision.
- **Digest proves changed, live turn proves correct.** Rotation verification needs BOTH: digests
  catch a no-op set; only a live authed turn proves the new DB password actually authenticates.
- **Fix contamination at the boundary, not downstream, not by loosening the guard.** The furniture
  cap is the same architectural move as the cross-chapter cap — terminate the body at a boundary.
  Scales to all 18 chapters from one edit; needs no per-section cap change.
- **Bank before destructive arcs at fatigue.** The re-seed is destructive hosted convergence
  (single-tx atomic, sha-bound). Crossing into it at window-tail trades small progress for
  live-corpus-corruption risk. Committed the non-destructive fix, stopped.

## 6. Anomalies & Drifts Surfaced

- **D — Live hosted corpus is contaminated (the headline).** The S-30-seeded 68 chunks carry
  end-matter bleed (furniture inside last-section bodies). Not a bug in the seed — the chunker fix
  didn't exist yet. Means the demo currently grounds against a corpus containing exam-answer-keys.
  Next window's destructive re-seed fixes it. Vision-adjacent: the moat's integrity claim requires
  the assessment apparatus OUT of retrievable curriculum.
- **D — Corpus is ordinally scrambled + has numbering holes.** Ch2 sections appear out of source
  order (2.2 before 2.1; 2.3.3 before 2.3.2); gaps (no 2.8.7, no 2.9.1 heading despite a DB §2.9.9).
  `structure.ts`'s `cmpOrdinal` sort already handles the scramble (now proven necessary by real
  data). The §2.9.9 furniture-residue (2→1 chunk post-fix) needs a content verify at R34 lock.
- **D — Executor compacted mid-task ("Big Pickle"); post-compaction summary drifted.** Labelled the
  work Phase-4 and asserted "expansion = edit ALLOW array, not the chunker" — both wrong (we're
  Phase-5; §4.5 proved the chunker needed the furniture fix). Brain worked from live reads, not the
  executor's reconstructed summary. Re-confirms: read the file, not the executor's summary line.

## 7. Open Threads

- **Corpus re-seed (clean, destructive)** — the RESUME-HERE arc; next window's main work.
- **Service-role migration** → R34-ingestion (`upsert.ts` + `rls.test.ts` to `sb_secret_` key).
- **`seed_hosted.ts` commit-or-carry** on platform (untracked).
- **platform push to remote** — `34b5ae9` is local-only; push when convenient (carry, not blocking).
- **§2.9.9 furniture-residue verify** at R34 lock (content read of the surviving 1 chunk).
- **0.75 COSINE_FLOOR still PROVISIONAL** — R34 §11 golden-set sweep owed (reinforced; will matter
  the moment the re-seeded corpus is dense enough to calibrate against).
- **R34 v0.1→v1.0 lock** (carried S-29/S-30) — fold chunker boundary + furniture invariants in as
  the explicit ingestion contract.
- **S-26 recap backfill** — confirmed absent S-30; still owed.
- Carried, non-blocking: Bedrock-bearer rotation; R35 + figure generation; R26/R27 counsel;
  R29 §4.4 reconcile; GAP-23/25/27/31.

## 8. R33 / R36 status

No R33 row flips (no phase gate — Phase-5 open; T-5.1 carries advanced, not gate-closed).
**Brain owed @ Phase-5 gate:** R33 T-5.1 status flips (record: security arc sealed, service-role
deferred, chunker furniture-fix, Fly-Mumbai-not-Render deviation — DODs unrewritten) + R36 Tier-2
consolidation (S-26→S-31 — Fly/deploy/secret-audit/Path-A/main-reconcile/false-green-suite/
pipeline-exoneration/corpus-density/security-seal/furniture-contamination lessons).
