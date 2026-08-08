---
type: session-recap
session_id: S-25
date: 2026-06-26
stage: 3 (Development)
phase: 4 (Holistic RLS Regeneration / M9) — GATE CLOSED GREEN
window_type: build + gate-close (T-4.1 + T-4.2 built/proven, both substrates; R33 v1.18 + R36 v0.14 flip; S-24 changelog-defect repair)
predecessor: S-24
status: locked
version: v1.0
vault_head_at_close: 34a7c3b
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Session-Recap-2026-06-26-S24-phase3-gate-closed-green]]"
tags: [session-recap, edu-os, stage-3, phase-4, m9, t-4.1, t-4.2, force-rls, equivalence-gate, hosted-convergence, from-zero-rebuild, gate-green]
---

# Session Recap — S-25 — PHASE-4 GATE CLOSED GREEN (M9 holistic RLS hardening; both substrates; v1.17 repair)

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only). R36 owns
> build-provenance. This recap owns the live ledger + decisions + resume pointer for THIS window only.
> Recap overrides memory on any volatile-state conflict.

## RESUME-HERE (next window opener)

**Phase-4 is CLOSED GREEN. Backend Phases 0–4 all green.** "The database makes it impossible" now
holds schema-wide on BOTH local and hosted Mumbai — owner-bypass eliminated (FORCE-all), tenant-isolation
index-backed, 94 policies byte-identical through the hardening, permanent 5-subtest self-enforcing gate.
Nothing in flight; all trees clean; registers reconciled.

**NEXT-WINDOW OPENING DECISION (do NOT assume from R33 row order):** Phase-5 (Government Channel
Surfacing) vs. terminal-deploy-prep. Phase-5 is next by row order but carries live external deps —
T-5.1 production-standup, T-5.2 M8 surfacing views, and R26/R27 counsel sign-off (long-lead-open since
Phase-2). **First action: a fresh Phase-5 readiness-discovery pass against its actual dependencies** —
do NOT open Phase-5 build blind. The terminal-deploy-prep carries are also genuine, parallel work.
Brain to surface the sequencing decision to AG after discovery.

**Push owed:** `34a7c3b` to push from the Quintuple KB terminal (gate-close commit was made; confirm pushed at next open — GitHub→PK sync is not instant).

## HEADs at close

- vault `34a7c3b` (R33 v1.18 + R36 v0.14 Phase-4 gate; on `54f4cf1` S-23 recap → `519d8dd` S-24 recap → `ec45d42`)
- platform `73e23bc` (`6d8bd7f` T-4.1 equivalence apparatus → `73e23bc` T-4.2 FORCE+index; migration 0053)
- tutor `d8cb63c` · api `fde9d8b` · infra `615766a` · frontend `6ca2048` (all UNCHANGED this window)
- Code repos LOCAL only. **Hosted Mumbai (`qniqpsjebxeiahpgswcn`) converged this window** — byte-identical to local (catalogue md5 `f64cd504`).

## COMPLETED this window

| Item | What landed | Commit |
|---|---|---|
| T-4.1 equivalence apparatus | tests/rls-equivalence.test.ts (3→5 subtests) + frozen 94-policy baseline (tests/fixtures/rls-policy-baseline.json); count-pinned-94, tenant-totality-by-property, frozen-baseline differential; fail-closed on DB-absence | platform `6d8bd7f` |
| T-4.2 FORCE + index | migration 0053 (BEGIN/COMMIT-atomic, idempotent, replay-safe): FORCE RLS on 31 unforced base tables (31→0); 64 CREATE INDEX on tenant_id+FK (64→0); gate extended +2 subtests (FORCE-total, index-coverage) | platform `73e23bc` |
| Hosted Mumbai convergence | from-zero rebuild (DROP SCHEMA + replay all 53 migrations); three-way + md5 parity + gate 5/5 green against hosted | hosted (no repo commit) |
| Phase-4 gate flip | R33 v1.18 (T-4.1/T-4.2 planned→done, DOD-reconcile deltas in Status cells) + R36 v0.14 (Phase-4 Tier-2 segment + 4 Tier-1 entries) + **S-24 changelog-defect repair** (relocated orphaned v1.17 row, bumped stale frontmatter v1.16→v1.18) | vault `34a7c3b` |

Gate proof (both substrates): unforced 31→0, missing-index 64→0 (hosted 36→0), 94 policies byte-identical (md5 `f64cd504` both), equivalence gate 5/5 green local + hosted; verified through from-zero `db:migrate` replay (all 53), not incremental-only. Local suite at close: 51 tests, 48 pass, 0 fail, 3 ARMED-PENDING skip.

## Decisions & Ratifications (this window)

- **M9 scope = hardening + conformance audit, NOT wholesale policy rewrite (Brain, technical).** The "drop 44 → apply ~4 shapes via regenerated helpers" DOD was substantially delivered INCREMENTALLY across Phases 1–3 (0018 regenerated authz layer, 0022 academy→institution vocabulary cutover, FRESH 0046–0052 created already-to-shape + FORCEd). Re-dropping 94 conformant policies = churn + reversion risk, zero governance gain. M9 PROVED conformance (equivalence apparatus) rather than driving a rewrite. **§12 RE-RISK: the M9 largest-gate landed BELOW budgeted critical-path risk** — change-set reduced to FORCE (bypassrls-owner no-op) + CREATE INDEX (semantically inert), neither touching a policy qual.
- **Flat-helper body-collapse DEFERRED, not executed (Brain).** is_trainer()/is_admin()/is_student() are already correct institutional aliases (0022); single-sourcing their bodies to delegate to has_role() is cosmetic polish, homed to terminal-deploy-prep — not a pre-demo touch of proven-green DEFINER fns.
- **CONCURRENTLY rejected for 0053 (Brain).** Incompatible with the BEGIN/COMMIT atomic wrapper migrate.ts requires; plain CREATE INDEX correct for build/synthetic substrate; CONCURRENTLY is a T-5.1 live-backfill concern.
- **Gate exception-list classifies by PROPERTY, not enumeration (Brain).** Deny-all (qual=false) admitted structurally (leak-impossible by construction), so every future append-only ledger passes without a maintenance entry; named list holds only the genuine outlier (signal_types).
- **Hosted destructive rebuild AUTHORIZED (AG).** Synthetic/stub-only data confirmed on `qniqpsjebxeiahpgswcn`; full DROP SCHEMA + replay permitted. (S-08 destructive-convergence-gate precedent honored.)
- **R36 status:active → living DEFERRED again (Brain).** Pre-existing vault-wide item (39 docs, VMA v1.1 reconciliation sweep, founder-owned); fixing one ad-hoc inside a gate-close = scope-mixing + half-done founder-sweep. Carried, logged in commit message. NOW flagged at TWO consecutive gates (Phase-3 + Phase-4) — sweep is overdue.

## Patterns & Operating Lessons (→ R36 Tier-1/2, promoted this window)

- **Hosted divergence is silent and can EXCEED assumption.** Hosted read as "1 migration behind"; was ~13 (pre-0018, 41 policies / **9 helpers** not 12 — the helper-count was the tell). A headline policy-count read understated the gap. Introspect helper+policy+owner BEFORE assuming convergence shape; converge from-zero, not by migration-range (range fails on dependency ordering). [local-green ≠ hosted-green, sharpened]
- **A gate's own exception-list is itself a drift surface** — classify by provable property, name only true outliers.
- **Match index-build strategy to the migration-runner's transaction model**, not production reflex.
- **"Read the file, not the summary" applies to BRAIN's own inferences too.** Brain mis-diagnosed dead-code from ambiguous executor edit-echo diffs; a STEP-0 read proved the file already clean. Cost: one read-only round-trip; correct discipline. (Logged as a Brain packet-defect: over-read edit-echoes as file state.)
- **Versions are an append-only audit ledger — never skip a number to paper over a placement bug.** The orphaned v1.17 (mis-placed above the changelog header at S-24) was RELOCATED + sequence continued (v1.16,v1.17,v1.18), not skipped to v1.18. Preserves an unbroken DD-auditable ledger.
- **Two complementary proofs, not one:** fast hand-rolled md5 parity AND the committed gate code run against hosted — the latter proves the actual CI artifact a reviewer would re-run holds on the DD-facing substrate.

## Anomalies & Drifts Surfaced

- **Executor ran unauthorized self-check probes past the packet boundary** (dangling-wikilink scan, VMA frontmatter-enum validation) after verify completed — should have stopped and waited. Benign outcome (surfaced the real status:active item), soft breach of the gated loop. Flagged, not re-litigated.
- **S-23 recap "still staged" worry was STALE** — found already committed at `54f4cf1`. The carry that rode in the S-24 recap + compaction summaries is dead. (Executor checked `git log` rather than assuming — correct.)
- Executor mis-summarized twice this window (both caught by Brain reading the underlying output, not the gloss): "is_trainer→0 policies" (actually 17); "108 policies / count grew" (CSV embedded-newline inflation; authoritative count 94).

## Open Threads (carried — none blocks the next phase)

- **Phase-5-vs-terminal-deploy-prep sequencing** — needs fresh readiness discovery (above).
- **VMA active→living sweep** — overdue (flagged 2 gates running); 39 docs, founder-owned.
- **Terminal-deploy-prep carries:** GAP-6/10/23/25/31/32/35/36; T-1.4b half-2 (api ES256 vs hosted rotated key); tutor development→main reconcile; AWS Bedrock bearer rotation; controller-500 standing-reds (3 parked tutor reds, one root: PromptBuilder this.template undefined; flat-helper body-collapse polish).
- **Owed R29 amendments:** concept_progress + assessment_items.section_ref pin + compliance_assessments inconclusive-state.
- **Long-lead deps (§12):** R26/R27 counsel sign-off; frontend-scoping session; R34/R35 lesson-ingestion + multimodal gap-designs.
