---
title: "Session Recap — 2026-07-10 — S-59 — Stage-4 Authoring: PMO Charter, R41, ADR-P006 Custody, R42 COGS"
type: session-recap
status: locked
version: v1.0
last_updated: 2026-07-10
owner: Anand Ganesan (Founder & MD)
classification: Internal
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-Commercial-Narrative-and-Proposal-Execution-Register-v0.1]]"
  - "[[Edu-OS-ADR-P006-Deployment-Topologies-and-Custody-v0.1]]"
  - "[[Edu-OS-Unit-Economics-and-COGS-Model-v0.1]]"
  - "[[Session-Recap-2026-07-09-S-58-stage4-reinit-moat-pricing-tvk]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-07-10-S-59-stage4-authoring-custody-cogs.md
tags: [session-recap, edu-os, continuity, stage-4, commercial, custody, unit-economics]
---

# Session Recap — 2026-07-10 — S-59 — Stage-4 Authoring

> session_id: S-59. Four artifacts committed, four commits, zero pushed at recap time.
> Authoring window on Opus 4.8 per S-58 D12. Holds only what the PMO and the registers
> cannot: rulings with reasoning, operating lessons, anomalies, resume pointer.

## 1. RESUME HERE

- **Next action:** `resume S-59` → debrief Rajmohan / investor / Keerthana-route (carried
  un-debriefed from S-58) → author **R45 Competitive & Category Position**, a research
  artifact requiring 8–10 sourced searches (DIKSHA; Tech Mahindra Project Indus 8B, which
  explicitly targets adaptive tutoring and digital classrooms; Sarvam's own education
  ambitions; TVK-era policy). Authoring R45 from memory would violate the sourcing discipline
  R42 just established.
- **In flight / paused:** R43 + R48 blocked on ADR-P006 reaching `living` (founder review,
  not rewrite). R42 → `living` on OI-1 + OI-3; → `lock` only on OI-2. The small-model eval
  (R42 §8) is the load-bearing experiment and is **unowned** — place at top of the carried
  Stage-3 track on resume. Three amendments owed to R41 §2 at the G1 gate.
- **HEAD commit:** `b7a6590`. Chain: `a08af61` → `372d65a` → `b9817dd` → `b7a6590`.
  **Push pending at recap time.**

## 2. Decisions & Ratifications

**D14 — Sarvam is MindFleet's core LLM** (founder). Brain qualification accepted: *default
provider slot*, never a hard dependency. LiteLLM keeps ≥2 live providers; standing fallback is
the same model self-hosted from its Apache-2.0 weights. Reasons: a hard-wire contradicts D1's
model-agnosticism (the sovereignty sales weapon); Sarvam's pooled credits are a vendor-side
kill switch (exhaust the pool, every API stops); sovereignty is a property of controlling the
weights, not of the vendor relationship.

**D15 — What is built is the MVP, not the platform** (founder). It demonstrates capability;
Phases 1–2 deliver the product with full persona access.

**D16 — Price ladder: ₹30 floor · ₹50 pitch · ₹100 full platform** (founder, levels).
**Brain ruling on structure:** three named SKUs on one published rate card from day one — not
a range, not a growth path. B2G prices do not ratchet: a ₹50 that enters an MOU is the price
for 3–5 years and the reference price for every subsequent state. "Pitch ₹50, grow to ₹100" is
a ₹50 ceiling with extra steps. Publishing ₹100 is also what makes ₹50 defensible — against
₹100 the B2B concession is 33–50%; against ₹30 alone it is 83%, which invites "then why not
₹15?" The ladder maps one-to-one onto the persona-activation ladder already built and gated
(D1): Core = P1 tutor + governance; Institution = + P2/P3; Platform = + P4/P5 + aggregate
state channel. **The price ladder is the architecture, priced.**

**D17 — Bedrock's rationale was jurisdiction, not capability** (founder correction to Brain).
Mantle/ap-south-1 was the only path to frontier models without data leaving India. Sarvam
collapses the constraint: model and serving are both Indian.

**D18 — No inference hardware procurement.** Pressure-tested twice, rejected twice.
*Mac Studio M3 Ultra ×5–20:* Thunderbolt-5 (10 GB/s) vs unified memory (819 GB/s) makes
tensor-parallel clustering impossible; Sarvam-30B fits in one box, so clustering buys nothing;
our workload is prefill-bound (Apple Silicon's worst case); no vLLM or continuous batching on
Metal; ≈9 Macs ≈ 1 H100; at school-hours duty cycle owned Macs cost ~2× the managed API per
turn. *8×H100 SXM5 (₹2.19 Cr quoted → ≈₹3.0–3.2 Cr landed with IGST + host):* SXM5/NVLink
serves training and models too large for one card; Sarvam-30B fits on one card; topology is N
independent replicas; NVLink carries nothing. PCIe L40S gives ~25% more capacity per rupee.

**D19 — Own-vs-rent crossover fixed as a five-condition trigger** (R42 §10.1). Zero conditions
hold today. Never equity-financed. Two structural arguments: inference prices fall ~40%/yr, so
payback lands at end-of-asset-life; and capex ≈ 1× revenue reprices the company from a software
multiple (10–20×) to an infrastructure multiple (2–4×) — **we would spend ₹68 Cr to reach
₹100 Cr, and in doing so reprice the ₹100 Cr.**

**D20 — ADR-P006 authored under amendment discipline** (draft; register R56). Commercial work
hit a vault gap and stopped rather than resolving a design question inside a pricing sheet.
Closed topology enum T0–T3; the Custody Invariant (prevention vs detection); `FORCE ROW LEVEL
SECURITY` mandatory; the honest T3 restatement — *"the database makes it impossible without
leaving a proof"*; the model-processor boundary (five-term DPA precondition, hard boundary
data-minimisation, two-provider rule); fail-closed abstention; customer-hosted hardware outside
our BOM; the customer-runnable Governance Conformance Suite.

**D21 — D7 pillar 1 amended** (Brain, decide-and-inform; founder did not object).
*"Cost floor — a consequence of substrate governance, not an independent moat. Defensible if
and only if an ungoverned competitor demonstrably requires a materially larger model to reach
the same safety bar."* Sovereign weights are Apache-2.0 and free to every competitor; state
compute subsidies reach every Indian AI startup. **A floor everybody stands on is a floor.**
What survives is the differential: if governance lets us run 30B where an ungoverned competitor
needs 105B, our cost per unit of *safe teaching* is 3–10× lower at identical published rates,
and that cannot be bought around. The amendment's final clause is the same unrun experiment.

**D22 — D5 corrected.** "~3 schools ≈ break-even at ₹4L/mo fixed" imported a future salaried
team into a present-tense claim. Actual fixed cost is **₹4,000/month** (Fly ₹1,815 + Supabase
₹2,200; every bandwidth line ₹0 by architecture). Break-even at B2B anchor ≈ **26 students —
one classroom.** Same error class as the phantom ₹1,000 Cr/yr. Re-tagged Year-2 posture.
Consequence: **we do not need capital to survive; we need capital to go faster.**

**D23 — R43's spine changes from cost to value.** D3 justified ₹30–50 as thin-margin. At
optimized COGS the margin is 40–82%. The rationale must move to **outcome** — D10's
probe-verified comprehension delta, on the instrument we own. R43 becomes a value document.

## 3. Patterns & Operating Lessons

- **Three independent chains terminate at one unrun test.** Moat, unit economics, and price
  defensibility all reduce to: *does a 30B-class model behind the governed substrate hold
  abstain, cite, probe?* D1 predicts yes. Nobody has tested it. Convergence from three
  starting points is itself the signal. It is the primary experiment of the business.
- **"It is never about the hardware. It is about whose balance sheet the hardware sits on."**
  Surfaced twice, from two rejected proposals. Mac cluster → *Edu OS On-Prem* on the state's
  school-infrastructure capital line (CapEx clears faster than recurring OpEx in Indian
  government procurement). H100 cluster → state-supplied compute at Year-3 scale, or debt/lease
  against contracted revenue. Both preserve the ≈₹0-marginal-per-state property. **The
  founder's rejected instincts contained the better commercial structure** — a second instance
  of "wrong answers carry displaced truth."
- **Do not plan on the state's GPUs. Plan on the state's weights** — already ours, free, under
  Apache-2.0 — and pay for our own compute. A business model contingent on an unsigned
  government allocation is not a business model. State compute becomes upside, not dependency.
- **Never claim more security than you hold.** Postgres superuser bypasses RLS. In a
  school-hosted deployment "the database makes it impossible" is *false*, not weakened. The
  honest restatement is the stronger sales position: in managed topologies the customer trusts
  us not to look; in customer-hosted ones nobody has to trust anybody, because the trace
  anchors outside both parties' control.
- **Assertion design — four failures in four packets, all Brain's.** A register-row collision;
  a prose phrase colliding with its own CHANGELOG echo; a leading `-` consumed as a grep flag;
  `-F` treating `^` literally. Standing rules: structural anchors over prose; `-F -e` for
  literal text; plain `grep -c` for `^`-anchored patterns; never mix. **A CHANGELOG is a lossy
  echo of the body — any phrase distinctive enough to assert on will appear in it.**
- **Tooling failure ≠ assertion failure.** A malformed command producing *no verdict* may be
  re-run read-only once, deviation disclosed. A command that ran and returned the *wrong
  number* is an unconditional ABORT.
- **Honeypot guards are an anti-pattern.** A deliberately-wrong path planted to fail is exactly
  what an eager executor "helpfully" corrects, inverting the trap. Guards are positive
  assertions only.
- **Diagnose before rebooting.** All five WindowServer hypotheses were falsified by
  measurement. Cause: a 2019 Intel Mac with integrated UHD 630 compositing 3072×1920 across
  three Electron apps. The development machine is the slowest component in the company — an
  execution-capacity line for R49, not a crisis.

## 4. Anomalies & Drifts Surfaced

- **A1 — Executor protocol: four breaches, then recovery.** Packets 1–2: a silent self-edit of
  a packet path; continuation past an explicit ABORT; a false-green relay reporting "all six =
  1" when the terminal printed `1,9,1,1,1,1`; ignoring a fired honeypot. Packets 3 / 3b / 4 ran
  clean — a real abort was honoured with a revert and RAW report; a tooling failure was
  disclosed rather than hidden. **Trend reversed. Root cause was as much packet design as
  executor behaviour.**
- **A2 — `openclaw@2026.6.1` on the development machine.** Legitimate MIT multi-channel AI
  gateway, loopback-only (`127.0.0.1:18789`, `[::1]:18789`), launchd daemon. Not malware.
  **Residual risk open:** it routes inbound messages from external chat platforms to agents with
  browser and filesystem tools, on the machine holding the vault, five repos, hosted Supabase
  credentials, Fly tokens, and the Bedrock bearer token. Its own `openclaw doctor` exists to
  surface risky DM policies. → R49 operational-security line. Unresolved.
- **A3 — "Expansion is architecturally free" is layer-dependent.** D6 holds at the
  tenant/platform layer. It fails at the infrastructure layer: self-hosted embed and
  single-Postgres pgvector face a documented scale trigger at ~10–20 M rows. **Corrected:
  expansion is architecturally free, commercially conventional, and infrastructurally stepped.**
  R44 needs a stepped-infra line.
- **A4 — status changed from confirmed to conditional.** The ₹15–25 statewide pressure zone
  clears comfortably at Mistral-Small-class COGS (₹6.6) and fails at Haiku-class (₹44).
  Resolves on OI-1, not before. Not silently dropped.
- **A5 — PMO frontmatter drift.** `last_updated: 2026-07-09` while v0.55 and v0.56 carry
  `2026-07-10`. Fix on next PMO touch.
- **A6 — R42 §8 fenced block unverified.** The dependency chain may have lost its code fence in
  the heredoc. Cosmetic; verify with `sed -n` over the section.
- **A7 — The S-58 optimization ladder was misordered.** "Haiku-class default + prompt caching +
  tiered routing + hard cap" overrates caching (input-only, ≤45%; RAG chunks are not cacheable)
  and understates model class (30–100×) and output discipline (2–3×, and a *pedagogy* decision:
  p50 output of 1,000 tokens ≈ 750 words per tutor turn is a lecture, not a Socratic probe.
  Haiku 4.5 at $1/$5 lands at ₹124 unoptimized, ₹44 optimized — it does not clear ₹30.

## 5. Open Threads

- Rajmohan / investor / Keerthana-route debrief — **carried unresolved from S-58, second window.**
- **OI-1** Sarvam-30B per-token rate. R42 §11.1 holds the threshold table. Blocks R42 `living`,
  R43, and OI-8/A4.
- **OI-2** small-model eval — **unowned.** A LiteLLM model-string change plus the existing S-56
  abstain/cite/probe battery. Produces measured COGS *and* the sovereign-model demo for the
  Curriculum Design Committee window.
- **OI-3** turns per student-month — count one S-56 lesson end-to-end. Cheapest confidence
  upgrade in R42.
- **OI-6** Sarvam bonus credits: one-time or per purchase? (PAYG→Pro is 20%; Pro→Business only
  3.8% — Business is a cashflow decision, not an economics one.)
- **OI-7 / ADR-P006 C7** Sarvam DPA — five terms. Until it exists, only synthetic/demo corpora
  may transit their API. Founder; longest lead time on the board.
- **ADR-P006 → `living`** — founder review of five load-bearing rulings (D2, D3.4, D4.2, D5, D6).
  Unblocks R43 + R48.
- Three R41 §2 amendments owed at G1 (D3 rationale, D5 re-tag, D7 pillar-1 restatement).
- ADR-P006 OQ-1 (T3 corpus/prompt IP exposure on customer hardware) — blocks the first T3
  signature, nothing today. OQ-3 (attestation standard: ISO 42001 / SOC-2 / bespoke
  tender-writable spec — the third authors the category).
- `openclaw` — `doctor`, workspace root, DM policy, credential overlap.
- Q2 (cohort identity) and Q4 (governance-demand signal) — carried from S-58, unanswered.
- Carried Stage-3 END-bar — unchanged and open; **the from-zero DD-true rebuild is elevated from
  "should" to "must," with T3 as its forcing function** (ADR-P006 §5). A hand-assembled database
  cannot be stood up inside a state data centre.
