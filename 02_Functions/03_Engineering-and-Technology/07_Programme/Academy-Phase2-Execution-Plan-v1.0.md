---
title: "Academy Phase 2 Execution Plan — backend hardening on RDS, FDE programme, TTS, Cognito auth"
type: plan
status: living
version: v1.32
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
  - pmopod
  - engineer
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Programme-Catalogue-v1.0]]"
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
  - "[[Academy-Auth-Migration-Plan-Cognito-v1.0]]"
  - "[[Academy-Frontend-Completion-Plan-v1.0]]"
  - "[[ADR-ENG-003-Inference-Gateway-Without-LiteLLM-v1.0]]"
  - "[[AUDIT-RDS-002-post-cutover-verification-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Programme-Blueprint-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/07_Programme/Academy-Phase2-Execution-Plan-v1.0.md"
tags: [academy, phase-2, rds, fde, tts, cognito, backend-hardening, pmo]
---

# Academy Phase 2 Execution Plan

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


> **Current-delivery authority update — 13 Nov 2026.** This is retained as the Phase 2 sequencing
> plan, not as the launch-readiness authority. The active MVP-cutover and full-production-live decision
> record is `[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]`. Where this plan's retained
> task narrative conflicts with that tracker, the tracker governs.
>
> **Source-contract milestone, not a release.** Platform PR #33 (including the stacked PR #34 safety
> amendment) is now merged to `academy-platform/main` at
> `d15dcba2ff3bd477d099fea540ca5d2566600245`. This is the canonical Platform schema-1
> execution/safety contract and a source-only completion. It does not authorise or prove deployment,
> migration/bootstrap execution, Local Mac execution, AWS/production/database/secrets access, or an MVP
> launch. Infra PR #7 remains blocked until it consumes that schema-1 contract and real Platform
> artifacts, then passes independent review.
>
> **Cutover constraints that supersede older path language below.** The AWS MVP must have no active
> Supabase/Resend runtime, package, endpoint, configuration, CI, deploy, credential or environment
> dependency at cutover; Razorpay is the sole external production exception. Cognito is
> invite/password-reset only, not a dual-auth path. Certificates regenerate on demand to private S3;
> there is no bulk Supabase Storage copy. Browser QA is restricted to HTTPS API/Cognito access, with the
> separately constrained FDE activity-write exception. Frontend redesign and non-gate Analytics/Insights
> expansion remain frozen until the MVP launch.
>
> **Written 13 Nov 2026 at Phase 2 entry.** Phase 0 (tutor + embeddings on AWS) is DONE and
> evidenced; Phase 1 (RDS cutover) is recorded DONE on the Founder's statement today, with the
> ledger post-check — **which has now landed ([[AUDIT-RDS-002-Results-2026-11-13-R2-v1.0]]):
> provisioned ≠ flipped; N-576 REOPENED; Aurora content/exposure measurement = N-618**.
> This document fixes what Phase 2 builds and in what
> order. **Task state lives only in [[academy-platform-completion-tracker]] (rows N-590–N-616);
> this plan says why and in what order, not where each row stands.**

## 1. Phase entry — what is true today

| Fact | Evidence |
|---|---|
| **Phase 0 complete** | N-574 / N-575 DONE 2026-11-12: text tutor on `academy-prod` (t4g.medium) behind Caddy `/tutor/*`, calling Bedrock Mantle directly (`openai.gpt-oss-20b`) via the IAM instance role (`bedrock-mantle:CreateInference` + `ListModels` on `project/default`); gate passed 3/3 — citations in every run, identical chunk IDs across three queries. Ollama `nomic-embed-text` on the box, 768 dims asserted. |
| **Phase 1 complete (RDS cutover)** | N-576 DONE 2026-11-13, Founder-stated: RDS reachable at `academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com:5432`; one event per D32 — schema + production data + FDE content carried together. |
| **Phase 1 evidence is partial** | The post-check [[AUDIT-RDS-002-post-cutover-verification-v1.0]] (tracker N-617) **ran 13 Nov and found the central gap**: Aurora provisioned (aurora-postgresql 17.9, db.t4g.medium) but both containers CLASS=SUPABASE — **N-576 REOPENED**, per this row's own condition. Live-database baseline banked from the same run (Supabase: progress 70 · certificates 1 · enrollments 17 · assessment_attempts 370 · lessons 25 · modules 2 ai_governance-only · active_without_grant 0 · chunks 1153 · dims 768 · auth.users 46). Aurora content + exposure are measured by [[AUDIT-RDS-003-aurora-content-verification-v1.0]] (N-618), which gates the flip. |
| **SES is live** | N-587: production access granted, `quintt.co.in` verified at Wix, Easy DKIM on, MAIL FROM `mail.quintt.co.in`, quota 50,000/24 h at 14/s. |
| **Cognito console is configured** | [[Academy-Auth-Migration-Plan-Cognito-v1.0]] §8 — pool `ap-south-1_EnA8V10rK`, app client `academy-web`, SES email integration, branded templates. The 8-task code migration un-parks today as workstream D. |
| **FDE canon is authored** | 36 chapters in `03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/` (5 strands × units × 3; `F{strand}.{unit}.{lesson}`); 108 tutor voiceover scripts committed 9 Nov 2026. |
| **The tutor corpus has no FDE** | 0 of ~1,153 chunks are FDE — reindex is workstream H (N-616). |

## 2. The scope — six workstreams

Each workstream below is a set of tracker rows; the row carries the state and the evidence.
Cross-programme context lives in [[Academy-Programme-Catalogue-v1.0]] §5 (phase definitions).

### A — API → RDS cutover (immediate)

The Phase 1 event moved the database; workstream A proves the services actually ride it.

| # | Row | Task | Done when |
|---|---|---|---|
| A1 | N-590 | `DATABASE_URL` swap in the API: Supabase → RDS endpoint | API boots on the RDS connection; credentials in env/Secrets Manager, never committed |
| A2 | N-591 | Smoke test: representative endpoints against RDS (lessons, progress, assessments, programmes) + re-pointed hosted smoke suite | Responses recorded in tracker §9 |
| A3 | N-592 | Tutor DB connection swap + N-574 determinism gate re-run against RDS | Three real queries return the same cited chunk IDs on RDS |

### B — FDE programme build

Everything the Foundations (AI Governance) programme has, for FDE — the pack must be
**DB-backed**, replacing the static `fde-syllabus.ts` JSON (I-04). Source canon:
[FDE-Programme-Blueprint-v1.0](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/FDE-Programme-Blueprint-v1.0.md); content lives in `academy-platform` migrations (N-200).

| # | Row | Task | Done when |
|---|---|---|---|
| B1 | N-593 | Curriculum content: 36 lessons / 5 strands / 120 hours — lesson content, frontmatter, `learner_content` as chain migrations | The 36 FDE chapters exist in the DB with the N-216 activity shape; static syllabus retired. **13-Nov: packet [[BUILD-B1-fde-learner-content-pack-v1.0]] authored; vault pack in `04_Learner-Pack/` (manifest v1.0 + exemplar); founder-local apply.** |
**B2 IN FLIGHT 13-Nov:** packet [[BUILD-B2-fde-assessment-item-bank-v1.0]] scoped on recon — banks carry 240 authored items (8/lesson); gap ≥300 to reach D23's 15/lesson; N-60 source_quotes asserted at emission; RDS P0 probe out. | items, answers, `source_quote`s; pool ≥ 15 per lesson (D23); D24 rules — AG is SME, coverage matrix; quotes exact-and-contiguous (N-60); global binding assertion extended to FDE (N-53) | 36/36 lessons bind items; validator green; SME sign-off recorded |
| B3 | N-595 | Capstone flow: submission → rubric → viva request → viva record → certificate (blueprint §5: 70% / ≥2 / no critical failure) | FDE capstone runs end to end on the existing machinery; one-rubric model holds (C-12) |
| B4 | N-596 | Certificate issuance: PDF artifacts, `verify_code` | FDE certificate issues on viva pass (idempotent, D16) and verifies publicly; holder name precondition (B-28) |
| B5 | N-597 | Enrollment & payments: enrollment flow, payment SKU, ₹15,000 **final** | An FDE enrollment activates on payment; coupons capped 50% (B-02); no GST wording anywhere (D27) |
| B6 | N-598 | Onboarding: data, profiles, tenant metadata; AI Governance completion gates FDE entry (catalogue) | An FDE learner's onboarding persists; direct FDE entry refused |

### C — TTS (complete before the frontend)

| # | Row | Task | Done when |
|---|---|---|---|
| C1 | N-599 | S3 bucket for voiceover audio (ADR-P010; extends N-579) — private, presigned-only | Bucket created, policy + lifecycle in `academy-infra` |
| C2 | N-600 | `lesson_voiceovers` table on RDS: `(lesson_id, language, segment, audio_url)`, RLS on (extends N-579) | Migration applied; ordinary migration, post-cutover chain |
| C3 | N-601 | TTS Deployment 1: Indic-Speak on `g5.4xlarge` (ADR-P007 / P009 v1.1; window per ADR-P008 v1.1); generates the launch scope (extends N-577) | Model serving in the 4:30–6:30 PM window; text tutor stays 24/7 first line |
| C4 | N-602 | Deployment 2 (batch): launch scope WS-T1 S01–S10, English + Tamil (20 files; hard floor 5), written to S3 (ADR-P010; extends N-578) | 20 voiceover files in S3, catalogued in `lesson_voiceovers` |
| C5 | N-603 | API serves presigned S3 URLs for playback, scoped per lesson/language/segment | Frontend can fetch audio securely; no public bucket reads |

### D — Cognito auth migration (the parked 8 tasks, un-parked today)

This retained sequence is governed by the current tracker constraint: **straight to Cognito through
controlled invite/password-reset only.** Existing learners are handled one at a time through the approved
pilot/cutover evidence path; no bulk reset, self-service migration, or dual-auth route is permitted.

| # | Row | Task |
|---|---|---|
| D1 | N-604 | Frontend SDK swap — `react-oidc-context` + `oidc-client-ts` replace Supabase Auth SDK |
| D2 | N-605 | API JWT validation — Cognito JWKS + issuer replace Supabase JWKS/issuer (hard item) |
| D3 | N-606 | Controlled learner-by-learner invitation/password-reset with user communication and named-pilot evidence before the flip (hard item); no bulk reset. |
| D4 | N-607 | Attribute mapping — email/phone/`user_metadata` → Cognito, incl. the `tenant_id` claim the RLS layer reads (N-420) |
| D5 | N-608 | Verification state migration — no verified learner regresses |
| D6 | N-609 | Test sign-up — SES delivers the branded verification email |
| D7 | N-610 | Test sign-in — Cognito JWTs validate through the API end to end |
| D8 | N-611 | Decommission Supabase Auth + Resend — only after D1–D7 verified |

### E — Infrastructure & routing

| # | Row | Task |
|---|---|---|
| E1 | N-612 | Finalize the tutor URL the frontend connects to (`VITE_TUTOR_URL=https://learn.quintt.co.in/tutor`; carries N-583) |
| E2 | N-613 | Gateway scope defined (carries N-582): which routes/services the in-app gateway exposes — rate limiting first, virtual keys/budgets, model routing last per ADR-ENG-003 |
| E3 | N-614 | Security-group tightening: replace `0.0.0.0/0` with specific IPs **after the migration settles** — deliberately last |

### H — Hardening backlog (the catalogue's core Phase 2 definition)

- **The 13 PILOT-GATE rows** (B-07, B-25, B-27, B-28, B-34, B-48, B-56, C-23, F-01, F-03, F-04,
  F-06, G-01). On RDS these become ordinary migration work against a real database with backups
  and PITR; B-27 and the B-22/B-23 out-of-band class are expected to close with the
  AUDIT-RDS-002 post-check (N-617) — do not move the PILOT-GATE count until it lands.
- **N-615 — INC-001**: admin-students route 500 on RDS (objects verified in the chain 30 Oct).
- **N-616 — FDE reindex into the tutor corpus** after B1: re-chunk + re-embed with the unchanged
  model (N-575); the N-574 gate re-run so FDE lessons are citable; corpus stays free of
  item-bank/answer-key text (V-09e, E-03).

## 3. Order and dependency rules

- **A0 first — AUDIT-RDS-003 (N-618), immediately.** Run 2 measured that the flip never
  happened (both containers CLASS=SUPABASE) and that Aurora has never been read. No BUILD
  packet flips a service toward an unmeasured database: Aurora parity + exposure facts land
  first.
- **Security expedite, inserted by A0 run 1 (13 Nov):** exposure answered **YES — SEVERITY
  HIGH** (public EIP on the RDS ENI + default-SG tcp/5432 world-open + live handshake
  [[AUDIT-RDS-003-Results-2026-11-13-v1.0]]). Narrow closure NOW: **SEC-EXPOSE-001 (N-619)** —
  revoke the world-5432 rule + `--no-publicly-accessible` (zero production impact: nothing
  consumes Aurora yet). Then **A0-R2** (N-618 rerun, packet v1.1 PATH T — one Founder credential
  paste over an SSH tunnel). **SEC-EXPOSE-001 landed 13 Nov ~10:35 UTC (all-pass; EIP
  auto-released by RDS, so N-620's EIP item is closed); the rerun is now staged, halted at the
  credential gate awaiting the one operator paste.** Then **B1 (N-620)**: credential custody into
  Secrets Manager / SSM, container env FROM it, password rotation scheduled.
- **A0 verdict landed (13 Nov): PARTIAL** — the cutover carried schema + transaction/curriculum
  data but missed the ledger, `programmes` rows, the chunk corpus, and `auth.users`
  ([[AUDIT-RDS-003-Results-2026-11-13-R2-v1.0]]). Ordering refinement: **N-621 (gap
  enumeration, read-only) → N-622 (surgical apply + ledger repair + parity re-run)** now stand
  between N-618 and the flip rows; N-590–N-592 remain gated exactly as before. Supabase remains
  the live production database through all of this — nothing Supabase-side is decommissioned.
- **13 Nov, afternoon:** N-621 DONE (gap is data-class only — schema, extensions, functions,
  RLS all present); N-622 authored as a closed-write-set packet (snapshot → COPY-restores
  → one RLS flag → drift rule → parity close). Run 1 then refined it on live evidence
  (v1.3, after the FK halt): the cutover's missed list is **six** loads (`coupons` is the sixth — surfaced when payments' FK couldn't resolve against an empty Aurora coupons table) (ledger ✓ landed; `programmes`,
  `chunks`, `profiles`, `payments` pending), and the DDL itself diverged at column level
  — and run 1's probe showed the divergence is sharper than nullability: Aurora's
  `programmes` carries `tenant_id uuid NOT NULL`, a column **the live source dropped**
  outright after the tail apply (implying the chain's final instruction was applied on 12 Nov
  then superseded that same day). The resolve is structural mirroring (drop the column on the
  empty Aurora table), probe-first, never fabricated values; packet v1.2 records the upgrade. `auth.users` copy dropped on evidence (zero FK
  referents; the app's identity plane is `public.users`/`public.tenants`; D reads Supabase Auth
  until its own move). The flip (N-590) remains after
  all of that. E3/N-614 keeps the remaining tightening, on its original last-in-phase ordering.
- **A next, immediately after A0.** Everything else in Phase 2 measures against a database that
  is actually RDS. **And because production still runs on Supabase, Supabase is the live
  production database until A3 — nothing Supabase-side is decommissioned or assumed dead.**
- **Then B, C, D, E, H in parallel** across lanes, subject to these rules:
  - D needs A stable — the cutover changes auth-adjacent environment.
  - C4 needs C3's GPU window; C5 needs C1 + C2.
  - B5/B6 coordinate with D on enrolment entry; B done-criteria do not wait on D.
  - H runs continuously; N-616 runs only after B1 lands content.
  - E3 runs last — no open network moves while services are being flipped. Known trap: the
    port-22 `/32` has fired five times on operator-IP churn (N-394/N-396); the fix must not
    trade reachability for lock-in.
- **Phase 3 frontend redesign stays deferred.** Its start gate
  ([[Academy-Frontend-Completion-Plan-v1.0]] §7) is unchanged and now reads off this phase —
  N-576 done (recorded), N-582, N-577–N-579, hardening, N-583.

## 4. Rulings applied at phase entry

1. **D27 governs FDE pricing** (Founder, 2026-11-13): ₹15,000 **final**, no "+GST" wording — we
   are not GST-registered. The brainstorm line "Rs 15,000 + GST" is corrected in tracker N-597.
2. **N-576 stood DONE for half a day.** The post-check ([[AUDIT-RDS-002-post-cutover-verification-v1.0]]
   run 2, 13 Nov — [[AUDIT-RDS-002-Results-2026-11-13-R2-v1.0]]) measured: Aurora provisioned ✓
   but both containers CLASS=SUPABASE, and Aurora content never read — the recorded flip never
   happened. The row is **REOPENED** ("gaps reopen the row" — executed), and its closure is
   redefined: N-618 parity verified + N-590–N-592 landed. The discipline worked as designed:
   the statement got the phase moving; measurement corrected the record before any BUILD packet
   trusted it.
3. **Database cost basis changed by measurement (13 Nov):** the account runs **Aurora —
   aurora-postgresql 17.9 on db.t4g.medium with writer and reader endpoints** — not the ADR §8.3
   vanilla-RDS ~$14–20/mo the vault was pricing. The ADR pricing line is flagged for a revision
   decision (this plan does not edit doctrine). Cost Explorer 1–14 Nov nets ≈ $0 because Activate
   credits exceed usage; the real Aurora run-rate is unreadable from a credits-zeroed window and
   stays open until a payable month lands.
4. **No public claim ahead of product** (build rule 2): Phase 2 changes no site copy until the
   corresponding row is DONE.
5. **Mock stays off** (N-103): the tutor never answers without retrieval, during Phase 2 work or
   after it.
6. **Naming:** the platform is **Quintuple Academy** (formerly MindFleet Academy Platform); the
   programmes are **AI Governance** and **FDE**. Historical documents keep historical wording.

## 5. What Phase 2 is not

- Not the frontend lesson-module redesign (Phase 3; separate arena account, one repo at a time).
- Not SNS SMS/OTP (N-586 — explicitly NOT PRIORITY; email verification carries the phase).
- Not the website packet (N-580 — its own small packet, S3 + CloudFront).
- Not Phase 1 rework: if A2/A3 surface cutover defects they land in the tracker as findings, not
  as a re-opened phase.

## 6. Phase 2 done definition

Phase 2 closes when, **on production over RDS**: the API and tutor are verified against RDS
(A2/A3); a learner can enrol, pay (SKU recorded), learn, submit the capstone, pass the viva and
hold a publicly verifiable FDE certificate; the WS-T1 S01–S10 voiceovers (en+ta) play through
presigned URLs; auth runs on Cognito with Supabase Auth and Resend decommissioned; the tutor
cites FDE lessons when asked FDE questions; the 13 PILOT-GATE rows are DONE; and every row
N-590–N-616 is DONE with evidence in tracker §9.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.32 | 2026-11-13 | Added an outcome-level current-delivery authority notice: Platform PR #33/PR #34 source contract merged at `d15dcba2ff3bd477d099fea540ca5d2566600245`; Infra PR #7 must be corrected to canonical schema-1. Explicitly separates that source result from AWS MVP readiness and any production operation, and points launch decisions to the active Production-Live Delivery Tracker. | Arena |
| v1.31 | 2026-11-13 | **B1 CLOSED (RDS + local green, byte-verified ×2); B2 STARTED** — packet v1.0 + P0 probe out; banks measured at 240 items vs D23's 540 target. |
| v1.30 | 2026-11-13 | **B1 vault-side COMPLETE.** 36/36 FDE learner-pack records emitted (all 36 labs read; activities authored per-lab; T1–T8 + T5b applied); verifier green (G1–G7, composition 50/6/44, 7,200 min); manifest v1.1 hash table is the apply-time assertion basis. Next: founder-local BUILD-B1 apply (P0->D5), B2 item bank is the next vault-side lane. | AG via session |
| v1.29 | 2026-11-13 | **B OPENED — B1 running (N-593 IN PROGRESS).** Canon 36/36 measured; two-part execution (vault pack authored in-repo; founder-local migration apply). BUILD-B1 v1.0 + `_Learner-Pack-Manifest-v1.0` + exemplar record committed; production cadence F1→F5, then D2 emit. B2/B3 queue unchanged. | AG via session |
| v1.28 | 2026-11-13 | **WORKSTREAM A CLOSED (A1+A2+A3 all PASS).** Phase-2A's 'immediate' item is fully discharged on evidence; parallel lanes (B/C/D/E/H) now open with the database layer finished and proven. Next natural opener: B (FDE revenue build) — content lanes first (B1/B2 don't touch infrastructure). | AG via session |
| v1.27 | 2026-11-13 | A3 v1.2: sslmode=no-verify authorized on probe evidence (TLS on, CA-verification off — prod-consistent with the API); H-lane gains the CA-pinning row covering both services. Seventh correct stop-before-write. | AG via session |
| v1.26 | 2026-11-13 | N-592 split into stages on Founder evidence (no tutor frontend exists — N-583's dead Fly URL is the same fact): S1 swap-with-absolute-verification proceeds now; S2 interactive citation gate = N-583 acceptance. Workstream A closes when S1 lands; the gate protects the frontend lane instead. | AG via session |
| v1.25 | 2026-11-13 | BUILD-A3 Phase 0: tutor = Supabase-direct (frozen corpus risk measured live); swap staged, gated on operator-captured pre-swap citations; box topology corrected (Caddy proxy; ollama embeddings; tutor/api/frontend container map). | AG via session |
| v1.24 | 2026-11-13 | N-592 (A3) packet authored — probe-first with a three-way decision matrix; N-574 identical-citation gate mandatory in every path; UI-preferred execution to keep tokens wholly out of relays. Closing this row completes Workstream A definitionally. | AG via session |
| v1.23 | 2026-11-13 | **N-623 DONE.** Aurora is not just serving but *addressed by our name*; failover becomes a DNS event, not a deploy. H-lane adds one hygiene row (pg `rejectUnauthorized:false` → pin the CA bundle). | AG via session |
| v1.22 | 2026-11-13 | N-623 design locked on the Wix answer: public DNS untouched (Wix remains authority); the standard link is a Route 53 **private** hosted zone `internal.quintt.co.in` (VPC-scoped — needs no Wix involvement at all) with CNAME `db.internal.quintt.co.in` → Aurora writer endpoint. Two DNS traps avoided by design: (i) zone apex can never be a CNAME, so `db.quintt.co.in` as its own zone would force a static A record (the raw IP we banned); (ii) a PHZ for all of `quintt.co.in` would shadow Wix inside the VPC and break the box's public-name resolution. | AG via session |
| v1.21 | 2026-11-13 | **N-590 DONE — the flip is production.** Data plane verified on Aurora (private IPv4, counts, public-gateway catalogue); auth by platform audit-log evidence; curl replication waived by Founder. Parallel lanes open next session. | AG via session |
| v1.20 | 2026-11-13 | Public catalogue route confirmed (200 anonymous — Pentagon posture scan's unauthenticated-discovery note corroborated); data-plane flip evidence complete; the auth smoke narrows to pure token issuance. Shell-compat lesson logged (zsh read flags). | AG via session |
| v1.19 | 2026-11-13 | Auth plane final: Supabase-only (no app login route at all); flip correctness rests on data-plane evidence, auth smoke validates JWT validation. Relay hardening: tokens are credentials; curl -sf in pipes. | AG via session |
| v1.18 | 2026-11-13 | Smoke-account doctrine: **Dashboard Auto-confirm only, never the SQL editor** (Supabase's own warning; hand SQL on auth.users corrupts the auth plane). The flip's last manual gate is one dashboard click away. | AG via session |
| v1.17 | 2026-11-13 | Packet-correctness mid-flight: public smoke URL was extrapolated (`academy.quintt.ai`) rather than cited; Founder corrected to `learn.quintt.co.in` (PRD §3). BUILD-A1 v1.1 fixes all three smoke lines. Standing doctrine added: packet URLs cite the canonical doc. | AG via session |
| v1.16 | 2026-11-13 | **The flip is verified live** (BUILD-A1 Step 1 PASS): `db=172.31.19.77/32`, `academy_production`, users 45, chunks 1153, two programmes, clean api logs. What remains: the authenticated smoke (now operator-run-locally due to the relay's no-TTY limit) and the deliberately-held rollback drill. Supabase's long stretch as production is measured, not assumed, at its end. | AG via session |
| v1.15 | 2026-11-13 | Architecture formally settled: **auth plane = Supabase Auth (JWT-issuing), data plane = the flipped DATABASE_URL (Aurora)** — the flip cannot affect login because login never touches `DATABASE_URL`; it reads Aurora *after* the JWT's already issued. Smoke-account hand-off is Founder-side (UI-created, natural landing in Supabase auth.users). Option B = flip now, auth smoke post-soak. | AG via session |
| v1.14 | 2026-11-13 | BUILD-A1 in flight. Probe phase measured the live box layout (packet's path assumptions corrected by the executor); IPv6-vs-private-IPv4 pinned as the flip discriminator; founder-password problem resolved by doctrine (no live personal credential in any relay) → one-time smoke account authorized as the auth proof. Flip write still pending. | AG via session |
| v1.13 | 2026-11-13 | **BUILD-A1 (N-590) authored** — the flip packet: two writes (env line + restart), rollback drill built *into* the run (measured both directions), smoke barrage from the proven audit suite standing as the run's PASS gate. This is the packet whose completion ends "provisioned ≠ flipped." | AG via session |
| v1.12 | 2026-11-13 | The one outstanding U-lane question from N-622 resolved (Founder: coupons were test rows, not campaigns — deletion was intentional hygiene). The remediation lane has **no outstanding anomalies**; only a provenance tick (bookmark_ordering) remains, non-blocking. Next packet: **BUILD-A1 (N-590)** — the flip itself. | AG via session |
| v1.11 | 2026-11-13 | **N-622 DONE (verdict PASS) — Aurora is a faithful mirror.** Eight write units landed (snapshot → ledger → DDL mirror → programmes → coupons → profiles → payments → chunks → RLS), five halts absorbed, parity close all-PASS. N-590's gate is met on evidence; the flip lane (A → smoke → tutor-swap) is now authorizable. | AG via session |
| v1.10 | 2026-11-13 | N-622 run 1 at 6-of-8: the W2a coupon load surfaced a production-side anomaly — `VTQFUCLR` gone from *both* databases (morning read vs now), meaning a production coupon was changed during the Production Freeze. Doctrine call: source-of-truth carries (accept present-day as the truth the mirror reflects), record the delta, proceed. The freeze-exception question lands on the Founder's plate (E/U lane hygiene). | AG via session |
| v1.9 | 2026-11-13 | N-622 run 1 at 5-of-7 writes: ledger (66/head 20261106120000), programmes (2 rows, FDE live@1500000), profiles (20) on Aurora; payments FK-halted on empty parent coupons (Supabase 2, Aurora 0) — the sixth missed load; W2a authorized (parent-first coupon COPY); doctrine added: parents before children, never strip FK columns. | AG via session |
| v1.8 | 2026-11-13 | N-622 run 1 mid-flight: Step-2b probe settles the divergence class (3-of-4 identical; `programmes` differs structurally — source has no `tenant_id` at all); bounded authorization upgraded to extra-column-drop-on-empty-table, source-mirroring doctrine confirmed; the 12-Nov cutover's full-chain question is answered functionally for the five touched tables (tail applied, then superseded same-day by Supabase's own later migration). | AG via session |
| v1.7 | 2026-11-13 | N-622 run 1: W0 snapshot available; W1 ledger landed; three correct halts absorbed into packet v1.1 (standing port-22 clause; W2b/W2c profiles+payments; Step 2b DDL parity probe + bounded align-to-source). Six-load missed list now the record of what 12 Nov skipped: ledger, programmes, chunks, profiles, payments, coupons (the last surfaced by W2c's FK halt). | AG via session |
| v1.6 | 2026-11-13 | N-621 evidence processed; BUILD-RDS-APPLY (N-622) authored — the phase's first write packet against Aurora, with a protective snapshot first and a parity re-run as its own close. Seeding decisions (COPY-transfer for chunks; programmes from source; ledger wholesale; auth.users skipped) are now recorded as evidence-derived, not chosen. | AG via session |
| v1.5 | 2026-11-13 | A0's verdict processed: **PARTIAL — four missing loads enumerated** (ledger, programmes, chunks, auth.users). N-621/N-622 inserted between N-618 and the flip rows; the flip's gate is now explicit: N-622's parity re-run PASS. Seeding method for chunks to be evidence-picked by N-621's size probe; model unchanged (N-575); FDE's own reindex (N-616) lands on top of the seeded corpus later, unchanged. | AG via session |
| v1.4 | 2026-11-13 | SEC-EXPOSE-001 (N-619) executed clean — done before lunch on the same calendar day the exposure was measured; public 5432 closed, private box path opened, EIP auto-released. N-618's rerun staged and correctly credential-gated; the phase's critical path now runs through one human act (the paste), then the parity table. | AG via session |
| v1.3 | 2026-11-13 | A0 run 1 inserted the security expedite into the ordering: **SEC-EXPOSE-001 (N-619) now runs before the N-618 rerun** (which moves to PATH T — Founder credential paste over an SSH tunnel — once public access closes), then **B1 credential custody (N-620)** before the flip. Q1's blocker is established as human custody of the credential (inventory all-negative). Correction carried from [[AUDIT-RDS-003-Results-2026-11-13-v1.0]]: EIP `13.232.130.144` is the RDS ENI's public address, not an orphan leak. | AG via session |
| v1.2 | 2026-11-13 | The post-check landed and changed the phase's ground truth: **N-576 REOPENED — Aurora provisioned (aurora-postgresql 17.9, db.t4g.medium, writer+reader, encrypted, 7-day) but both production containers CLASS=SUPABASE; Aurora content never read.** Ordering gains **A0 = AUDIT-RDS-003 (N-618): Aurora parity + exposure** gating N-590–N-592; Supabase is recorded as still the live production database until A3 (nothing Supabase-side decommissioned). Ruling 2 records the reopen and closure redefinition; ruling 3 records the Aurora-class cost basis (ADR §8.3 pricing flagged for revision; CE credit-zeroed window noted). PILOT-GATE count and the 13 rows are untouched — the reopen does not move them. | AG via session |
| v1.1 | 2026-11-13 | Post-check pointer moved from AUDIT-RDS-001 to [[AUDIT-RDS-002-post-cutover-verification-v1.0]] (tracker N-617): RDS-001 targeted the Supabase-side ledger pre-cutover and is superseded for this purpose; RDS-002 is the estate-wide read-only packet authored for the opencode relay, including the engine/class/cost question and the A1/A3 container-class precondition probe. | AG via session |
| v1.0 | 2026-11-13 | Initial plan at Phase 2 entry. Records the phase state (Phase 0 evidenced DONE; Phase 1 DONE Founder-stated with the AUDIT-RDS-001 post-check pending; SES live; Cognito console configured; FDE canon authored; 0/~1,153 FDE chunks). Fixes six workstreams — A (API→RDS), B (FDE programme build), C (TTS), D (Cognito, the un-parked §9 eight), E (infra & routing), H (hardening: 13 PILOT-GATE rows, INC-001, FDE reindex) — with tracker rows N-590–N-616, dependency rules (A first; then parallel lanes; E3 last), and six entry rulings incl. D27 governing FDE pricing (₹15,000 final, no "+GST"). | AG via session |

| v1.0 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. | Academy authoring |
