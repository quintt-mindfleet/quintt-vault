---
title: "Audit results — five academy repositories, 30 October 2026"
type: audit
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/Audit-Results-2026-10-30-Academy-Repos-v1.0.md"
tags: [audit, academy-platform, verification, findings]
related:
  - "[[Build-Packets-Index-v1.0]]"
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[academy-platform-engineering-handoff]]"

persona_routing:
  - ctopod
  - masterpod


# Audit results — five academy repositories

Five audit packets were executed on 29–30 October 2026 and the bundles relayed verbatim. This document records what the vault now accepts, what it rejects, what it still does not know, and what the bundles prove that the tracker does not say.

**Nothing here is `DONE`.** Each claim is `VERIFIED` at a named commit, `CONTRADICTED`, or `UNCONFIRMED`. The tracker rows updated on the strength of this document cite it.

## 1. Disposition by repository

| Repo | Packet | Head audited | Aligned to production? | Disposition |
|---|---|---|---|---|
| academy-tutor | `AUDIT-TU-001` | `12cb74f` | **yes** — this is tutor v12, the recorded production tutor | VERIFIED |
| academy-platform | `AUDIT-PL-001` | `1d10c56` | to **main**, not to the production ledger | VERIFIED at main |
| academy-frontend | `AUDIT-FE-001` | `a9aa8aa8` | **at or ahead** of production v22 (merge of frontend #10) | VERIFIED |
| academy-api | `AUDIT-AP-001` | `d29eec5` | **no** — this is api v11; production is v19 (`3b4c93b`) | VERIFIED at v11 only |
| academy-infra | `AUDIT-IN-001` | `1f0ddf8` | unknown — last commit 24 September | VERIFIED, five weeks stale |

**The api result is the one to treat carefully.** The checkout is eight releases behind production and, per B-25, `main` was not what production ran in that period. Everything the api bundle says about *absence* is true of v11 and tells us nothing about v19. Anything decided on api behaviour must be re-run at `3b4c93b`.

**The infra result is thin by construction.** The repository holds the LiteLLM and Metabase deploy configuration and a set of runbooks. It holds no CI, no smoke harness, no stamping and no role SQL — so the proofs behind most `DONE` rows live in the application repositories or on a machine, not here.

## 2. Claims verified

| Claim | Evidence | Verdict |
|---|---|---|
| B-12: the old `/formative` route is gone | zero matches in `src/` at `d29eec5`; absence check printed `NOT FOUND` | VERIFIED at v11 (row already DONE with hosted proof) |
| Tutor retrieval `top_k = 8` | `src/retrieval/rrf.engine.ts:15` | VERIFIED |
| Tutor RRF `k = 60` | `src/retrieval/rrf.engine.ts:14`; test asserts k=60 | VERIFIED |
| Tutor `similarity_floor = 0.70` | `src/pipeline/abstention.service.ts:12` | value VERIFIED, **logic contradicts the spec** (N-06) |
| Tutor `min_chunk_count = 2` | `src/pipeline/abstention.service.ts:13` | value VERIFIED, **logic contradicts the spec** (N-06) |
| No Phase-1 reranker | `NO RERANK REFERENCE` | VERIFIED |
| Corpus boundary `agent_scope = 'tutor'` in SQL, server-side | `vector.service.ts:42`, `keyword.service.ts:37`, both asserted in tests | VERIFIED |
| Six style modes, prompt-layer only | spec §5 names exactly `standard · simple · exam-prep · eli5 · conversational · quiz-me`; code matches all six | VERIFIED |
| RAGAS thresholds 0.90 / 0.85 / 0.80 / 0.80 | `src/ragas/metrics.ts:68-71`, harness echoes them | VERIFIED |
| Migration `0024` and both identity helpers `SECURITY DEFINER` with `SET search_path = public` | `0024_identity_functions_security_definer.sql:19-39` | VERIFIED — INC-001 objects intact |
| The deploy gate exists and is CI-gated | `platform-deploy.yml`: ref == main, `confirm == DEPLOY`, a completed successful `ci.yml` run on the exact SHA, dry-run before push | VERIFIED, with N-01 and N-03 |
| Organisation dimension built | `0056_org_schema.sql`: `organisations`, `org_members`, `org_roster_batches`, RLS, invited/claimed/revoked, roster idempotency | VERIFIED — matches tracker C-01 DONE |
| No programme dimension | `program` is free text with CHECK constraints in 0022, 0023, 0054; `entitlements.program` unconstrained; no `programmes` table; no `fde` value | VERIFIED — I-04 genuinely NOT STARTED |
| **The design system was built** | `src/styles/tokens.css` (38 lines) populated verbatim from `Design-System.md` v0.3; 31 of 32 tokens present; 7 of 8 §5 principles exist as real components | VERIFIED — see §5 |
| B-66: the `AP-S9-P12` seed note is gone | absence check printed `NOT FOUND`, clean under a broadened sweep | VERIFIED |
| B-13: frontend has no CI and no lint script | no `.github/workflows`; scripts are build/dev/e2e:hosted/start/typecheck | VERIFIED |

## 3. Where the packets' own assumptions were wrong

These are defects in the packets, not in the repositories. They are recorded because a packet that states a wrong expectation manufactures a false finding, and the platform bundle duly reported one.

| # | Packet defect | Consequence |
|---|---|---|
| P-1 | `AUDIT-PL-001` Step 6 said "per the tracker, the organisation schema is **NOT STARTED**" | Wrong. The tracker has **C-01 DONE**. The platform runner reported a tracker error that does not exist. The correct statement: the tracker says built, and the repository confirms built. |
| P-2 | `AUDIT-PL-001` Step 3 said "the vault records `0001`–`0037` and a later `0055`" | Misleading. B-27 already records that migrations `0080`–`0098` are on disk and that the production ledger's highest recorded version is `0061`. The vault was not stale; the packet's Expect line was. |
| P-3 | `AUDIT-AP-001` ran against whatever branch the account held, and the runner checked out `d29eec5` | An audit that does not pin a release audits a branch. The packet must name the commit to check out, or the result cannot speak to production. |
| P-4 | `AUDIT-FE-001` Step 5 put `--` before the token pattern, which ended option parsing and turned every `--include=` into a filename operand | Token counts were not extension-filtered and scanned `.git/hooks` too (`--accent` measured 17 instead of 4 in CSS only). Presence/absence survived; density did not. **Fixed in v1.1**; the corrected idiom was retested before publication. |
| P-5 | `AUDIT-FE-001` assumed a Next.js pages/app router | The repository is Vite + TanStack Start. `<title>` and `export const metadata` cannot exist as the packet expected them to, so Step 7a had to be re-read. |

## 4. New findings

Severity is about consequence at pilot scale. `PILOT-GATE` means it must close before institutional rostering.

**N-01 — A second, ungated production migration path exists.** `PILOT-GATE`, high.
`pipeline/migrate.ts` (`npm run db:migrate`) applies every `.sql` in `supabase/migrations` in filename order over `DATABASE_URL`, with no `confirm` token, no `ref == main` check, no CI-success check and no dry run. `platform-deploy.yml` was disabled manually on 13 October as a mechanical guard (B-27). That guard does not cover this path. Two doors, one lock.

**N-02 — That path ends by granting `ALL` to `anon` and `authenticated`.** `PILOT-GATE`, high.
`pipeline/migrate.ts` issues `GRANT ALL` on every table, sequence and function. This contradicts the least-privilege posture that 0013 (`SELECT` on 18 tables), 0032 (revokes from `quintuple_command_ro`) and 0056 (`REVOKE ALL ... FROM anon`) were written to establish.

**N-03 — The Supabase CLI is unpinned.** Medium. `platform-deploy.yml` uses `version: latest` and the CLI is not a devDependency, so the tool that applies migrations can change without a commit.

**N-04 — CI does not run the organisation tests.** High. `npm test` is `tsx --test tests/rls.test.ts`. `tests/org_schema_0056.test.ts` exists and is never executed by CI, so C-01's "12 pass" rests on a local run, not a gate.

**N-05 — The Tutor does not write its own audit record.** High. `src/pipeline/audit.service.ts` and `hash.service.ts` exist but are never called by `tutor.controller.ts`, which sets `escalation_triggered: false` and delegates G2/G3 to the upstream relay. `SPEC-TU-001` §7 requires the write "in academy-tutor's own committed transaction before the response is surfaced". Either the spec is wrong about where the write belongs, or the runtime is incomplete. This needs a ruling, not a patch.

**N-06 — The abstention gate is weaker than the locked rule.** High. The gate passes when `results.length >= 2` **and** `max(score) >= 0.70`. The spec's condition is "fewer than `min_chunk_count = 2` chunks **clear** `similarity_floor = 0.70`" — two chunks each clearing the floor. As written, one strong chunk plus one at 0.0 passes the gate. The Tutor will answer on a single supporting chunk while claiming two.

**N-07 — Retrieval failure returns 500, not the fail-closed 503.** High. B-03 records "four failure modes covered; tutor fails closed (503)". The runtime returns 503 only for LLM unavailability; retrieval, database and embedding failures surface as 500. The row's evidence overstates what the code does.

**N-08 — The RAGAS gate is not in CI and does not measure the six modes.** High. `scripts/ragas.harness.ts` is not referenced by `.github/workflows/ci.yml` or by any `package.json` script. `Infra-Spec` §9 requires the gate to run on every build and block release, per `style_mode`. The metrics module aggregates an overall mean, and every golden case uses `style_mode='standard'`, so per-mode faithfulness is not merely unenforced — it is unmeasurable with today's eval data.

**N-09 — The golden Q&A set now exists, in part.** Medium — and this one changes a curriculum fact.
`src/golden/golden.qa.seed.ts` (408 lines) holds **32 cases** (`GQ-001`–`GQ-032`): 30 chapter cases, one out-of-scope case, one apparatus probe. `Infra-Spec` §9 and ADR-P-003 D-C2 still record AP-045 as *Not Started / to-author*. Those two documents sit under the reference-only vertical and were not edited; the correction is carried in the tracker (N-09) and will be reconciled when the specs next change. The set was authored. What it does not have is coverage of the six style modes, which is why N-08 cannot be closed by wiring alone. `GQ-005` is stale — it still expects `decision='answer'` although the scope-out classifier now ships — and `ragas-report-AP-S5-v3.json` records `passed=false` as a result.

**N-10 — One design token is declared and never used.** Low. `--t-num` appears zero times; the other 31 tokens each appear at least twice. It is the tabular-numeral token, so the one token sitting unused is the one that makes governed figures align.

**N-11 — The frontend rebuilds observability instead of handing it off.** Medium. `Design-System.md` §5 principle 6 says infrastructure observability hands off to Grafana and is "never rebuilt in-app". `grafana` has zero matches in the frontend; the app instead builds `admin/capacity`, `admin/analytics`, `SupportTrendCharts` and `AdminEvidencePanel`. The doctrine and the product disagree here as they do in §5's direction.

**N-12 — An api test harness falls back to a literal JWT signing secret.** High, and it belongs to the B-11 family. The committed harness signs a token with `process.env.SUPABASE_JWT_SECRET || '<a literal>'`. The runner redacted the literal, which was the right call; the vault therefore treats it as exposed and unreviewed. Rotate if it is real, and replace the fallback with a hard failure.

**N-13 — B-38's premise is wrong.** Low–medium. The row says the infra Metabase README "claims an app that does not exist". The README claims more than that: LIVE 2026-08-13, a URL, a machine ID, a 3 GB volume, and a note that the setup wizard has not been completed. Either the app exists and B-38 is wrong, or the README documents a deployment that never happened — which is worse. Only a live check settles it, and no packet may perform one.

**N-14 — The rate limiter degrades silently to per-process budgets.** Medium. When Redis errors, `rateLimiter.ts` logs and falls back to an in-process LRU cache. With N machines the effective limit is N × the configured budget, and F-01's "100 req/min caps a cohort at about 1.7 req/s" becomes a statement about one machine, not the fleet.

**N-15 — B-19 is broader than recorded.** Low. The row says the assessment route's `<title>` is empty. In fact no route in the repository sets a title: `__root.tsx` emits meta and links only. The finding is repo-wide, not assessment-only.

**N-16 — B-51 is not reproducible on main.** Low. The row says the dashboard fires `POST /v1/orgs/claim` on every render. The frontend at `a9aa8aa8` — the merge of frontend #10 — contains no `orgs/claim` reference at all; the only claim call is `POST /v1/escalations/:id/claim` on an explicit click. Because B-25 records production running unmerged branches in that period, the row stays open until it is checked against the deployed v22.

**N-17 — F-02's apparatus exists; the run does not.** Low. `benchmarks/fly-capacity.js` is a k6 script with a `constant-vus` executor and thresholds, and `runbooks/fly-capacity-benchmark-and-scaling.md` defines acceptance gates at 25, 100, 250 and 500 virtual users with p95, p99 and failure-rate limits. The row is right that the test has not been run and the safe cohort is unpublished. It is wrong to read the row as "no load testing apparatus exists".

**N-18 — I-04 is confirmed absent, and its cost is now known.** Medium. There is no `programmes` table, no content packs and no per-programme entitlement model. `program` is free text guarded by independent CHECK constraints in `0022`, `0023` and `0054`; `0053`'s coupon check admits only `ai_governance`; `entitlements.program` is unconstrained. Enabling FDE therefore means a migration touching four constraints in four files plus a data backfill — cheaper now, with one programme live, than after more programmes land.

## 5. What the frontend audit settled

This was the open strategic question. It is now closed on evidence.

**The design system was built.** 31 of 32 documented tokens are present, `tokens.css` is a 38-line file transcribed from the ratified `Design-System.md` v0.3 block, and seven of the eight §5 governance-first principles exist as named components — `CitationChip`, `AbstentionBlock`, `GovernanceMicroline`, `GovernancePill`, the certificate and verify routes, consent-led onboarding, mastery gating.

So the reviewer verdict does not describe an unbuilt design. It describes a **built** design that 150+ interviewees called boring. The doctrine was followed and the market rejected the doctrine. That converts the frontend problem from a delivery problem into a specification problem: `Design-System.md` §1's "Premium-minimal — Linear/Apple calm… restraint above all" is the thing to change, and changing it is cheaper than rebuilding, because the token layer and the §5 components are already in place and are exactly the layer a direction change reuses.

Three qualifications, stated so this is not overclaimed:

1. **Density is unmeasured.** The token census proved presence, not usage, and P-4 voided the count column. The next run of `AUDIT-FE-001` v1.1 will produce a density number; until then no one should say the tokens are *used* well, only that they exist.
2. **The WOW judgement is a human one.** Nothing in a repository can measure whether a page moves a professor. That evidence exists — 150+ interviews — but it is not in this vault as measurement.
3. **Two of the eight principles are not built as doctrine says**: the Grafana hand-off (N-11) and the distinct gold credential-gate treatment (surfaces exist, styling does not).

## 6. What the vault still does not know

- Whether production matches any of these commit heads. B-25 records production running unmerged branches; B-27 records the migration ledger at `0061` against disk at `0098`.
- Whether migrations `0062`–`0098` are applied. Unrecorded does not prove unapplied.
- The live behaviour of anything. Every bundle is static evidence at a commit.
- Whether the Metabase app exists (N-13).
- Whether the api at `3b4c93b` still fails the ways N-06, N-07 and N-14 describe. The two tutor findings are version-safe because the audited commit is the production version; the api findings are not.

## 7. What was not changed

No tracker row was moved to `DONE` on the strength of a bundle alone. Five rows were corrected or annotated because the evidence is direct and version-safe; the rest await a re-run at the right commits. The api repository needs one re-run pinned to `3b4c93b`; the infra repository needs one at a commit from October, not September.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | First verification record. Disposition for five repositories with the version alignment that decides how far each result can be trusted; sixteen claims verified; five packet defects owned, including one that manufactured a false tracker finding and one that voided a token-density count; eighteen new findings, six of them pilot gates; the frontend conclusion that the design system was built and the doctrine is what the market rejected; and an explicit list of what static evidence cannot establish. | masterpod (Strategy & Capital) |
