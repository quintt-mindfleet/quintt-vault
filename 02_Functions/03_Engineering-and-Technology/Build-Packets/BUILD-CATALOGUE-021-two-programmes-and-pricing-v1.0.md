---
title: "BUILD-CATALOGUE-021 — Two programmes, three SKUs, and the legacy enum"
version: v1.0
status: active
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

**The target state is three SKUs over two programmes, with one legacy enum retired.** **Everything in Part 0 is measured. Nothing in Part 0 is an estimate.**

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

## PART A — Rulings in this packet, and the decisions that are still open

### A.1 — RULING: the bundle is two enrollments, not a third programme

`program` answers *"what did they enrol in"* — **not** *"what did they pay"*. Adding `bundle` to the enum would force `certificates_program_check` to accept a value that is not a programme, and require every downstream consumer (gate, dashboard, progress, certificate) to special-case "bundle means two things". **The enum would then grow combinatorially with every future bundle.**

**Model instead: one payment → two enrollments.**

| Option | Mechanics | Verdict |
|---|---|---|
| A | One payment row, `enrollment_id` = FDE only | AI Governance looks free; **audit trail lost** |
| B | One payment row, `enrollment_id` NULL, note says "bundle" | honest, but unallocated |
| **C** | **One Razorpay order, TWO payment rows sharing `provider_reference` — ₹10,000 → AI Gov, ₹5,000 → FDE** | **recommended** |

**Option C needs zero schema change** (`enrollment_id` nullable, `provider_reference` not null), and it keeps per-programme revenue correct for GST invoices and future settlement splits. **The customer sees one price of ₹15,000; the ledger stays itemised.**

### A.2 — DECISION (founder, my recommendation: remap)

The 5 legacy `foundations` entitlement rows: **remap to `ai_governance`** (both users are already enrolled, so access is unchanged) **or expire them.** **Recommend remap** — it preserves the `source='preview'` intent instead of silently revoking a grant. **Duplicate rows per user are visible in the data; dedupe is optional and cosmetic.**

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

### A.6 — Still open, founder

1. **Confirm Part A.1** — bundle as two enrollments, no `bundle` enum value.
2. **Confirm Part A.2** — remap or expire the 5 legacy entitlements.
3. **Cap or deactivate `AG50` / `AG20`** — see Part C.5. **Measured leak, not a theoretical one.**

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

**Rollback order is the reverse of apply: drop `modules.programme` first, restore the wide constraints last.** The entitlement rewrite is reversed by `source='preview'` + the August window, **which is why B.1 writes the provenance into `notes`** — so the rows are identifiable by content, not only by date.

### B.3 — Constraints on this migration

- **Do not run it until the founder says "go".** It is production DDL.
- **Do not bundle it with the deploy.** Apply, verify, then deploy.
- **Do not add `bundle` to either enum.** Part A.1.
- **`modules.programme` is `NOT NULL DEFAULT 'ai_governance'`** — it must not be nullable, or a future lesson can be inserted with no programme and reintroduce the 5/61 defect.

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

**Before the catalogue ships:**

```sql
update public.coupons set is_active = false, updated_at = now()
 where code in ('AG50','AG20');
```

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

**Source: `03_Verticals/09_FDE-Programme/01_Canon` — 36 `canon-chapter` files, `total_minutes` summing to exactly `7200` (120 hours).**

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
| 8 | Deactivate `AG50` / `AG20` (Part C.5) | platform | lane | — |
| 9 | Programme constants + `402` gate (Part C.1–C.3) | api | lane | 3 |
| 10 | Bundle checkout, two-row ledgering, idempotency (Part C.4) | api | lane | 9 |
| 11 | `FDE40` coupon, once pre-book is real | platform | lane | 10 |

**Steps 1–6 restore and prove what already exists.** **Steps 7–8 are what makes tomorrow's conversation possible.** **Steps 9–11 are the funnel, and they do not need to exist for the event.**

**The one-sentence version: tomorrow needs a catalogue and a syllabus. It does not need a bundle checkout.**
