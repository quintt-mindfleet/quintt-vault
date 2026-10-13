---
title: "Session ENG-CTOPOD-04 — Engineering (ctopod), Academy platform hosted end to end"
type: session-summary
session_id: ENG-CTOPOD-04
project: Engineering (ctopod)
status: closed
version: v1.0
last_updated: 2026-10-13
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[academy-platform-engineering-handoff]]"
tags: [session-summary, academy-platform, engineering]
---

# Session ENG-CTOPOD-04 — Engineering (ctopod), Academy platform hosted end to end

Date: 2026-10-13. Resume with: **resume ENG-CTOPOD-04**.

## 1. Outcome

The whole AI Governance programme (Tier 1 and Tier 2, 25 lessons) was proven end to end on production for one demo learner: server-verified lessons, capstone, viva, certificate issued on viva pass, PDF download, public verification. The hosted run exposed six latent defects; all were fixed and deployed. The fixes live on unmerged branches. Target: TNSDC demo Thu 15 Oct 2026. The tracker was amended to v1.4 (135 tasks) and a binding DIGEST rule was added to the hand-off.

## 2. State at close

| Item | State |
|---|---|
| Production api | v15, image `deployment-01M4V0DRRYJ6XZP21SM5ER1CV7`; rollback target v14 |
| Production frontend | v18, image `deployment-01M4V2M1EDBTDAN28X3NAQXQT8`; rollback v17, image `deployment-01M4V1RZJP4SMC98YDVBGVPQF2` |
| Supabase | project dqveqtiypwbgvwromfhd (production, no staging); migration ledger ends at 0061 (0062-0098 not recorded; unrecorded is not proof of unapplied); rubric count 1 in the programme tenant |
| academy-api | branch fix/certificate-name-and-title at 3221a12, pushed, draft PR #7; main lacks the fixes |
| academy-frontend | branch fix/certificate-name-and-title at 531a645, pushed, draft PR #10; main lacks the fixes |
| academy-platform | main at 1d10c56 (fast-forward from 6a482ec, 29 commits), CI success run 38435404732; items branch feat/items-tier1-reconcile at 3ac1053, draft PR #12 |
| platform-deploy workflow | id 362226081 disabled manually on 13 Oct; re-enable only after the ledger is reconciled: `gh workflow enable 362226081 -R quintt-ai/academy-platform` as quintt-ai |
| Vault | tracker v1.4, hand-off v1.3 pushed at 4a36d90; this recap follows |
| Demo data | learner and assessor (@quintt-demo.test) in tenant 33333333-3333-4333-8333-333333333333; certificate verify code 5042213BF63E; credentials only in AG's local file (permissions 0600) |
| Tracker | 135 tasks: DONE 21, IN PROGRESS 11, REVIEW 2, OPEN 16, NOT STARTED 72, DEFERRED 4, DECIDED 5, LOCAL 1, WAITING 3 |

## 3. Delivered

| Repo | Commits |
|---|---|
| academy-api | ac8a0e9 holder name and programme title; e9d8c7d capstone gate via modules; 5e81956 viva-pass artifact step as service_role; 1ebdb1f bucket prefix not doubled on re-sign; 3221a12 signed link route and sign error body |
| academy-frontend | f838ffd, 806db59 verify page content and empty state; 943ba59 verify route and no-shell path; 531a645 optional token for the public endpoint |
| academy-platform | main fast-forward to 1d10c56: Tier 1 and Tier 2 rebuild batches, item loaders 0080-0098 (migrations committed; application to production unverified, see tracker B-27) |
| vault | 1df14b8 tracker v1.4; 4a36d90 hand-off v1.3 with the DIGEST rule |

## 4. Decisions (durable; [promote] = candidate for memory)

1. Certificate is issued on viva pass; CERT_AUTO_ISSUE stays off (Decision B, AG). [promote]
2. S14 is a self-paced capstone-scoping lesson; S15 is a defence-protocol lesson through the existing viva request flow (AG).
3. A demo assessor and learner are approved in the programme tenant; no deletion before the rehearsal is final.
4. DIGEST rule: every packet ends with a DIGEST of at most 15 lines; AG pastes only the DIGEST, the full transcript only on an ABORT. Binding in hand-off section 9. [promote]
5. Academy repos live under quintt-ai; the vault lives under quintt-mindfleet. Packets switch gh account, act, and restore the previous one. [promote]
6. No api or frontend deploy from main until PRs #7 and #10 merge. Nobody applies migration 0088. The platform-deploy workflow stays disabled. [promote]
7. PRs stay draft; no merge before the demo.
8. Canon: a grep of 01_Canonical found no pass-mark, OWASP, viva or rubric text, so no Strategy PROPOSAL is needed; the certificate rule is a Decision-Log entry (tracker J-04).
9. Deploys use `fly deploy --local-only`; every fly call redirects stdin (`</dev/null`).

## 5. Defects found by the hosted run and fixed

| Defect | Fix |
|---|---|
| Capstone gate read lessons.tenant_id (column does not exist) | Count through modules (e9d8c7d) |
| Assessor could not read the certificate at viva time (RLS) | service_role escalation, restored in finally (5e81956) |
| Bucket prefix doubled when re-signing a stored artifact | Strip the prefix (1ebdb1f) |
| Enrollment route returned the raw storage URI | Returns a signed link (3221a12) |
| /certificate/verify rendered inside the app shell | Outlet wrapper and no-shell path (943ba59) |
| Signed-out API client threw before the public verify call | Token optional (531a645) |

Lesson: a route returning 200 proved nothing; only browser-level rendering caught the last two.

## 6. Open items

Before the demo (Wed 14 Oct):
- H-11 rehearsal runbook and demo accounts ready.
- B-28 learner name must be on the profile before the viva is recorded; real-signup capture of first_name, last_name and tenant_id is unverified.
- D-16 learner Certificates page shows a real certificate; E-11 S01 and S04 code blocks and wide tables on desktop and phone.
- AG: answer open decision 6 (did the construction audit of the 150 Tier 1 items complete; what review covers the 225 Tier 2 items). AG: check the EU AI Act high-risk date (December 2027) on EUR-Lex and the DPDPA May 2027 date.

After the demo:
- B-25 merge PRs #7 and #10 (and #12 after B-31).
- B-27 reconcile the ledger with effects, then re-enable the workflow with a rubric-count pre-flight; B-26 decide the rubric model (open decision 7) before 0088 can ever be applied.
- B-29 exercise provision-access and assign-assessor; B-30 clean up demo data; D-14 the 429 cooldown and daily-cap paths.
- Sponsor layer C-02 to C-06; backups (R1); Decision-Log entries (J-04); hand-off refresh.

## 7. Rules for the next window

- Executors end with a DIGEST; read the tracker by row ID, not whole; read the vault by bounded excerpt.
- Never rerun the full E2E script after a failure (it creates accounts); use the resume and check scripts.
- A tick needs hosted or rendered evidence.
- Never print or paste credentials.

## 8. Resume

Read this file, then tracker rows B-22 to B-31, D-14, D-16, E-11, H-11, open decisions 6 and 7, and risks R14 to R16. Output done-versus-plan in 12 lines or fewer, then the next action.
