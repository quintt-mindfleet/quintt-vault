---
title: "Academy Institutional Model"
type: framework
status: living
version: v1.0
last_updated: 2026-10-14
owner: Anand Ganesan
classification: Internal
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[academy-platform-engineering-handoff]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/academy-institutional-model-v1.md
tags: [framework, academy-platform, institutional-model]
persona_routing:
  - ctopod
  - masterpod
  - pmopod


# Academy Institutional Model

## 1. Decision: Model A

Institutions are organisations inside the one tenant (D1 reconfirmed 14 Oct 2026 by AG). Assumption: no buyer needs separate tenant or hosting for 12-18 months; review April 2027 or on a written buyer requirement. Flip trigger: a tender or contract that requires a separate tenant or hosting. To keep it cheap, new institutional tables are keyed by org_id and retain tenant_id.

## 2. Vocabulary

- super administrator = platform admin
- institution = organisation
- institution admin = org_admin (named individuals, minimum two per org, no shared mailboxes)
- sub-tenant = member
- building master key = platform admin
- sub-master key = org_admin scope

A room is created at claim time; the tag is the isolation.

## 3. Roles

- platform admin
- org_admin (roster, reports, revoke; does not see tutor conversations)
- staff (reports, takes the course, programme access by grant)
- student (programme only)
- org assessor (new, see 7)

## 4. Seats

Consumed at claim; cap = learners claimed; a roster larger than the cap is allowed but only cap learners can claim; revoke frees a seat; staff with `is_learner` use a seat; guard = `org_member_seat_guard`.

## 5. Payment

Razorpay is B2C only. Organisations pay by invoice outside the platform (D5); members get a sponsored entitlement and never see checkout; a B2C learner later sponsored keeps the enrolment (O3).

## 6. Isolation controls

- org reads only through SECURITY DEFINER functions (D8)
- every org route checks org membership in code and ships with a negative cross-org test (22 service-role escalation sites bypass RLS, B-37)
- per-org export and exit purge (C-14)
- `metabase_ro` retired (B-34)
- audit rows for roster commit, revoke and report access
- contract wording on isolation is Strategy's

## 7. Assessors

College staff assess their own college's learners. Controls: assignment only within the same org; never the assessor's own enrolment; certification by Quintuple (FDP); viva record keeps rubric scores and assessor id; Quintuple can revoke an assessor and reopen vivas; Quintuple moderation sample (starting assumption 10%, policy number is Strategy and AG). Policy items go to Strategy as a PROPOSAL.

## 8. Rubrics (decision 7)

UNIQUE (tenant_id, title); capstone gate selects by title; 0088 may then apply through the reconciled path. Verify the gate code at `AssessmentRepository.ts` lines 369-374 first.

## 9. Programmes

Design only. Entitlements keyed by (user, programme, source); an org-level programme grant; role-to-programme rule (staff: programme and FDP; student: programme). One programme enabled, no multi-programme UI.

## 10. Capacity assumptions (labelled)

5,000-learner college: email at about 80/day is about 62 days; viva about 1,667 assessor-hours spread over the college's own assessors; database on a free tier with unproven restore. Gates before the first institutional roster: B-25 merge, B-27 ledger reconcile, F-03 restore proven, B-34 closed, C-12 done, email upgrade and staged sending (C-15) before any roster above about 100.

## 11. Sequence

Gates, then C-02, C-03 (with name capture, B-28) and C-04 hosted-verified, then C-05 and C-06 console, then hardening, then TNSDC configuration (flat org or group of colleges per TNSDC's requirement).

## 12. Not yet known

Where the `metabase_ro` password is; TNSDC SSO or Naan Mudhalvan ID needs; whether FDP content exists; moderation policy.

## 13. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-14 | Birth. | Founder (Anand Ganesan) |
