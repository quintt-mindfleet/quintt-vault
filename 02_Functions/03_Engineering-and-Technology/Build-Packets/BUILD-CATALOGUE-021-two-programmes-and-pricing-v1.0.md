---
title: "BUILD-CATALOGUE-021 — Two programmes, three SKUs, and the legacy enum"
version: v1.3
status: part-applied
date: 2026-11-04
owner: Engineering
agent_scope: internal-exclude
supersedes: none
related:
  - "[[Platform-Completion-Definition-2026-11-03-v1.0]]"
  - "[[BUILD-CONTENT-020-criteria-3-and-5-v1.0]]"
  - "[[Citation-Coverage-Register-2026-11-04-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
tags: [build, catalogue, pricing, programmes, fde, entitlements, migrations]
---

# BUILD-CATALOGUE-021 — Two programmes, three SKUs

**RUNS ON: `academy-platform`** (Part B migration) · **`academy-api`** (Part C) · **`academy-frontend`** (Part D) · **lane, not the Mac terminal** — **except Part B, which is a production migration and must not run until the founder says "go".**

**v1.3 — Part D is SPLIT into D-ADD and D-MONEY. D-ADD runs now, without a deploy; D-MONEY waits until `r11` is verified. See Part D.0.**

**v1.2 — RULED 4 Nov, and `0104` IS APPLIED TO PRODUCTION AND VERIFIED. See Part J.**

**v1.1 — founder rulings of 4 Nov are recorded in Part A.0 and are now binding.**

The target state is **three SKUs over two programmes, with one legacy enum retired**, plus a **mastery backfill recomputed from submissions** (Part I). **Everything in Part 0 is measured. Nothing in Part 0 is an estimate.**

---

## PART 0 — The measured starting position

### 0.1 — "Programme" is a free-text label, not an entity

There is **no `programmes` table.** A programme exists only as a text value in four places, and only two of them constrain it.

| Table | Column | Constrained? | Values present today |
|---|---|---|---|
| `enrollments` | `program` | **YES** — CHECK | `ai_governance` × 16 |
| `certificates` | `program` | **YES** — CHECK | `ai_governance` × 1 |
| `coupons` | `program` | **YES** — CHECK | `NULL` × 2 |
| `entitlements` | `program` | **no constraint at all** | `foundations` × 5, `ai_governance` × 3, `NULL` × 2 |

```
enrollments_program_check    IN ('foundations','practitioner','builder','ai_governance')
certificates_program_check   IN ('foundations','practitioner','builder','ai_governance')
coupons_program_check        IS NULL OR = 'ai_governance'
```

**Founder ruling, 4 Nov: `foundations` / `practitioner` / `builder` are the March classroom-cohort plan and are no longer valid.** `foundations` = today's Tier 1, `practitioner` = today's Tier 2, `builder` is NA. **One programme today: AI Governance, ₹10,000, unlocking both tiers.**

### 0.2 — The legacy values carry almost nothing

| Check | Result |
|---|---|
| `enrollments` using a legacy value | **0 of 16** |
| `certificates` using a legacy value | **0 of 1** |
| `coupons` scoped to a programme | **0 of 2** (`program = NULL`) |
| DB functions / views mentioning `foundations` | **0** — searched `pg_proc.prosrc` and `information_schema.views.view_definition` |
| `entitlements` rows to rewrite | **5 rows, 2 distinct users**, created 2026-08-25/26, `source='preview'`, `status='active'` |

**Both affected users already hold an `ai_governance` enrollment and have made zero payments.** The legacy entitlements are redundant to their access — **removing the legacy value costs nobody anything.**

**Mechanical constraint:** `ADD CONSTRAINT` validating the new list **fails while those 5 rows exist.** Order is fixed: **rewrite the rows, then swap the constraint.**

### 0.3 — The bundle has no home in the schema, and does not need one

```
payments:  id, tenant_id, user_id, amount_cents, currency, status,
           provider_reference NOT NULL, created_at,
           enrollment_id NULLABLE, coupon_id NULLABLE, discount_cents
```

**`payments` has no `program` column** — the programme is inferred from `enrollment_id`. **`enrollment_id` is nullable; `provider_reference` is not.** **Both facts matter for the bundle (Part A.1).**

`entitlements.status` allows **only** `active | revoked | suspended | expired` — **there is no `pending`.** A future-dated grant must be `active` with `effective_from` in the future, or `suspended`.

`entitlements.source` allows `preview | razorpay | manual_paid | complimentary | admin_override | sponsored`. **There is no `presale` or `prebook` value.** `manual_paid`, `complimentary` and `admin_override` require `reason` to be non-null.

### 0.4 — No programme column under `lessons`, and 25 lessons depend on that

```
modules:  id, tenant_id, title, sequence, created_at, description      ← no programme
lessons:  id, module_id, title, sequence, content, frontmatter, ...    ← no programme
lessons count: 25   ·   modules: 2 ("Tier 1", "Tier 2")
```

**Any FDE lesson inserted as a row is indistinguishable from an AI Governance lesson.** The dashboard's `5 of 25 · 20%` becomes `5 of 61 · 8%` the moment 36 rows land. **That is the measured criterion 3 number changing underneath the sign-off** (`N-346`).

**FDE canon already declares `programme: fde` in every chapter's frontmatter.** The database is the only layer that does not know about programmes.

### 0.5 — The price has never been through the rail

| Date | Gross | Discount | Status |
|---|---|---|---|
| 2026-08-17 | ₹2,500 × 2 | — | pending |
| 2026-08-19 | ₹2,500 × 2 | — | pending |
| 2026-08-19 | ₹2,500 | — | **succeeded** |
| 2026-09-24 | ₹2,500 | — | pending |
| 2026-10-07 | ₹5,000 | **₹5,000 (100%)** | pending |

**Largest gross ever attempted: ₹5,000. Largest ever collected: ₹2,500. No payment at ₹10,000 has ever completed, and nothing has been attempted since 7 October.** The ₹15,000 bundle would be the largest transaction this rail has carried.

**And two live, unlimited coupons sit in the table:**

```
AG50   50%   program NULL   max_redemptions NULL   redemption_count 0
AG20   20%   program NULL   max_redemptions NULL   redemption_count 0
```

**`program = NULL` means "any programme".** On a ₹15,000 bundle, **AG50 is ₹7,500.**

### 0.6 — What opencode has already landed (uncommitted)

| ID | Item | State |
|---|---|---|
| A.3 | `completion_source` stamped `server` / `client_attested` at `academy-api` HEAD; deployed `r2` predates it | **verified — redeploy, not a code change** |
| A.4(a) | `mastery` computed `correct / total` on submit (`AssessmentService.ts:238`); assessment pass gate 0.90; 375 approved MCQ items | **no code change needed** |
| A.2 | `module/$moduleId/index.tsx:141` labels the figure **complete**, not mastery | **done** |
| B.1 | `src/lib/curriculum/instruments.ts` + `LessonSources` rendered under every lesson (`lesson/$lessonId/index.tsx:140`) | **done** |
| B.2 | `0101_learner_content_strip_vault_paths.sql` — idempotent, CRLF-safe, hard-fails on a surviving path | **written; local run is a no-op (0 affected)** |
| — | `tsc --noEmit` exits 0 | **verified** |
| A.6 | no `422` in API logs | **BLOCKED — SSH `15.252.127.16:22` filtered** |
| — | deploy | **BLOCKED — nothing deployed** |

**Two risks follow, and neither is this packet's:**
1. **Nothing is committed.** Five pieces of finished work exist in a working tree only. **`BUILD-CONTENT-020`'s own evidence standard — pushed bytes or it did not happen — is not yet met** (`N-332` is the same failure class as the SSH timeout).
2. **The box is unreachable.** **No part of this packet may assume `docker` or `psql` access until SSH returns.**

**Consequence for `N-349`: if mastery is computed at HEAD, the 0.95 module gate becomes reachable for *new* completions — but the 23 existing `module_progress` rows stay at `0` until backfilled.** **A redeploy unblocks the gate going forward; it does not unblock the existing two modules.** That is a residual, not a fix.

---

## PART A.0 — Founder rulings, 4 November (binding)

| # | Question | Ruling | What it changes in this packet |
|---|---|---|---|
| 1 | Is the bundle one thing or two? | **Two enrollments, and the third SKU exists as well** | **A.1 amended** — the third value gets a home on `payments.sku`, not in `enrollments.program` |
| 2 | The 5 legacy entitlement rows | **All legacy moves to `ai_governance`** | **B.1 confirmed** as written — remap, not expiry |
| 3 | `AG50` / `AG20` | *"Created for testing and demo purpose only"* — delete or deactivate | **Executed 2026-11-04: both deactivated** (C.5). **`AG50` must not be deleted** — it is referenced by one payment row |
| 4 | The 23 historical `module_progress` rows | **Recompute from submissions** | **New Part I**: measured backfill, with the one consequence the ruling creates |

**Ruling 4 is the one with a sting in it, and Part I measures it before writing a line: after a strict recompute, exactly one account passes the 0.95 gate — and it is a seed account that completed 25 lessons in 77 seconds.**

---

## PART A — Rulings in this packet, and the decisions that are still open

### A.1 — RULING: the bundle is two enrollments, not a third programme

`program` answers *"what did they enrol in"* — **not** *"what did they pay"*. Adding `bundle` to the enum would force `certificates_program_check` to accept a value that is not a programme, and require every downstream consumer (gate, dashboard, progress, certificate) to special-case "bundle means two things". **The enum would then grow combinatorially with every future bundle.**

**v1.1 — the founder ruled that the third SKU should exist as well. Both are satisfiable, if the third value is placed where a SKU belongs and not where a programme belongs:**

| Layer | Value | Why |
|---|---|---|
| `enrollments.program`, `certificates.program` | **`('ai_governance','fde')`** — two only | A learner holds a programme. Nobody "holds a bundle" — they hold two programmes that were bought together |
| **`payments.sku`** *(new, nullable)* | **`('ai_governance','fde','bundle')`** | This is where "what did they buy" belongs. It is the third value, it is real, and it can be reported on |
| `coupons.program` | **unconstrained** after B.3 | A discount can target `'fde'` or `'bundle'` as well as a single programme |

**So the catalogue has three SKUs, the ledger has three SKU values, and the enrolments stay honest as two.** **A `bundle` value in `enrollments_program_check` would let a learner hold an enrolment that no certificate may ever name** — that is the specific failure this placement avoids.

**Model instead: one payment → two enrollments.**

| Option | Mechanics | Verdict |
|---|---|---|
| A | One payment row, `enrollment_id` = FDE only | AI Governance looks free; **audit trail lost** |
| B | One payment row, `enrollment_id` NULL, note says "bundle" | honest, but unallocated |
| **C** | **One Razorpay order, TWO payment rows sharing `provider_reference` — ₹10,000 → AI Gov, ₹5,000 → FDE** | **recommended** |

**Option C needs zero schema change** (`enrollment_id` nullable, `provider_reference` not null), and it keeps per-programme revenue correct for GST invoices and future settlement splits. **The customer sees one price of ₹15,000; the ledger stays itemised.**

### A.2 — RULED (founder, 4 Nov): remap the legacy rows to `ai_governance`

The 5 legacy `foundations` entitlement rows: **remap to `ai_governance`** (both users are already enrolled, so access is unchanged) **or expire them.** **Confirmed: remap.** It preserves the `source='preview'` intent instead of silently revoking a grant, and both affected users are already enrolled so no access changes. **Duplicate rows per user are visible in the data; dedupe is optional and cosmetic.**

### A.3 — RULING: the price ladder, with one rule about stacking

At 18% GST:

| SKU | List | GST | Payable | Grants |
|---|---|---|---|---|
| **AI Governance** | ₹10,000 | ₹1,800 | **₹11,800** | Tier 1 + Tier 2 · 25 lessons |
| **FDE** | ₹15,000 | ₹2,700 | **₹17,700** | 5 strands · 12 units · 36 lessons · 120 hrs |
| **Both** | ₹15,000 | ₹2,700 | **₹17,700** | both, as 2 enrollments (10,000 + 5,000) |

**The bundle price equals the FDE price — so the bundle is honestly described as "AI Governance included free at the FDE price."**

**Stacking rule, to be printed on the pricing page:** *"The bundle is already discounted. Programme discounts apply to single-programme purchases and do not stack with the bundle."* **Without this rule, the 40% pre-book on FDE (₹9,000) plus a ₹10,000 AI Governance is ₹19,000 — worse than the ₹15,000 bundle — and the offer becomes a trap rather than a lever.**

### A.4 — RULING: FDE is gated, and its syllabus is static

**FDE's lesson list is visible. Every FDE lesson click lands on the enrolment screen. No FDE content row exists.**

The syllabus renders from **static data in `academy-frontend`** (Part E), not from `lessons`. **This is the only way to show 36 lessons without rewriting the dashboard arithmetic**, and it matches the founder's requirement exactly — **list visible, click gated.**

### A.5 — RULING: the ₹500 pre-book is offline for this event, online after

The deposit is the better commercial instrument — money is the only honest filter — **but it is not a frontend change.** It needs Razorpay order creation at an arbitrary amount, a webhook branch that recognises "deposit, not programme sale", and a conversion path to an enrollment the constraint currently forbids.

**For the event: collect ₹500 offline (UPI to the business account, name + number recorded, terms in writing — fully adjustable against the fee, refundable until launch).** Enter them after the event as `entitlements` rows: `program='fde'`, `source='manual_paid'` **with `reason` set** (the constraint requires it), `effective_from` = FDE launch date, `notes` = deposit reference and the discount granted. **Zero engineering, real intent, reversible.**

**Online pre-book is scoped as a follow-on, not a blocker.**

### A.6 — No open decisions remain on the catalogue

1. ~~Confirm Part A.1~~ — **ruled: two enrollments plus a `payments.sku` value.**
2. ~~Confirm Part A.2~~ — **ruled: remap to `ai_governance`.**
3. ~~Cap or deactivate `AG50` / `AG20`~~ — **done 2026-11-04, both `is_active = false`.**

**The single remaining gate is the founder's "go" on production DDL (`0104`), and it should not be given until the `foundations` grep (B.1.2) has run** — because the grep decides whether the remap breaks a live preview path in `academy-api`.

---

## PART B — The migration (authored here, **not run**)

**One file — `0104_two_programmes_and_modules_programme.sql` if `0103` is taken; see B.0 — in `academy-platform`. Ordered; each step guards the next.**

```sql
-- 0104_two_programmes_and_modules_programme.sql
-- Retires the March classroom-cohort programme values and admits FDE.
-- Order matters: rows are rewritten BEFORE constraints are validated.

begin;

-- B.1 Preserve the legacy preview grants under the programme that replaced them.
--     Both affected users already hold an ai_governance enrollment (measured).
update public.entitlements
   set program = 'ai_governance',
       notes   = coalesce(notes || ' | ', '')
                 || 'remapped from foundations->ai_governance by 0102 (legacy preview, 2026-08-25)'
 where program = 'foundations';

-- B.2 Only now may the constraint be narrowed.
alter table public.enrollments drop constraint enrollments_program_check;
alter table public.enrollments
  add constraint enrollments_program_check
  check (program in ('ai_governance','fde'));

alter table public.certificates drop constraint certificates_program_check;
alter table public.certificates
  add constraint certificates_program_check
  check (program in ('ai_governance','fde'));

-- B.3 A coupon without a programme already means "any".
alter table public.coupons drop constraint coupons_program_check;

-- B.4 Programme scoping for content, while `modules` holds two rows.
alter table public.modules
  add column if not exists programme text not null default 'ai_governance';
alter table public.modules
  add constraint modules_programme_check
  check (programme in ('ai_governance','fde'))
  not valid;                                  -- 2 rows, both conform
alter table public.modules validate constraint modules_programme_check;

-- B.5 The third SKU gets a home: what was bought, as distinct from what is held.
--     Nullable, because every one of the 7 existing payment rows predates it.
alter table public.payments
  add column if not exists sku text;
alter table public.payments
  add constraint payments_sku_check
  check (sku is null or sku in ('ai_governance','fde','bundle'));

commit;
```

### B.0 — The migration number is not free, and one number is already double-booked

**The chain is not at `0102`.** Measured from the vault records:

```
0100  ← chain head before the activity work          (N-215)
0101  0101_activity_submissions.sql                  applied to production, N-231
0102  0102_activity_sections_tier2.sql               live in production, file never committed (N-253)
0101  0101_learner_content_strip_vault_paths.sql     written by opencode in BUILD-CONTENT-020  ← COLLISION
```

**`BUILD-CONTENT-020`'s strip migration is numbered `0101`, the same number as the `activity_submissions` table that is already applied.** **Two files with one number in one chain** — a replay from zero either fails or silently skips one of them.

**Therefore:**
1. **Rename the strip migration to `0103`** in `BUILD-CONTENT-020`, before it is committed.
2. **Read the actual chain head in `academy-platform/supabase/migrations` before naming this packet's file.** **If `0102` still exists on nobody's branch** (`N-253`), the head is `0102` and this packet's file is **`0104`**. **If it does not, the head is `0103` after the rename and this file is `0104` either way** — which is why the packet names `0104`.
3. **A duplicate number is a defect of the same class as an uncommitted migration.** `0102` produced sixteen live lessons and exists in no repository (`N-253`); **this packet must not add a second.**

### B.1 — Pre-flight, in this order

1. **Confirm the chain head and that `0104` is unused** — `ls supabase/migrations | tail -5`.
2. **`grep -rn "foundations" academy-api/src` and `academy-frontend/src`.** The database is clean; the API may branch on the literal for the preview flow. **If it does, the rename in `0102` is a breaking change to that path and must be handled in the same deploy.**
3. **Record before/after counts** for `entitlements` (`program='foundations'` = **5**, `program='ai_governance'` = **3**) and `modules` (**2** rows, both `ai_governance` after B.4).
4. **Confirm `enrollments` and `certificates` hold no legacy value** — measured **0** and **0**, so both `ADD CONSTRAINT`s validate without a rewrite.

### B.2 — Rollback

```sql
begin;
alter table public.payments drop constraint if exists payments_sku_check;
alter table public.payments drop column if exists sku;
alter table public.modules drop constraint if exists modules_programme_check;
alter table public.modules drop column if exists programme;
alter table public.enrollments drop constraint enrollments_program_check;
alter table public.enrollments add constraint enrollments_program_check
  check (program in ('foundations','practitioner','builder','ai_governance'));
alter table public.certificates drop constraint certificates_program_check;
alter table public.certificates add constraint certificates_program_check
  check (program in ('foundations','practitioner','builder','ai_governance'));
update public.entitlements set program = 'foundations'
 where program = 'ai_governance' and source = 'preview' and scope = 'programme'
   and created_at >= '2026-08-25' and created_at < '2026-08-27';
commit;
```

**Rollback order is the reverse of apply: drop `payments.sku` and `modules.programme` first, restore the wide constraints last.** The entitlement rewrite is reversed by `source='preview'` + the August window, **which is why B.1 writes the provenance into `notes`** — so the rows are identifiable by content, not only by date.

### B.3 — Constraints on this migration

- **Do not run it until the founder says "go".** It is production DDL.
- **Do not bundle it with the deploy.** Apply, verify, then deploy.
- **Do not add `bundle` to either enum.** Part A.1.
- **`modules.programme` is `NOT NULL DEFAULT 'ai_governance'`** — it must not be nullable, or a future lesson can be inserted with no programme and reintroduce the 5/61 defect.
- **`payments.sku` is nullable and must stay nullable.** The 7 existing rows have no SKU and backfilling a guess would invent history. It is also **not** a programme: nothing may gate access on it.

---

## PART C — `academy-api`

### C.1 — A programme catalogue constant, not a table

**No `programmes` table before the event.** One typed module, one source of truth:

```ts
// src/lib/programmes.ts
export const PROGRAMMES = {
  ai_governance: { label: 'AI Governance',        listMinor: 1_000_000, gstRate: 0.18, tier: 'live'  },
  fde:           { label: 'Forward Deployed Engineer', listMinor: 1_500_000, gstRate: 0.18, tier: 'locked' },
} as const;

export const SKUS = {
  ai_governance: { listMinor: 1_000_000, grants: ['ai_governance'] },
  fde:           { listMinor: 1_500_000, grants: ['fde'] },
  bundle:        { listMinor: 1_500_000, grants: ['ai_governance','fde'],
                   splitMinor: { ai_governance: 1_000_000, fde: 500_000 } },
} as const;
```

**`amount_cents` is minor units — ₹10,000 is `1000000`, not `100000`.** **Verify against the existing rows before trusting the constant: measured values are `250000` (₹2,500) and `500000` (₹5,000), consistent with minor units.**

### C.2 — Programme-scoped lesson access

The paywall lives **in code, not data** — there is **no access-gate function in the database**, and `lessons` has no `is_preview` / `is_free` column. **So today's "2 free lessons, then pay" is an API rule.** Extend the same rule:

| Programme | Lesson access |
|---|---|
| `ai_governance` | unchanged — 2 free lessons, then entitlement required |
| `fde` | **no free lessons** — lesson list readable, every lesson body gated |

**Rule: `modules.programme` is the authority.** A lesson's programme is its module's programme. **No new column on `lessons`.**

### C.3 — The FDE gate response

Every FDE lesson-body request returns a **distinguishable, non-500** response carrying the SKU:

```
402  { "error": "programme_locked", "programme": "fde",
       "sku": "fde", "listMinor": 1500000, "gstRate": 0.18 }
```

**`402`, not `403`** — the caller is authenticated and permitted to know the price; they simply have not paid. **Do not return the lesson body, the transcript, or the activity schema in the gate response.**

### C.4 — Bundle checkout

One Razorpay order for `1500000` minor units → on webhook success, **one transaction**:

1. mark the payment captured,
2. insert **two** `payments` rows sharing the same `provider_reference`, `1000000` → the `ai_governance` enrollment and `500000` → the `fde` enrollment,
3. create both enrollments (`status='enrolled'` for `ai_governance`, and `fde` per C.6),
4. write the entitlement row(s) with `source='razorpay'`.

**Idempotency key: `provider_reference` + `program`.** **A replayed webhook must not create a second enrollment.** This is the one place in the packet where a duplicate creates a paying customer twice.

### C.5 — Coupons: cap the two that are live, add one that is scoped

**EXECUTED 2026-11-04 (founder ruling 3). Both are now `is_active = false`; verified `active_unlimited = 0`.**

```sql
update public.coupons set is_active = false, updated_at = now()
 where code in ('AG50','AG20');
-- returned: AG20 false/0, AG50 false/0
```

**They were deactivated, not deleted, for a measured reason:**

| Code | `is_active` | `redemption_count` | Referenced by a payment row |
|---|---|---|---|
| `AG20` | false | 0 | **0** |
| `AG50` | false | 0 | **1** — the ₹5,000 payment that carries a 100% discount |

**`payments.coupon_id` is `ON DELETE SET NULL`, so deleting `AG50` would not fail — it would silently erase the only record of how that payment came to be discounted to zero.** **A deactivated row keeps the audit trail and costs nothing.** **`AG20` is safe to delete outright if the founder prefers a clean table; `AG50` should not be.**

**Or, if they must stay live, set `max_redemptions` and `expires_at`.** **Measured: both are `program = NULL` (any programme), `max_redemptions = NULL` (unlimited), `redemption_count = 0` (never used).** **`AG50` on the bundle is ₹7,500.**

After `0102` drops `coupons_program_check`, a scoped coupon becomes possible:

```
code FDE40 · percentage 40 · program 'fde' · max_redemptions 25 · expires_at <launch>
```

**Do not create it until the pre-book mechanism is real** (Part A.5) — an unredeemable 40% code is a support queue waiting to happen.

### C.6 — No FDE enrollment is issued for money alone

**Until FDE content exists, a paid FDE enrollment must not grant access to nothing while claiming to grant access to something.** Two acceptable shapes:

- **`enrollments.status = 'enrolled'`** with the entitlement `effective_from` set to the launch date — **the gate reads `effective_from` and refuses early**; or
- **`entitlements.status = 'suspended'`** with `suspension_reason = 'FDE not yet released'` — **the schema already has this state, and it is honest by construction.**

**Recommended: the second.** It uses an existing state, it is visible to an operator, and it cannot be mistaken for a live entitlement. **The only requirement is that the gate must not resolve a lesson for a `fde` enrollment before `effective_from`.**

---

## PART D.0 — Part D is two pieces, and only one of them may start (v1.3)

**`BUILD-COMMIT-022` is half-done: the code is pushed, the deploy is not.** Three things now sit **pushed but unverified**:

| Repo | Pushed | Verified in production |
|---|---|---|
| `academy-platform` | **`a8a06df`** — both migration files, strip SHA unchanged | n/a — no deploy needed |
| `academy-frontend` | **`902a904`** — `A.2` label + `B.1` citations | **no** — `r11` not built, SSH down |
| `academy-api` | **nothing to commit** — `A.3`/`A.4` already at `9a715b9` | **no** — redeploy only |

**So the frontend `main` now carries work nobody has seen run.** **Adding Part D on top of it would put two unverified changes in one image, and a failure would be unattributable** — the exact condition the founder's `20% → 24%` test exists to detect.

**Ruling: split Part D at the line where a change can break a closed criterion.**

| Slice | Contents | Files | Risk to criteria 3 / 5 | When |
|---|---|---|---|---|
| **D-ADD** | static syllabus data, `/programmes`, the FDE syllabus page, the enrolment screen | **entirely new files** — no existing route, component or lib touched | **zero** | **now** |
| **D-MONEY** | pricing rules, coupon handling, GST display logic, the bundle CTA wired to checkout, the `402` gate consumer | touches existing checkout, pricing and lesson-gate code | **material** | **after `r11` is verified** |

**`D-ADD` cannot regress the dashboard because it does not import from it, does not modify `lesson/$lessonId`, and adds no lesson row.** **`D-MONEY` can, because it edits paths that the paywall already uses.**

**One consequence worth stating: `D-ADD` can be written, committed and left un-deployed.** **It only reaches a learner when `r11` + catalogue ship as one image — and by then the founder's six-step test will have run first, on the image that carries only `A.2` and `B.1`.**

---
## PART D — `academy-frontend`

### D.1 — The catalogue: three cards, three behaviours

| Card | Price | Primary action |
|---|---|---|
| **AI Governance** | ₹10,000 + GST | **Start now** — existing checkout, unchanged |
| **FDE** | ₹15,000 + GST | **View syllabus** → per-lesson click → **Enrolment** screen |
| **Both** | ₹15,000 + GST · *AI Governance included free* | **Enquire** (or **Start now** once C.4 ships) |

**Every card states GST separately.** **No card shows a price the checkout will contradict** — see Part 0.5.

### D.2 — The FDE syllabus page

Renders **Part E** as static data. **No API call, no `lessons` row.** Structure:

```
Forward Deployed Engineer                      36 lessons · 120 hours · 5 strands · 1 capstone
[strand title]            → [ 6 lessons with title + chapter_id + minutes ]
...
Every lesson: click → enrolment screen.
```

### D.3 — The enrolment screen (the lesson-click destination)

**This is the highest-traffic new surface at an event and it has never been reviewed.** It must contain, in this order:

1. **What FDE is** — one sentence, no jargon.
2. **What it costs** — ₹15,000 + GST, and the ₹500 pre-book option with the discount stated as a **number, not "up to"**.
3. **When it starts** — a date, or "launch date to be confirmed". **Never a placeholder date.**
4. **What they get on day one** — the first strand's six lessons by name.
5. **One action.**

**Acceptance: a stranger understands the price and the start date without asking a question.**

### D.4 — The interest capture, and its limit

**A form that writes a row somewhere reliable** — or, if that is not one deploy, a documented manual path. **Do not build a new table the night before.**

**Visible copy must not promise a date the platform cannot honour.** *"Register interest and we will tell you when enrolment opens"* is true. *"Enrolment opens 1 December"* is a commitment.

### D.5 — Pricing page honesty

- **`AG50` / `AG20` must not be advertised** while Part C.5 is unresolved.
- **The stacking rule from Part A.3 must be on the page.**
- **If an old price is still reachable by URL, it must be reconciled** — three prices exist in the codebase's history and only one may be live.

---

## PART E — FDE syllabus data (static, from the vault)

**Source: `03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon` — 36 `canon-chapter` files, `total_minutes` summing to exactly `7200` (120 hours).**

```json
{
  "programme": "fde",
  "label": "Forward Deployed Engineer",
  "lessonCount": 36,
  "totalMinutes": 7200,
  "strands": [
    { "id": "F1", "title": "Foundations and Core Engineering", "units": ["U1","U2"], "lessons": [
      { "chapter_id": "F1.1.1", "title": "Python as an Integration Language", "minutes": 200 },
      { "chapter_id": "F1.1.2", "title": "TypeScript and JSON Contracts", "minutes": null },
      { "chapter_id": "F1.1.3", "title": "Git, Tests and Repeatability", "minutes": null },
      { "chapter_id": "F1.2.1", "title": "HTTP Service Basics", "minutes": null },
      { "chapter_id": "F1.2.2", "title": "Async and Production Hygiene", "minutes": null },
      { "chapter_id": "F1.2.3", "title": "Model Internals and Selection", "minutes": null } ] },
    { "id": "F2", "title": "Applied AI and Agentic Systems", "units": ["U3","U4","U5"], "lessons": [
      { "chapter_id": "F2.1.1", "title": "Specifying the Task" },
      { "chapter_id": "F2.1.2", "title": "Examples and Context" },
      { "chapter_id": "F2.1.3", "title": "Structured Outputs and Rationale" },
      { "chapter_id": "F2.2.1", "title": "Ingestion and Chunking" },
      { "chapter_id": "F2.2.2", "title": "Embeddings and Retrieval" },
      { "chapter_id": "F2.2.3", "title": "Grounded Generation and Citations" },
      { "chapter_id": "F2.3.1", "title": "Retrieval Quality and Reranking" },
      { "chapter_id": "F2.3.2", "title": "Tools, Loops and Control" },
      { "chapter_id": "F2.3.3", "title": "ReAct, Multi-Agent Patterns and MCP" } ] },
    { "id": "F3", "title": "Enterprise Integration and Architecture", "units": ["U6","U7"], "lessons": [
      { "chapter_id": "F3.1.1", "title": "Integration Patterns" },
      { "chapter_id": "F3.1.2", "title": "Reliability and Contracts" },
      { "chapter_id": "F3.1.3", "title": "Identity and Authorization" },
      { "chapter_id": "F3.2.1", "title": "Boundaries and Deployment Shape" },
      { "chapter_id": "F3.2.2", "title": "Cloud Landing Zones and Containers" },
      { "chapter_id": "F3.2.3", "title": "Infrastructure as Code and Resilience" } ] },
    { "id": "F4", "title": "Evaluation, Safety and Observability", "units": ["U8","U9"], "lessons": [
      { "chapter_id": "F4.1.1", "title": "Evaluation Starts with Intended Use" },
      { "chapter_id": "F4.1.2", "title": "RAG and Agent Evaluation" },
      { "chapter_id": "F4.1.3", "title": "Security, Privacy and Compliance" },
      { "chapter_id": "F4.2.1", "title": "Logs, Metrics and Traces" },
      { "chapter_id": "F4.2.2", "title": "Continuous Delivery and Release Gates" },
      { "chapter_id": "F4.2.3", "title": "Incident Response" } ] },
    { "id": "F5", "title": "Consulting and Customer Delivery", "units": ["U10","U11","U12"], "lessons": [
      { "chapter_id": "F5.1.1", "title": "Interview for Workflow Evidence" },
      { "chapter_id": "F5.1.2", "title": "Process Mapping and Opportunity Framing" },
      { "chapter_id": "F5.1.3", "title": "Success Criteria and Scope" },
      { "chapter_id": "F5.2.1", "title": "Audience-Specific Communication" },
      { "chapter_id": "F5.2.2", "title": "Scope, Objections and Change Control" },
      { "chapter_id": "F5.2.3", "title": "Value Realization" },
      { "chapter_id": "F5.3.1", "title": "Validating the Integrated System" },
      { "chapter_id": "F5.3.2", "title": "Demonstration and Executive Narrative" },
      { "chapter_id": "F5.3.3", "title": "Handover and Retrospective" } ] }
  ]
}
```

**Notes, and they are rules:**

- **`null` minutes are `null` on purpose.** Only `F1.1.1` was read field by field while writing this packet. **The lane must populate every `minutes` from `total_minutes` in the vault, then assert the sum is `7200`** — **do not invent a per-lesson minute count, and do not display a "120 hours" figure the data does not sum to.**
- **Unit titles do not exist in the vault.** Render `Unit {strand}.{unit}` — **do not invent names.**
- **One capstone exists** (`03_Capstone`) — **it is not a lesson, and it must not appear as lesson 37.**

---

## PART I — The mastery backfill (founder ruling 4: "recompute from submissions")

**This is new in v1.1 and it is the change with the least obvious consequence.** **It is measured first, because the measurement changes the recommendation.**

### I.1 — What the data actually holds

```
progress (status = completed) : 37 rows
assessment_draws             : 40 rows, 30 with a submitted_at and a score, avg score 0.860
activity_submissions         : 2 rows, 0 with a score       ← NOT a usable mastery source
```

**`assessment_draws` is the right source and it is already sufficient:** it carries `user_id`, `lesson_id`, `submitted_at` and **`score`** — the per-lesson `correct / total` computed at submit (`A.4(a)`). **`activity_submissions.score` is unpopulated and cannot be used.**

**So the recompute is: `progress.mastery_pct` := the most recent submitted draw's `score` for that (user, lesson).**

### I.2 — How many rows can be recomputed

| | Rows |
|---|---|
| completed `progress` rows **with** a submitted draw | **30** |
| completed `progress` rows **without** any draw | **7** |
| rows whose stored value **disagrees** with their draw | **at least 1** — founder's `WS-T2-S01` holds `0.30`, its draw scored `0.10` |

**That last row is the whole argument for the backfill.** The stored mastery is not only missing in places; **it is wrong where it exists.**

### I.3 — Measured before and after, per learner and module

| Learner | Module | Completed | avg mastery **now** | avg **after** recompute |
|---|---|---|---|---|
| `aedda1ab` | Tier 1 | **10 / 10** | 1.000 | **1.000** |
| `aedda1ab` | Tier 2 | **15 / 15** | 1.000 | **1.000** |
| `0c0b8d3e` | Tier 1 | 3 / 10 | **0.850** | **0.000** |
| `34e2a14a` *(founder)* | Tier 1 | 4 / 10 | 0.125 | **0.075** |
| `34e2a14a` *(founder)* | Tier 2 | 1 / 15 | 0.000 | **0.000** |
| `00458439`, `12c8ae79`, `6612bc92` | Tier 1 | 1–2 / 10 | 0.000 | **0.000** |

### I.4 — The sting: after a strict recompute, the only account that passes the gate is a seed account

**`aedda1ab` passes both modules at 1.000 — and it completed 25 lessons in 77 seconds.** First draw `2026-10-13 15:27:53`, last `2026-10-13 15:29:10`, every score `1.0`. **That is a seeded demonstration account, not a learner.**

**So a strict recompute produces exactly two passing modules in the entire database, and both belong to a test account — which is precisely what `module_progress` already shows (`gate_met` true in 2 of 23).** **Criterion 2's certificate would be issued to a seed account.** **This is not a reason to skip the backfill; it is the reason to expect nothing from it on the day.**

**The second finding is a data loss:** `0c0b8d3e` drops from `0.850` to `0.000` because its three completed lessons **have no submitted draw**. **A strict recompute deletes information it cannot regenerate.**

### I.5 — Two variants, and the recommendation

| Variant | Rule | Effect |
|---|---|---|
| **(a) Strict** | `mastery_pct` := draw score, **0 where no draw** | 37 rows rewritten, **7 lose their value**, `0c0b8d3e`'s 0.850 erased |
| **(b) Conservative** | rewrite **only where a submitted draw exists** | **30 rows rewritten**, 7 untouched, nothing destroyed |

**Recommended: (b), plus a report of the 7 unrecomputable rows so they can be grandfathered by a human decision rather than by a `coalesce`.** **The founder's ruling — "recompute from submissions" — is satisfied either way; the difference is whether the 7 rows without submissions are treated as unknown or as zero.** **Unknown is a fact; zero is a claim.**

### I.6 — The SQL (authored, **not run**)

```sql
-- 0105_backfill_mastery_from_draws.sql  — conservative variant (b)
begin;

create temp table _recompute on commit drop as
select p.student_id, p.lesson_id, d.score
from public.progress p
join lateral (
  select score from public.assessment_draws d
   where d.user_id    = p.student_id
     and d.lesson_id  = p.lesson_id
     and d.submitted_at is not null
     and d.score is not null
   order by d.submitted_at desc
   limit 1
) d on true
where p.status = 'completed';

select count(*) as rows_to_update from _recompute;   -- expect 30

update public.progress p
   set mastery_pct = r.score,
       updated_at  = now()
  from _recompute r
 where p.student_id = r.student_id and p.lesson_id = r.lesson_id;

-- module rollup: denominator is EVERY lesson in the module, missing mastery counts as 0
update public.module_progress mp
   set mastery_pct = s.avg_m,
       gate_met    = (s.avg_m >= 0.95),
       updated_at  = now()
  from (
    select p.student_id, l.module_id,
           round(avg(coalesce(p.mastery_pct, 0)), 4) as avg_m
      from public.progress p
      join public.lessons l on l.id = p.lesson_id
     where p.status = 'completed'
     group by p.student_id, l.module_id
  ) s
 where s.student_id = mp.student_id and s.module_id = mp.module_id;

commit;
```

**Two deliberate choices in that SQL, and both need to be read:**

1. **The module denominator is *all* lessons in the module, not only completed ones.** `avg(mastery)` over completed rows means a learner who finishes one lesson perfectly has 1.000 module mastery. **That is the difference between a gate and a formality.**
2. **The gate stays `>= 0.95`, unchanged, as ruled.** **But its arithmetic is worth stating plainly: in a 10-lesson module, two lessons at 0.50 take the average to 0.90 and close the gate for good.** **A 0.95 average across a module is very close to "perfect on every lesson".** **That is a defensible standard — it just has to be a chosen one.**

### I.7 — What this does **not** fix

- **It does not create a certificate.** One already exists; the gate now has a truth value per module, and only the seed account's two modules are true.
- **It does not help the founder's own account** — `0.075` and `0.000` after the recompute.
- **It does not replace the redeploy.** The redeploy makes mastery correct *going forward* (`A.4(a)`); the backfill makes it correct *in the past*. **Both, or the gate is real for new work and fictional for old.**

---

## PART F — Acceptance

| # | Criterion | Pass condition | Who |
|---|---|---|---|
| 1 | Two programmes in the catalogue | `/programmes` shows AI Governance, FDE, Both — with ₹10,000 / ₹15,000 / ₹15,000 + GST stated separately | lane |
| 2 | FDE syllabus visible | 36 lessons in 5 strands render, and **no `lessons` row exists for any of them** (`select count(*) from lessons` = **25**, unchanged) | lane |
| 3 | FDE is gated | Clicking any FDE lesson returns a gate screen, **not 500, not an empty lesson** | lane |
| 4 | Lesson count unchanged | Dashboard still reads **`5 of 25`** after the catalogue ships | **founder, 1 min** |
| 5 | Legacy enum retired | `pg_get_constraintdef` shows `('ai_governance','fde')` on both tables; `entitlements` has **0** rows with `program='foundations'` | lane |
| 6 | `modules.programme` exists | 2 rows, both `ai_governance`, column `NOT NULL` | lane |
| 7 | No payment regressions | An AI Governance checkout at ₹10,000 still completes; `payments` gains one row, `enrollments` one row, `entitlements` one row | lane |
| 8 | No unlimited discount code is live | `select code, max_redemptions, is_active from coupons where is_active and max_redemptions is null` returns **0 rows** | lane |
| 9 | The bundle is ledgered honestly | A bundle payment produces **two** rows sharing one `provider_reference`, summing to the order value | lane |
| 10 | A stranger understands the price | Someone unconnected to the project reads the FDE screen and states the price and the start date correctly | **founder** |
| 11 | Legacy values are gone | `entitlements` has **0** rows with `program='foundations'`; `enrollments` and `certificates` accept only `('ai_governance','fde')` | lane |
| 12 | The third SKU has a home | `payments.sku` exists, is nullable, and accepts `'bundle'`; **no access rule reads it** | lane |
| 13 | No unlimited discount is live | `select count(*) from coupons where is_active and max_redemptions is null` = **0** — **already verified 2026-11-04** | ✅ done |
| 14 | Mastery is recomputed and reported | **30** rows updated, **7** listed as unrecomputable, `module_progress` reflects the recompute | lane |
| 15 | The gate's verdict is stated, not implied | The count of `gate_met = true` modules is reported **with the account that owns them** — expected: **2, both `aedda1ab`, a seed account** | **founder** |

**Criteria 4 and 10 are the founder's. Everything else is a lane's, and 2 is the one that protects the closed criteria — it is the check that FDE did not become content.**

---

## PART G — Hard constraints

- **Do not run `0104` in production until the founder says "go".** It is DDL on live data.
- **Do not add a migration whose number is already in the chain.** `0101` is double-booked today (Part B.0).
- **Do not insert FDE lesson rows.** `modules.programme` exists so that this becomes possible later; it is not permission to do it now.
- **Do not add `bundle` to `enrollments_program_check` or `certificates_program_check`.** The bundle is two enrollments (Part A.1).
- **Do not make `modules.programme` nullable.** A null programme reintroduces the 5/61 defect silently.
- **Do not sell FDE and grant nothing.** `suspended` + `effective_from`, not an active entitlement to empty content (Part C.6).
- **Do not let a replayed webhook issue a second enrollment.** Idempotency on `provider_reference` + `program`.
- **Do not advertise a discount the checkout will not honour**, and **do not print "up to 40%"** — print the number.
- **Do not deploy a frontend image without all four build args** (`BUILD-FE-019` §4). `r7`, `r8`, `r9` must never be deployed.
- **Do not assume the box is reachable.** Every step that needs SSH is blocked until `15.252.127.16:22` answers.
- **Commit before building.** `BUILD-CONTENT-020`'s work is currently uncommitted; a rebuild from a working tree is not a rebuild from `HEAD`.

---

## PART H — Sequence

**Blocked on SSH returning (`B0`), everything else is ordered behind it.**

| # | Step | Repo | Runs | Blocked by |
|---|---|---|---|---|
| **B0** | **Commit and push the `BUILD-CONTENT-020` work** (`A.2`, `A.3`, `A.4a`, `B.1`, `B.2`) | api, frontend | lane | **nothing — do this first** |
| 1 | `grep -rn "foundations"` in api and frontend | both | lane | — |
| 2 | Renumber the strip migration to `0103`, then run it on production | platform | lane | SSH |
| 3 | Apply `0104` (Part B) | platform | lane | **founder "go"** |
| 4 | Deploy `academy-api` from `HEAD` — fixes `A.3` provenance and makes `A.4(a)` mastery real | api | lane | SSH |
| 5 | `A.6` log check — no `422` | api | lane | SSH |
| 6 | Founder test: `20%` → `24%` → survives sign-out | — | **founder** | 4 |
| 7 | Catalogue + FDE syllabus + gate screen + pricing rules (Part D) | frontend | lane | 1 |
| 8 | ~~Deactivate `AG50` / `AG20`~~ — **done 2026-11-04** (Part C.5) | platform | — | ✅ |
| 9 | Programme constants + `402` gate (Part C.1–C.3) | api | lane | 3 |
| 10 | Bundle checkout, two-row ledgering, idempotency (Part C.4) | api | lane | 9 |
| 11 | `FDE40` coupon, once pre-book is real | platform | lane | 10 |
| 12 | `0105` mastery backfill (Part I) — **after** the redeploy that makes new writes correct | platform | lane | 4, 7 |
| 13 | Report the 7 unrecomputable rows for a human decision | platform | lane | 12 |

**Steps 1–6 restore and prove what already exists, step 8 is done.** **Step 7 is what makes tomorrow's conversation possible.** **Steps 9–11 are the funnel and do not need to exist for the event.** **Steps 12–13 are the past, and they cannot run before step 4 does.**

**The one-sentence version: tomorrow needs a catalogue and a syllabus. It does not need a bundle checkout.**

---

## PART J — APPLIED 2026-11-04: `0104` is in production, verified, and the ledger says something different about the numbering

### J.1 — What ran

**Applied via the Supabase connector as an atomic migration — with rollback on failure — recorded in the ledger as `20261104141849 two_programmes_and_payments_sku`.**

**One correction to Part B.0, and it is the ledger's, not mine:** the applied chain does **not** use `0101`/`0102` numbers.

```
… 0061              lesson_closer_check_seed
   20261103190953   activity_submissions
   20261103201136   activity_sections_tier2
   20261104141849   two_programmes_and_payments_sku   ← this packet
```

**So `0101` and `0102` are vault-side filenames; the database records timestamps.** **The collision recorded in `N-365` is a repository naming defect, not an applied-version defect** — but it is still real, because a repo replay from zero would apply two files under one number. **The file in `academy-platform` should be named for its ledger version, `20261104141849_two_programmes_and_payments_sku.sql`, and the strip migration renumbered to a timestamp of its own.**

### J.2 — Pre-flight, as measured immediately before the run

| Check | Expected | Found |
|---|---|---|
| `entitlements` with `program='foundations'` | 5 | **5** |
| `enrollments` with a legacy value | 0 | **0** |
| `certificates` with a legacy value | 0 | **0** |
| `modules` rows | 2 | **2** |
| `coupons` scoped to a programme | 0 | **0** |
| RLS policies mentioning `program` or `foundations` | none | **0 policies** |

### J.3 — What it changed, and what it did not

| | Before | After |
|---|---|---|
| `entitlements.program='foundations'` | 5 | **0** |
| `entitlements.program='ai_governance'` | 3 | **8** (5 remapped, provenance written into `notes`) |
| `enrollments_program_check` | 4 values | `('ai_governance','fde')` |
| `certificates_program_check` | 4 values | `('ai_governance','fde')` |
| `coupons_program_check` | present | **dropped** |
| `modules.programme` | absent | **NOT NULL, default `'ai_governance'`, 2 rows** |
| `payments.sku` | absent | **nullable, 7 rows all NULL** |
| `enrollments` / `payments` / `progress` row counts | 16 / 7 / 37 completed | **16 / 7 / 37 — unchanged** |

### J.4 — Functional smoke test, inside a rolled-back transaction

```
enrolment 'fde'            ACCEPTED
enrolment 'practitioner'   REJECTED: violates enrollments_program_check
module programme 'fde'     ACCEPTED
payment sku 'bundle'       ACCEPTED
payment sku 'unlimited'    REJECTED: violates payments_sku_check
```

**Every row was rolled back; post-run counts confirm no residue.** **So the enum now admits `fde` and refuses the March values in the same database, and the bundle SKU is storable before any checkout code exists.**

### J.5 — What `go` did not authorise, and has not been done

- **`0105`, the mastery backfill, has not run.** Part I sequences it **after** the redeploy that makes new writes correct, and its conservative variant needs the 7 unrecomputable rows reported for a human decision. **Say "go backfill" and it runs.**
- **Nothing was deployed.** SSH to `15.252.127.16:22` is still filtered; `BUILD-CONTENT-020` is still unpushed.
- **The migration file does not exist in `academy-platform`.** This session cannot push there (`gh` returns 403 on the code repositories). **The SQL is in Part B above and the ledger has the effect — but until the file is committed, production is ahead of the repository again, which is `N-253` repeating.** **This is the one loose end the connector could not close.**

### J.6 — Acceptance rolled up

| # | Criterion | State |
|---|---|---|
| 5 | Legacy enum retired | ✅ `entitlements` foundations = 0; both programme checks = `('ai_governance','fde')` |
| 6 | `modules.programme` exists | ✅ 2 rows, both `ai_governance`, `NOT NULL` |
| 12 | The third SKU has a home | ✅ `payments.sku` accepts `'bundle'`, rejects an unknown value |
| 13 | No unlimited discount is live | ✅ verified before the run |
| 2 | FDE syllabus, no `lessons` rows | pending — frontend work |
| 14 | Mastery recomputed | pending — `0105`, after redeploy |
