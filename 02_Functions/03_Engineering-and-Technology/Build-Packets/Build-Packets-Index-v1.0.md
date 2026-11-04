---
title: "Build Packets — index and relay procedure"
type: standing-index
status: living
version: v1.51
last_updated: 2026-11-04
owner: Founder
classification: internal
agent_scope: internal-exclude
tags: [build-packet, standing-index, relay]
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/Build-Packets-Index-v1.0.md"
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[Recon-BR-002-Results-2026-10-30-v1.0]]"
  - "[[RECON-BR-004-pr-check-diagnosis-v1.0]]"
  - "[[BUILD-CI-005-make-api-ci-green-v1.0]]"
  - "[[BUILD-CI-006-migration-chain-reproducible-v1.0]]"
  - "[[RECON-BR-007-content-authority-pr-12-v1.0]]"
  - "[[BUILD-CONTENT-008-chain-is-truth-v1.0]]"
  - "[[BUILD-AWS-010-fly-to-aws-v1.0]]"
  - "[[BUILD-AWS-013-event-deploy-v1.0]]"
  - "[[BUILD-SALVAGE-015-opencode-closeout-v1.0]]"
  - "[[BUILD-MERGE-016-verify-main-v1.0]]"
  - "[[BUILD-SCHEMA-017-activity-submissions-v1.0]]"
  - "[[BUILD-CONTENT-018-sixteen-activity-headings-v1.0]]"
  - "[[AWS-Console-Runbook-2026-11-02-v1.0]]"
  - "[[BUILD-FE-011-shell-and-palette-v1.0]]"
  - "[[BUILD-LOCAL-012-local-environment-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
  - "[[Delivery-Programme-Status-2026-10-30-v1.0]]"
  - "[[BUILD-AWS-010-Step1-Results-2026-10-30-v1.0]]"
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[AI-Governance-Experience-v1.0]]"
  - "[[BUILD-CONTENT-020-criteria-3-and-5-v1.0]]"
  - "[[BUILD-CATALOGUE-021-two-programmes-and-pricing-v1.0]]"
  - "[[BUILD-COMMIT-022-commit-and-deploy-v1.0]]"
  - "[[BUILD-FE-023-catalogue-d-add-v1.0]]"
  - "[[BUILD-FE-025-r12-dashboard-v1.0]]"
  - "[[BUILD-PLATFORM-026-programme-identity-and-account-surfaces-v1.0]]"
  - "[[BUILD-OPS-024-ssh-is-down-site-is-up-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[academy-platform-engineering-handoff]]"
---

# Build Packets — index and relay procedure

A packet is one self-contained instruction set that a repository agent runs and reports back on. The vault authors the packet; the account that holds the repositories executes it; the human carries the output between the two. No shared repository, no shared credentials, no automatic sync — the relay is a person.

## The five audit packets

| Packet | Repository | Steps | The question it settles |
|---|---|---|---|
| `AUDIT-AP-001` | academy-api | 10 | What exists at this commit, and is the removed `/formative` route actually gone |
| `AUDIT-FE-001` | academy-frontend | 11 | **Was the design system ever built** — a count of the 32 named tokens, plus the eight governance-first UI principles |
| `AUDIT-PL-001` | academy-platform | 12 | Migration head, the deploy gate, and whether the organisation and programme dimensions exist |
| `AUDIT-TU-001` | academy-tutor | 14 | Whether the Tutor matches its own locked ADR values — retrieval, abstention, audit hard-stop, RAGAS gate |
| `AUDIT-IN-001` | academy-infra | 15 | What the deploy configuration actually declares, and which proof mechanisms are absent |
| `AUDIT-BR-001` | **all five at once** | 6 | Is `main` the newest true state in every repository, and what sits outside it — merged branches, stranded branches, unpushed work |
| `RECON-BR-002` | **all five at once** | 5 | How the stranded branches relate (stack or independent), what each merge candidate would land, what is unpushed, and whether production code is on `main` at all |
| `BUILD-BR-003` | **all five at once** | 7 | **The write step.** Merges `main` to production parity by the shortest-containing-branch rule, preserves the five single-copy branches, and cleans up only what ancestry proves |

**Results:** the five repository audits have been executed, the branch audit too ([[Branch-Reconciliation-Results-2026-10-30-v1.0]]), and the topology run that followed it ([[Recon-BR-002-Results-2026-10-30-v1.0]]). The topology is a trunk with side branches; the frontend forks. `AUDIT-BR-001` was written afterwards, on the finding that branch state across five repositories has never been reconciled in one place. The verification record is [[Audit-Results-2026-10-30-Academy-Repos-v1.0]] — per-repository disposition, the version alignment that decides how far each result can be trusted, eighteen findings, and the frontend conclusion.

All five are read-only. None requires a credential. Each ends with an evidence bundle whose parts include at least one check whose correct answer is *nothing found*.

## The delivery packets — Fly out, experience in

Reconciliation is closed. These two carry the work that has a deadline.

| Packet | Repository | Steps | The question it settles |
|---|---|---|---|
| `BUILD-AWS-013` | **academy-infra** + **academy-platform** | 8 | **The event packet.** `t4g.small`, Caddy instead of ALB, no tutor, local build → ECR, ~$15/month. Answers one question: is the platform on a real URL with real seed data and a working login **before 5 November**. Supersedes `BUILD-AWS-010` steps 4, 6 and the build path of 3 |
| `BUILD-AWS-010` | **academy-infra** | 9 | Can the six services that run on Fly run on one EC2 instance behind an ALB, in Mumbai, with a two-minute zero-downtime deploy and a one-command rollback — before Fly deactivates |
| `BUILD-CATALOGUE-021` | **academy-platform** + **academy-api** + **academy-frontend** | 11 | **Two programmes, three SKUs, one retired enum.** The catalogue shows AI Governance (₹10,000 + GST), FDE (₹15,000 + GST) and both (₹15,000 + GST) — **and FDE ships as a locked static syllabus, because 36 lesson rows would turn the dashboard's `5 of 25` into `5 of 61`.** Migration `0104` retires the March classroom values (`foundations` / `practitioner` / `builder`), admits `fde`, drops the coupon programme constraint and adds `modules.programme`. **Ruling: the bundle is two enrollments and two payment rows sharing one `provider_reference`, not a third programme value.** Answers: *can a second programme be sold without a programmes table?* |
| `BUILD-COMMIT-022` | **academy-platform** → **academy-api** → **academy-frontend** (one prompt each) | 4 prompts | **The five uncommitted items, plus the migration that lives in production and in no file.** Four paste-ready prompts, one repository each, in order: commit the two migrations; commit the api work and deploy from `HEAD` and count `422`s; commit the frontend work, validate four build args **by shape**, boot-test the image, then deploy. **Every prompt has a halt rule, and none of them runs SQL.** Answers: *what does the founder paste, to get from uncommitted to deployed?* |
| `BUILD-FE-023` | **academy-frontend** | 11 | **D-ADD: new files only.** The catalogue (two programmes, one bundle), the FDE syllabus page (36 lessons, 5 strands, 7200 minutes, static data — **no lesson row**), and the enrolment screen a click lands on. **It may not open the lesson route, the module route, the dashboard, or any payment module** — because `main` already carries `902a904`, pushed and never run, and two unverified changes in one image make a failure unattributable. Answers: *can the catalogue ship while the deploy is blocked?* |
| `BUILD-OPS-024` | **the AWS console** (no repository, no agent) | 5 | **SSH is down and the site is up.** A 200 on `learn.quintt.co.in` plus a TCP timeout on 22 rules out the instance, the app, `sshd` and DNS, and leaves the security group's port-22 rule — which the existing console runbook already predicted as *"your IP changed"*. **Five checks, four of them read-only, ending in one field: set 22 to `My IP`.** Also rules out the dangerous moves (**do not reboot, stop or replace the box**) and sets the deploy order for when it returns. Answers: *is the platform down, or just my key?* |
| `BUILD-FE-025` | **academy-frontend** | 2 blocks | **`r12`: the dashboard shows two programmes.** Four edits in three components — the dashboard's `mastery` → `complete`, **one of three identical locked placeholders replaced by the real FDE card** (counts and price imported from the modules that assert them), and **the badge scoped so `cited` renders only where a source with a link is shown**. **The second block builds `r12` from a named commit, validates four args by shape, boot-tests, and checks `/programmes/fde` returns 200 — the inverse of `r11`'s check, because here the catalogue is supposed to be present.** Answers: *what does the event actually see tomorrow?* |
| `BUILD-PLATFORM-026` | **academy-platform** + **academy-api** (+ one frontend string) | 8 steps | **Programme identity and the account surfaces, backend only.** A `programmes` table so the catalogue stops being a constants file; five nullable tax-capture columns so a GSTIN costs nothing later; `programme_interest` so "Register interest" stops opening Support; **enrolment provenance so an `active` enrolment must state a reason** — without revoking the 13 learners who have no payment record; re-triggerable, versioned onboarding; the `avatars` bucket; preferences over existing consent; billing as a read model. **No design decision is in it.** Answers: *what must the backend return before the catalogue can be redesigned?* **APPLIED — ledger `20261104225141`. API **LIVE as `r3` (`aa239d9a`)**. Frontend PR #17 merged as `f25a0c8` but **`r13` was rolled back to `r12`** on a dashboard 401 that also fails on `r12`. Part U records why the rollback isolated nothing; Part W records **`r13` live and the GST claim closed**. Build provenance fixed (`dd6432a9`); the dashboard fault and step 6 and 7–8 open.** |
| `BUILD-CONTENT-018` | **academy-platform** (lane 1) | 1 | **The heading, not the rewrite.** 16 lessons carry a complete `self_paced_activities` schema and **no `## Activity …` heading in `lesson.content`** — and the heading is what the player parses. Migration `0102`, 16 guarded UPDATEs. Answers: *why does Tier 2 show nothing to do when the activity is fully specified?* |
| `BUILD-SCHEMA-017` | **academy-platform** (lane 1) | 2 | **The table that does not exist.** Migration `0101_activity_submissions` — one row per (user, lesson, activity), answers as JSONB, `status` + `submitted_at` making a submit atomic, RLS mirroring `assessment_attempts`. **Criterion 4's root cause**: activities have been authored since `0041` and rendered ever since, and nothing has ever stored a response. |
| `BUILD-MERGE-016` | **all five `quintt-ai` repos** (reads seven) | 1 (read-only) | **The pre-handover audit.** Before a cloud agent works from `main`, `main` must *be* main. Measures four facts — behind a side branch, **ahead of `origin/main`**, behind `origin/main`, work in a stash or detached HEAD. **Merges nothing.** Answers: **is anything on a branch that `main` never received?** |
| `BUILD-SALVAGE-015` | **all eight** (five lanes + three non-lanes) | 5 | **The handover packet.** opencode is out of credit for ~19 h, so the codify agent is replaced by **five Arena lanes, one repository each**. Before a lane can start, every repository must be pushed — a lane can only see pushed bytes. Census, pre-salvage hashes, one commit per repo, no force, no fixes. Answers: **is anything on this machine unsaved, and can a blind lane start from `main`?** |
| `BUILD-FE-011` | **academy-frontend** | 7 | Does the product stop looking unfinished: the palette applied, the watermark out of the content layer, the viewport used, the learner navigation reduced to four items |

**Deployment is unpaused (2 Nov).** Wix access returned, so the DNS blocker is gone. The 5–6 November founder event needs a live product: **`BUILD-AWS-013` is now the packet that runs, and it is the only one with a clock.** It is `BUILD-AWS-010` cut down to the three services and one box the event actually needs — no ALB, no CI, no tutor, ~$15/month instead of ~$99. `BUILD-LOCAL-012` resumes on 7 November.

**Run `BUILD-AWS-010` first.** Fly cuts off in three to five days and nothing else has that clock. It is lift-and-shift and touches no application source, which is why it can run while **R-1** is open — but the *cutover* step must carry no new code. `BUILD-FE-011` is independent of the migration in mechanism and dependent on it in schedule: a redesign on a host that is about to disappear is work done twice.

**Deliberately not packets yet.** `B7` demo seed data lives in `academy-platform`, not the frontend, and writing it inside `BUILD-FE-011` would break the one-repo-at-a-time relay rule. It gets its own packet once `BUILD-FE-011` merges. `B2` (catalogue), `B3` (lesson experience), `B4` (governance diagrams) and `B6` (motion) are FE packets that need the shell settled first — motion on an unsettled layout is polish applied to a defect.

## How to run one

1. Open the packet file. Select the whole file.
2. Paste it into a chat window that has access to that one repository — the repository agent reads it as its instructions.
3. The agent's only job is to run the commands in order and print the bundle. It is told not to fix anything.
4. Copy the bundle back into this chat, unedited.
5. The vault records the result. Nothing becomes `DONE` on the strength of a summary; the claim is marked `VERIFIED` or `UNCONFIRMED` with the bundle cited.

## Order

Run them in this order, because each one's answer changes what the next packet can assume:

1. **`AUDIT-BR-001`** — runs once, in a window that can see all five repositories. Nothing else should start on a repository whose `main` is behind or whose branches hold stranded work: a build packet applied to a stale checkout produces a diff that cannot merge.
2. **`RECON-BR-002`** — reads the same estate and answers the questions `AUDIT-BR-001` could not: ancestry, merge cost, and production parity. Run it before writing any merge plan; the api stack ends in a release that was rolled back, so depth is not a proxy for safety.
3. **`BUILD-BR-003`** — the only packet here that writes. One step per turn, seven rules, no deploy, and a rehearsed revert for every merge.
4. **`AUDIT-PL-001`** — the migration head and the programme dimension set the base for everything else.
5. **`AUDIT-AP-001`** — contract state, and whether the removed route is really gone.
6. **`AUDIT-TU-001`** — the locked parameters, and whether the golden Q&A set exists.
7. **`AUDIT-IN-001`** — the proof mechanisms; without these, later work cannot prove it reached production.
8. **`AUDIT-FE-001`** — last, and deliberately so: its token census decides whether the frontend work is a redesign or a first build.

The order is a dependency order, not a priority order. The frontend is the most consequential of the five and the one the market has already rejected; it runs last because the answer from the other four tells us what the new interface must sit on top of.

## What this directory is not

- It is not a specification store. Specifications live in `03_Verticals/03_MindFleet-Academy-Platform/`. A packet cites them; it does not replace them.
- It is not a status board. Status lives only in `academy-platform-completion-tracker.md`.
- It is not a place for credentials, transcripts containing credentials, or environment values.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial index. Names the five audit packets with the question each settles, the five-step relay procedure, the dependency order that puts the frontend last on purpose, and three things the directory is not. | masterpod (Strategy & Capital) |
| v1.1 | 2026-10-30 | Adds the results pointer after all five packets were executed and verified. | masterpod (Strategy & Capital) |
| v1.2 | 2026-10-30 | Adds `AUDIT-BR-001` (branch reconciliation across all five repositories, one opencode window) as step 0 of the order: a build packet applied to a stale checkout cannot merge. | masterpod (Strategy & Capital) |
| v1.3 | 2026-10-30 | Adds `RECON-BR-002` at step 2 and points at the branch results record. Depth is not a proxy for merge safety: the longest api branch ends in a release that was rolled back. | masterpod (Strategy & Capital) |
| v1.4 | 2026-10-30 | Adds `BUILD-BR-003`, the first write packet: merge main to production parity by the shortest-containing-branch rule, then hygiene guarded by ancestry. | masterpod (Strategy & Capital) |
| v1.5 | 2026-10-30 | Points at the RECON-BR-002 results. Records that the frontend forks at `org-dashboard`, so one merge per repository is not a sufficient rule. | masterpod (Strategy & Capital) |
| v1.6 | 2026-10-30 | Adds `RECON-BR-004` (api PR #8 check diagnosis) and `BUILD-CI-005` (the platform-side fix that unblocks it). Records that the reconciliation stops being a git problem at PR #8 and becomes a migration-chain problem. | masterpod (Strategy & Capital) |
| v1.7 | 2026-10-30 | Adds `BUILD-CI-006`. Records that `0083` was one instance of a class: the migration chain has never been reproducible from zero, and production data has a provenance the migrations do not describe. | masterpod (Strategy & Capital) |
| v1.8 | 2026-10-30 | Adds `RECON-BR-007`. The items validator passes, but only proves items agree with the manifest — it cannot see `_src` or the chain, so it cannot decide whether platform #12 is the sync it was asked for or a second variant of the same content. | masterpod (Strategy & Capital) |
| v1.9 | 2026-10-30 | Adds `BUILD-CONTENT-008`. The answer to RECON-BR-007: the manifest is a frozen production snapshot, the items validator compares the JSONL to it and is therefore circular, and the migration chain is the only artefact whose gate can fail meaningfully. | masterpod (Strategy & Capital) |
| v1.10 | 2026-10-30 | `BUILD-CONTENT-008` complete — `0099` merged, item binding asserted over all 25 lessons with no exceptions. Records the three things completion does not mean: the JSONL validator is still circular, both chains discard their own notices, and production is unchanged. | masterpod (Strategy & Capital) |
| v1.51 | 2026-11-05 | **`BUILD-PLATFORM-026` v1.11 adds Part W. `r13` is live and the GST claim is closed**: 0 matches on `/programmes`, `/programmes/fde/enrol` and `/pricing`, all 200, and a founder screenshot showing `Every price is shown in full.` with three clean prices. **No rollback was performed and that was correct** — every rollback condition held. Records why the deploy took four attempts (the rule, not the judgement) and narrows the remaining dashboard fault: **the FDE price is a static constant, so its absence points at a session failure before paint, not a data failure.** | masterpod (Strategy & Capital) |
| v1.50 | 2026-11-05 | **`BUILD-PLATFORM-026` v1.10 adds Part V.** `r13` activated a second time, proved a second time (0 `GST` on three routes, human-confirmed three cards), and rolled back a second time on a dashboard check that fails identically on `r12`. States the rule it violates — **a check only gates a change if it passes on the baseline** — and puts the decision where it belongs: keep `r13` and fix the dashboard separately, or hold a false price live to protect against a defect that exists either way. | masterpod (Strategy & Capital) |
| v1.49 | 2026-11-04 | **`BUILD-PLATFORM-026` v1.9 adds U.7–U.8.** Founder screenshot of `/programmes` on `r12` shows **one sentence plus three price strings** — exactly the 4 `GST` matches the route grep reported, so the measurement was a complete inventory. Records that the screenshot proves **`r12` is still serving**, not that the fix failed: `r13` is parked on the host, measured at zero matches, and has never been activated. | masterpod (Strategy & Capital) |
| v1.48 | 2026-11-04 | **`BUILD-PLATFORM-026` v1.8 adds U.5–U.6.** Frontend build provenance closed: `academy-frontend` PR #18 merged as `dd6432a9`, `VITE_GIT_SHA` is a build argument and the image emits `/build.json`, proven with `deadbeef` and a real main build — **so a rollback no longer begins with archaeology**. Records the state plainly: **`r12` live, `r13` parked, 4 and 3 `GST` matches still serving**, with one human question as the only remaining gate. | masterpod (Strategy & Capital) |
| v1.47 | 2026-11-04 | **`BUILD-PLATFORM-026` v1.7 adds Part U.** `r13` was built, showed **0 GST matches on all three public routes against 4 and 3 on `r12`**, and was rolled back because the authenticated dashboard returned 401 — a condition that also occurs on the `r12` baseline, so the rollback isolated nothing. Records the 401 as a pre-existing 401 with two unequal hypotheses and the ten-second human test that settles it, and files the provenance gap: **the `r12` image has no stamped commit**, so its rollback attribution is inference from a timestamp. | masterpod (Strategy & Capital) |
| v1.46 | 2026-11-04 | **`BUILD-PLATFORM-026` v1.6 adds Part T.** `r3` is live at `aa239d9a`, proven on the host and publicly, with the `r2` rollback image recorded before the rebuild and no data change (2/15/20/80/16). Records what the deploy created: **two catalogues exist**, because the API serves one while the frontend still obeys the constants file — so step 6 is now the highest-value remaining item. And **`N-421` went public**: the unauthenticated route and the policy behind it both lack a tenant filter. | masterpod (Strategy & Capital) |
| v1.45 | 2026-11-04 | **`BUILD-PLATFORM-026` v1.5 adds Part S.** PR #15 merged as `8f26ea2` with `CURRENT_ONBOARDING_VERSION` pinned to 1; PR #17 still open; nothing deployed. Records the three-way state (database ahead of both services, API ahead of frontend), the deploy order that is safe today, and the untracked-file classification: api clean, platform 1, frontend 27, **zero modified tracked files** — so the reported 40 were never 40 files of work. | masterpod (Strategy & Capital) |
| v1.44 | 2026-11-04 | **`BUILD-PLATFORM-026` v1.4 adds Part R.** Steps 3 and 4 are proven end to end and pushed on two open PRs. Records the deploy gate that now replaces them: every profile is at `onboarding_version` 1, so `onboarding_required` is true for all 18 learners, while the v1 wizard never stamps the version — shipping `r3` unchanged creates an unbreakable re-ask loop. **Ship with `CURRENT_ONBOARDING_VERSION = 1`; bump it with the v2 wizard.** Also records the 78→80 `consent_events` residue as permanent, not cleanable. | masterpod (Strategy & Capital) |
| v1.43 | 2026-11-04 | **`BUILD-PLATFORM-026` v1.2 adds Part Q — the handover.** Records what a second agent actually built before hitting its usage limit, the four gaps that leave parts of it dead (no programme list, no avatar or onboarding write path, version-blind `onboarding_required`), and the one live regression: the new CHECK will reject the next payment's activation because no writer sets `granted_by`. | masterpod (Strategy & Capital) |
| v1.42 | 2026-11-04 | **`BUILD-PLATFORM-026` applied and verified.** The ledger carries `20261104225141_platform_programme_identity_and_onboarding`; two programmes, the five tax-capture columns, `granted_by` backfilled 15 `grandfathered` with both constraints validated, 18 profiles stamped complete, the `avatars` bucket and its four policies. **Numbers unchanged: payments 7, consent 78, enrolments 16, profiles 20.** Packet v1.1 adds **Part L.1**, the object-by-object verification record. | masterpod (Strategy & Capital) |
| v1.41 | 2026-11-04 | Adds **`BUILD-PLATFORM-026`** — programme identity, money capture, enrolment provenance, re-runnable onboarding, preferences and billing, **backend only, eight steps, nothing design-related**. Records that the payment gate is missing in the API rather than in RLS, and that 13 of 18 onboarding profiles are already enterprise-flavoured with unqueryable free-text answers. | masterpod (Strategy & Capital) |
| v1.40 | 2026-11-04 | `BUILD-FE-025` **v1.1 — Part II: applied and deployed.** `r12` = `4bf13cd`, 3 files, +20/-7, args `ALL_OK`, **four routes 200 including `/programmes/fde`** — the acceptance this packet wrote for itself, and the inverse of `r11`'s 404. **`/auth` still overclaims `cited`** because it is inline copy rather than the component; ruled a fourth file **inside one combined rebuild**. Two acceptance items still need a signed-in session. | masterpod (Strategy & Capital) |
| v1.39 | 2026-11-04 | Adds **`BUILD-FE-025`** — `r12` as four edits in three components, with `cited` scoped to lessons that carry a link and one placeholder replaced by the real FDE card. Records that the module rollup already uses the strict denominator (Tier 1 = exactly `0.60` at 6/10) and that **the gate is reachable by the founder in four lessons**. | masterpod (Strategy & Capital) |
| v1.38 | 2026-11-04 | `BUILD-FE-023` **v1.1 — Part II: measured against the live dashboard.** Mastery is now computed (six rows at 1.0000). **`N-348` root-caused: the conflict-update preserves the old provenance label.** `A.2` fixed the module page while the dashboard still says "mastery". **The dashboard already has an FDE slot — three identical "announcing soon" cards — and `/programmes` is not linked from it.** `r12` is now four small edits. | masterpod (Strategy & Capital) |
| v1.37 | 2026-11-04 | `BUILD-COMMIT-022` **v1.2 — Part III: outcome.** `r11` is live from `902a904`, `docker-api-1` untouched, **`/programmes` 404 is the proof the catalogue was excluded**. **The packet's api premise was falsified** — `r2` already contained the provenance and mastery work and `/health` reports `9a715b9`, so the `legacy_unverified` row is a live defect, not staleness. **The founder's six-step test is also the decisive experiment**, because eight `in_progress` rows mean the next completion exercises the conflict-update arm. | masterpod (Strategy & Capital) |
| v1.36 | 2026-11-04 | Adds **`BUILD-OPS-024`** — the console runbook for SSH-down/site-up: what the two measurements eliminate, five checks, one field to change, the instance-lifecycle actions to avoid (**the box holds the only copies of the images**), and the deploy decision for when port 22 answers. | masterpod (Strategy & Capital) |
| v1.35 | 2026-11-04 | `BUILD-COMMIT-022` **v1.1 — Part II: amended deploy prompts.** Prompt 1 is complete (`a8a06df`) and the api needed no commit, so the remaining work is two prompts: **api deploy only**, and **frontend build pinned to commit `902a904`, not `HEAD`** — because `main` now carries `D-ADD` as well and an unqualified build would destroy the attribution the split exists to protect. Records the route-type ordering correction: build before typecheck. | masterpod (Strategy & Capital) |
| v1.34 | 2026-11-04 | Adds **`BUILD-FE-023`** — the `D-ADD` slice of the catalogue as eleven steps in new files only, with an explicit forbidden-file list and a diff check that fails if one appears. **Ships behind the same deploy gate as everything else; it commits and waits.** | masterpod (Strategy & Capital) |
| v1.33 | 2026-11-04 | `BUILD-CATALOGUE-021` **v1.3** — **Part D split.** `D-ADD` (new files only: static syllabus, `/programmes`, syllabus page, enrolment screen) may start now because it cannot regress the dashboard; `D-MONEY` (pricing, GST, coupons, bundle CTA, the `402` consumer) waits until `r11` is verified, because it edits the paths the paywall already uses. **Two unverified changes in one image make a failure unattributable.** | masterpod (Strategy & Capital) |
| v1.32 | 2026-11-04 | Adds **`BUILD-COMMIT-022`** — four paste-ready prompts, one repository at a time, to get the uncommitted work committed, the api deployed from `HEAD`, and the frontend rebuilt with four validated build arguments. **It runs no SQL and deploys no migration.** | masterpod (Strategy & Capital) |
| v1.31 | 2026-11-04 | `BUILD-CATALOGUE-021` **v1.2 — Part J: applied and verified.** Ledger `20261104141849 two_programmes_and_payments_sku`. **The March enum is retired, `fde` is admitted, `modules.programme` and `payments.sku` exist**, and a rolled-back smoke test proves `fde` inserts and `practitioner` does not. **The file is uncommitted and this session cannot push to `academy-platform` — production is ahead of the repository again.** | masterpod (Strategy & Capital) |
| v1.30 | 2026-11-04 | `BUILD-CATALOGUE-021` **v1.1** — four founder rulings recorded in Part A.0: two enrollments plus a third SKU on a new nullable `payments.sku`; legacy remapped to `ai_governance`; `AG50`/`AG20` deactivated (**`AG50` must not be deleted — a payment references it**); mastery recomputed from `assessment_draws`. **New Part I** measures the backfill: 30 of 37 rows recomputable, and **the only account that passes the 0.95 gate is a seed account that finished 25 lessons in 77 seconds**. | masterpod (Strategy & Capital) |
| v1.29 | 2026-11-04 | Adds **`BUILD-CATALOGUE-021`** — two programmes, three SKUs, and the retirement of the March enum. Records that programme is a free-text label constrained in three places, that the bundle is two enrolments rather than a third value, and that **the chain has two files numbered `0101`**, which is why this packet's migration is `0104`. | masterpod (Strategy & Capital) |
| v1.28 | 2026-11-03 | Adds **`BUILD-CONTENT-018`** — the 16-lesson gap is a missing markdown heading. `activity_content` is dead to the player; `lesson.content` is what parses. |
| v1.27 | 2026-11-03 | Adds **`BUILD-SCHEMA-017`** — `activity_submissions`, migration `0101`. Lane 1 of five; the first packet written against a measured repo rather than an assumption. |
| v1.26 | 2026-11-03 | Adds **`BUILD-MERGE-016`** — Phase A read-only merge-readiness audit. Corrects the framing of `BUILD-SALVAGE-015`: the work is committed-on-branches, not uncommitted-on-a-dying-machine. |
| v1.25 | 2026-11-03 | Adds **`BUILD-SALVAGE-015`** — the opencode closeout and the five-lane handover. Splits the relay from *one agent, five repos* to *five agents, one repo each*; the packet exists because a blind lane that starts from an un-pushed tree writes over work nobody can see. |
| v1.24 | 2026-11-02 | Adds **`AWS-Console-Runbook`** — the event deploy clicked by hand, for a founder new to AWS. Includes a "what NOT to create" table and a ten-check verification. |
| v1.23 | 2026-11-02 | Adds **`BUILD-AWS-013`** — the event deploy. `BUILD-AWS-010` → v1.8 with a supersede banner: `t4g.large` was $49 in the packet but is $32.70 in Mumbai, ALB dropped for Caddy, CI deferred. `R-8` fixed (it read `learn.quintt.co.in` versus itself). |
| v1.22 | 2026-10-30 | Adds **`BUILD-LOCAL-012`** — the whole product on one machine, written for the three-to-four-day pause. Deployment is suspended; this packet is what the wait is spent on. It also produces the seed data (`B7`) that every redesign has been judged without. Order becomes: `BUILD-LOCAL-012` → `BUILD-FE-011` → `BUILD-AWS-010` when Wix returns. |
| v1.21 | 2026-10-30 | Points at [[Delivery-Programme-Status-2026-10-30-v1.0]] for the readable board: Track A six of nine, Track B unstarted, four Founder-only blockers. `BUILD-FE-011` is the only packet executable today. |
| v1.20 | 2026-10-30 | `BUILD-AWS-010` v1.7. Provenance triage complete (49/7/5/0). **Track A is exhausted without Founder input** — domain decision, AWS credentials, Fly token, and `BEDROCK_MANTLE_API_KEY` provenance. R-17 names the last of those as the sharpest item in the programme: without it the migration succeeds and the tutor has no model. **Execution moves to `BUILD-FE-011`**, which needs no credentials and no domain. |
| v1.19 | 2026-10-30 | `BUILD-AWS-010` v1.6. Step 3h proven by building the frontend twice: no args bakes `undefined` and `localhost`; correct args bake real hosts — including the **Fly-era** API hostname. Two packet errors corrected from the file rather than the grep (`[build.args]` contents, bundle path). **R-8 escalated to a build blocker** because `VITE_API_URL` is inlined at build. New Step 3j handles the 22 `BLOCKED` parameters — including the seven that should be refused rather than sourced. |
| v1.18 | 2026-10-30 | `BUILD-AWS-010` v1.5. Step 3g executed: **56 parameters, no `[env]` blocks in any `fly.toml`, 15 of unknown provenance** — R-14 escalated to critical, and `fly secrets list` is confirmed to close *what exists* but never *what it is*. Step 3h fixes two silent defects: frontend `VITE_*` never passed at build (an image that deploys and reaches nothing), and `GIT_SHA` never passed (a `/health` that reports `unknown`). Step 3i decides the api pipeline question in favour of hand-building over admin-merging a failed check. |
| v1.17 | 2026-10-30 | `BUILD-AWS-010` v1.4 — Step 3-prep complete (four OIDC workflows, no PAT), and a new **Step 3g** that does the highest-risk remaining work while credentials are outstanding: the environment matrix. R-14 records the gap it cannot close without `fly secrets list`. |
| v1.16 | 2026-10-30 | `BUILD-AWS-010` v1.3. Step 3 stopped on missing AWS credentials (R-12) and on the discovery that **services live under `quintt-ai`** (R-13). Adds a **Step 0 preflight** to every packet from here: a single command that reports missing tooling before a step can mistake absence for success. Also retires the `|| echo "exists"` idiom — a guard that cannot fail is not a guard. |
| v1.15 | 2026-10-30 | `BUILD-AWS-010` Steps 1–2 complete. v1.2 records what the executor found that the packet had wrong: embeddings is **Ollama on 11434** and sits on the tutor request path; the api and tutor listen on **3000/3001**, not 8000/8001; and **litellm builds from `academy-infra/deploy/litellm/`**, not from a repository that does not exist. The ALB step now routes to the frontend by default rather than to the API. |
| v1.14 | 2026-10-30 | `BUILD-AWS-010` Step 1 executed; results recorded in [[BUILD-AWS-010-Step1-Results-2026-10-30-v1.0]] and the packet revised to v1.1. Records the one process failure worth carrying forward: a census command using a naked `ls glob*` returns *nothing* under both zsh (aborts) and bash (literal), so an empty result looked like an answer. Third occurrence of an untested harness this session. |
| v1.13 | 2026-10-30 | Records the **naming adjacency** with the vertical's build guides: `BUILD-FE-001` in `03_Verticals/` and `BUILD-FE-011` here are one digit apart and both prefixed `BUILD-FE`. Rule: a build guide describes how a repository is built and lives in the vertical; a packet describes work to execute now and lives only in this index. See [[Vertical-Core-Docs-Linkage-Registry-v1.0]] §3.5. |
| v1.12 | 2026-10-30 | Adds `BUILD-AWS-010` (nine steps, `academy-infra`, Fly to AWS lift-and-shift) and `BUILD-FE-011` (seven steps, `academy-frontend`, palette plus defects D-1 to D-6). Records why `BUILD-AWS-010` runs first — it is the only work with an external clock — and why `B7` seed data is not folded into the FE packet. |
| v1.11 | 2026-10-30 | Reconciliation is closed; the programme plan supersedes it. Points at the delivery roadmap (AWS migration + AI Governance experience), the hosting ADR, and the experience plan. Packets remain the execution layer for those tracks. | masterpod (Strategy & Capital) |
