---
title: "BUILD-PLATFORM-026 — Programme identity, money records, onboarding that can be re-run, and the three account screens"
version: v1.11
status: active
date: 2026-11-04
owner: Engineering
agent_scope: internal-exclude
supersedes: none
related:
  - "[[BUILD-CATALOGUE-021-two-programmes-and-pricing-v1.0]]"
  - "[[BUILD-FE-025-r12-dashboard-v1.0]]"
  - "[[BUILD-COMMIT-022-commit-and-deploy-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
tags: [build, platform, programmes, onboarding, profiles, billing, gst, rls]
---

# BUILD-PLATFORM-026

**RUNS ON: `academy-platform`** (migration) · **`academy-api`** (endpoints) · **`academy-frontend`** (one copy change only).
**Nothing in this packet is a design decision.** Every layout question is deferred to the design workstream, which stays last.

**No frontend redesign is authorised by this packet.** The single frontend block (Part A.2) removes a price claim that is currently false.

---

## PART 0 — The five rulings this packet records

| # | Question | Ruling |
|---|---|---|
| 1 | GST display | **Remove `+ GST (₹X)` from all learner-facing copy until the GSTIN is live.** Add the tax line back only when Razorpay actually charges it |
| 2 | The 13 unpaid enrolments | **Grandfather, never revoke.** Add `granted_by`, backfill existing rows as `grandfathered`, gate only new enrolments |
| 3 | Onboarding | **One wizard with an audience branch, versioned, and a version bump that re-asks everyone once** |
| 4 | Notifications | **Defer the bell entirely.** Preferences carries email opt-in through the existing `programme_updates` consent purpose |
| 5 | Avatar bucket | **Public-read, unguessable per-user path** |

---

## PART A — Money: stop claiming a tax we do not collect, start recording one we may

### A.1 — The measured inconsistency

**There is no tax, HSN or invoice column anywhere in the schema** — searched every column in `public`: `%tax%` 0, `%gst%` 0, `%hsn%` 0, `%invoice%` 0.

**And three surfaces disagree today:**

| Surface | Says |
|---|---|
| `/programmes` | `₹10,000 + GST (₹1,800)` → implies ₹11,800 |
| `/pricing` | `₹10,000` |
| `/payment/…` | **Total due ₹10,000**, "Your programme is active" |

**Razorpay cannot levy GST until a GSTIN is registered on the account**, so the catalogue is advertising a tax that is neither collected nor invoiceable. **The buyer is being shown a number they will never be charged.**

### A.2 — Frontend: remove the claim (one string per surface)

**Remove the `+ GST (₹X)` fragment everywhere it renders** — `/programmes` cards, `/programmes/fde/enrol`, and any other surface that carries it. **Show the list price only.** **Do not add "excluding GST" or "taxes extra"** — that is the same unearned claim in different words.

**Where the price is imported from `programmes.ts`, keep the `gstRate` field** — it is the input for the day the tax becomes real. **Delete the rendered string, not the data.**

### A.3 — Schema: capture, do not compute

**Five nullable columns. Nothing calculates. Nothing displays until the founder says so.**

| Column | Type | Purpose |
|---|---|---|
| `tax_cents` | `int` | what the provider actually charged as tax |
| `tax_rate` | `numeric(5,4)` | the rate in force at the time — **stored, not derived**, because rates change |
| `hsn_code` | `text` | the SAC/HSN the invoice states |
| `invoice_id` | `text` | the provider's invoice identifier |
| `invoice_url` | `text` | a link to the document, once one exists |

**All five nullable on purpose: every existing payment predates them and backfilling a guess would invent a tax record.** **A billing screen may show them when present and must omit the row when not** — never render `₹0 tax`.

---

## PART B — `programmes` becomes a table

### B.1 — Why

**There is no programme entity.** `modules.programme` and `payments.sku` (both added today) are *references* to a programme; **nothing describes one**. The frontend's `programmes.ts` is therefore the only catalogue, which is why two surfaces can disagree about a price.

**Everything on a course page that is not curriculum is a field that does not exist:** outcomes, requirements, description, level, duration.

### B.2 — The shape

```
programmes
  id                uuid pk
  tenant_id         uuid not null
  slug              text not null unique        -- 'ai_governance', 'fde'
  label             text not null
  tagline           text                        -- one sentence, learner-facing
  description       text                        -- 2-4 paragraphs, learner-facing
  outcomes          jsonb not null default '[]' -- array of strings, 6-8 items
  requirements      jsonb not null default '[]' -- array of strings
  level             text                        -- 'foundation' | 'applied' | 'advanced'
  duration_minutes  int                         -- computed once, stored, refreshed by a job
  list_price_minor  int not null                -- 1000000 = Rs 10,000
  currency          text not null default 'INR'
  tax_rate          numeric(5,4)                -- 0.1800 when GST applies; null today
  status            text not null               -- 'live' | 'locked' | 'draft' | 'archived'
  sort_order        int not null default 0
  created_at, updated_at
```

**`duration_minutes` for `ai_governance` is `3747` — measured: `Tier 1` 1,497 + `Tier 2` 2,250, and all 25 lessons carry `frontmatter.total_minutes`.** **For `fde` it is `7200` — the vault's own asserted total.**

**Seed two rows, exactly these values:**

| field | ai_governance | fde |
|---|---|---|
| slug | `ai_governance` | `fde` |
| label | AI Governance | Forward Deployed Engineer |
| list_price_minor | **1000000** | **1500000** |
| tax_rate | **null** | **null** |
| status | **`live`** | **`locked`** |
| duration_minutes | **3747** | **7200** |
| level | `foundation` | `advanced` |

**`tagline`, `description`, `outcomes` and `requirements` are left NULL on seeding and filled by the founder or the content lane.** **Do not invent marketing copy in a migration** — the packet supplies the fields and the two numbers that are measurable, and nothing else.

**`modules.programme` (currently `text`) stays as it is. A foreign key to `programmes.slug` is deliberately NOT added in this packet** — the two values already match, and a cross-table constraint on a column added today is a second change for no gain. **Record it as a follow-up.**

---

## PART C — `programme_interest`

**"Register interest" currently opens the Support page because there is nothing to write to.** That is a backend gap wearing a UX complaint's clothes.

```
programme_interest
  id             uuid pk
  tenant_id      uuid not null
  programme_id   uuid not null references programmes(id)
  user_id        uuid null references users(id)   -- null if captured without a session
  full_name      text not null
  email          text not null
  phone          text                             -- the field the platform does not collect anywhere
  note           text
  source         text not null default 'enrol_screen'
  contacted_at   timestamptz
  created_at     timestamptz not null default now()
```

**Rules:**
- **A learner may insert only their own row** (`user_id = current_user_id()`), and only for a programme whose status is not `archived`.
- **A learner may read only their own row. Admin reads all.**
- **No update/delete for learners.** An interested party withdrawing is a `contacted_at`/`note` change made by staff, not a row deletion.
- **`email` is normalised to lower case and trimmed on insert** — a constraint, not a convention, because this table is a contact list.

**Endpoint: `POST /v1/programmes/:slug/interest`** → `201` with the created id. **Idempotent on `(user_id, programme_id)` while `created_at` is within 24 h** — a double-tap must not create two rows.

---

## PART D — Enrolment gating, without revoking thirteen people

### D.1 — The measured state

```
enrollments: 16   →  status active 15 · pending_payment 1
with a succeeded payment: 1        with any payment row: 3
```

**Thirteen (fourteen, counting the pending one against the nineteenth…) — precisely: 13 active enrolments have no payment record of any kind.**

**And the RLS already refuses the honest path:**

```
enrollments_student_insert_policy   WITH CHECK: tenant_id = current_tenant_id()
                                               AND student_id = current_user_id()
                                               AND status = 'pending_payment'
```

**A learner can only ever self-create a `pending_payment` row.** **The fifteen `active` rows were therefore created by a privileged role — meaning the gap is in the API, not the database, and no RLS change will close it.**

### D.2 — The column

```
enrollments.granted_by     text     -- 'payment' | 'admin' | 'complimentary' | 'grandfathered' | 'org_sponsor'
enrollments.granted_at     timestamptz
enrollments.granted_note   text
```

**Backfill, exactly:**

```sql
update public.enrollments e
   set granted_by = 'grandfathered',
       granted_at = e.created_at,
       granted_note = 'predates payment gating; access preserved by BUILD-PLATFORM-026'
 where e.granted_by is null;
```

**Then the invariant, which is the point of the whole part:**

> **An `active` enrolment must have a `granted_by`.** **Not "a payment" — a stated reason.**

**A learner reaches `active` only through:** a succeeded payment (`'payment'`), an admin grant (`'admin'`), a complimentary grant (`'complimentary'`), an organisation sponsorship (`'org_sponsor'`), or the backfill (`'grandfathered'`).

**Enforce it as a CHECK, `NOT VALID` then validated** — after the backfill every row conforms, and the constraint stops the *next* silent activation:

```sql
alter table public.enrollments
  add constraint enrollments_active_requires_grant
  check (status <> 'active' or granted_by is not null) not valid;
alter table public.enrollments validate constraint enrollments_active_requires_grant;
```

**Deliberately not enforced: that `granted_by = 'payment'` implies a succeeded payment row.** **That is a cross-table fact a CHECK cannot express, and the API is the right place for it** — recorded as a follow-up, not smuggled into DDL.

---

## PART E — The syllabus, from the API

**`GET /v1/programmes/:slug`** → the programme row (all Part B fields) + `lessonCount`, `strandCount`, `totalMinutes` computed from curriculum where available.

**`GET /v1/programmes/:slug/syllabus`** → the grouped structure the FDE page already hard-codes:

```json
{ "programme": "fde", "lessonCount": 36, "strandCount": 5, "totalMinutes": 7200,
  "strands": [ { "id": "F1", "title": "...", "units": [ { "id": "F1.1",
                 "lessons": [ { "chapterId": "F1.1.1", "title": "...", "minutes": 200 } ] } ] } ] }
```

**For `ai_governance`, the same endpoint is served from the live tables** — `modules` and `lessons`, with `frontmatter.total_minutes`. **25 lessons, 3,747 minutes, 100% populated.** **This is the one endpoint that makes the two programmes look like the same kind of thing on screen, and it needs no new content.**

**Caching: `Cache-Control: public, max-age=300`.** **A syllabus changes when content changes, not per request.**

---

## PART F — Profiles carry the onboarding state

### F.1 — The measured gap

```
profiles: id, tenant_id, first_name, last_name, updated_at, onboarding_data
```

**No completion timestamp, no version, no phone, no avatar, no preferences.** **Completion is inferred from "the JSON is not empty"** — which is exactly why the wizard cannot be re-shown and an admin cannot re-trigger it: **there is no state to set, only data to overwrite.**

### F.2 — Columns

```
phone                      text
avatar_path                text          -- storage object path, never a full URL
onboarding_completed_at    timestamptz
onboarding_version         int not null default 1
onboarding_requested_at    timestamptz
onboarding_requested_by    uuid
onboarding_previous        jsonb         -- the answers as they were, written on save
locale                     text
timezone                   text
```

**The wizard is shown when** `onboarding_completed_at is null` **or** `onboarding_requested_at > onboarding_completed_at`. **That single predicate replaces "is the JSON empty", and it is what makes the admin trigger possible.**

**`onboarding_previous` is written on every save**, so re-answering never destroys the prior record. **That is the same instinct as `completion_source`: the system must be able to say what it knew before.**

---

## PART G — The avatar needs a bucket, not base64

```
storage bucket 'avatars'   public = true   file size limit = 2097152 (2 MB)
allowed mime = image/jpeg, image/png, image/webp
```

**Object path convention: `<user_id>/<uuid>.<ext>`.** **Public read; write only inside the caller's own prefix.**

```sql
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('avatars','avatars', true, 2097152, array['image/jpeg','image/png','image/webp'])
on conflict (id) do nothing;
```

**Four policies on `storage.objects` for bucket `avatars`:** select for all, insert/update/delete where `(storage.foldername(name))[1] = auth.uid()::text`.

**Measured: `storage.objects` currently has zero policies** — the `certificates` bucket is service-role only. **The avatars bucket must not inherit that pattern, or nothing will load.**

**Do not store base64 in `onboarding_data`.** It would ride on every profile read and every admin list.

---

## PART H — Onboarding v2: one wizard, an audience branch, enums

### H.1 — Why the current data cannot be used

```
18 of 20 profiles have onboarding data
  enterprise-flavoured (industry / company)   13
  education-flavoured (institution_type)       4
  both                                          1
  nothing                                       5

industry values in the live data: Technology · It · IT · Software · Education · Other · Fabrication · test
```

**Thirteen of eighteen are already enterprise** — the wizard built for colleges is the minority case in its own data. **And the answers are free text: you cannot segment a market on `It` vs `IT`, and one row says `test`.**

### H.2 — The change

| # | Change |
|---|---|
| 1 | **Question one becomes the branch:** *I am here as an individual / for an organisation / as a student* |
| 2 | **Every enumerable answer becomes an enum**; free text only where the answer is genuinely free (organisation name, role title) |
| 3 | **`Other` requires a typed value** — no bare `Other` rows |
| 4 | **`onboarding_version` increments to 2** |
| 5 | **Every profile with `onboarding_version < 2` is re-asked once**, on next sign-in, with their prior answers pre-filled and `onboarding_previous` written on save |

**Re-asking is the only way the existing `It` / `IT` / `test` rows get cleaned, and it is the reason the version column exists.**

**The 5 profiles with no data at all are asked for the first time — they are not a special case.**

---

## PART I — The admin trigger

**`POST /v1/admin/users/:id/request-onboarding`** → sets `onboarding_requested_at = now()`, `onboarding_requested_by = <admin>`.

- **Admin only.** Mirrors `is_admin()`.
- **Writes an `audit_log` row.** Requesting a learner re-supply personal data is exactly the kind of action that must be attributable.
- **Never clears `onboarding_data`.** **The trigger is a request, not a reset** — the learner still sees their previous answers pre-filled.
- **A completion clears the request implicitly**: `completed_at > requested_at` is the satisfied state, so no second write is needed.

**This is the feature that was asked for: the wizard becomes visible again, for a named user, on an admin's instruction.**

---

## PART J — Preferences, which already exist as consent

```
consent_events: 78 rows · 20 users · purposes = governed_record | personalization | programme_updates
                              actions  = grant | withdraw   (append-only: block_consent_events_mutation)
```

**A preferences screen is a read of the latest event per purpose plus two buttons.** **The audit trail is already immutable, which is more than most platforms have.**

**`GET /v1/me/preferences`** → latest state per purpose: `{ purpose, granted, since }`.
**`PUT /v1/me/preferences`** → appends an event with `action` = `grant` | `withdraw`. **Never updates or deletes a prior event.**

**`governed_record` is not optional and must render disabled** — it is the consent that makes the record lawful, not a preference.

**Notifications with no events behind them are a nav entry that lies**, which criterion 8 measures. **Deferred deliberately, and recorded as deferred rather than dropped.**

---

## PART K — Billing, as a read model

**`GET /v1/me/billing`** → `payments` for the caller, newest first:

```
{ id, date, amount_minor, currency, status, sku, programme_label,
  discount_minor, tax_minor (null when absent), invoice_url (null when absent) }
```

**Rules:**
- **No invoice download until a GSTIN exists.** **A receipt that cannot be legally issued is worse than no receipt** — the field renders only when `invoice_url` is non-null.
- **Tax renders only when `tax_cents` is non-null.** Never `₹0.00 tax`.
- **`status = 'pending'` rows render as "Not completed"**, not as a charge. **Seven of seven historical payments are `pending`**; showing them as invoices would misstate the record.

---

## PART L — The migration

**File name: name it for the ledger version the platform assigns** (`20261104HHMMSS_platform_programme_identity_and_onboarding.sql`). **Per `N-375`, the applied chain uses timestamps, not `01xx` numbers.** **If the file is created before it is applied, apply with `create_migration` first and rename to the returned version** — production must never be ahead of a filename again (`N-253`, `N-376`).

**Order inside the file is load-bearing: create → backfill → narrow.**

```sql
begin;

-- 1. programmes
create table if not exists public.programmes ( ... as Part B.2 ... );
alter table public.programmes enable row level security;
create policy programmes_read_all on public.programmes for select using (status <> 'draft');

insert into public.programmes (tenant_id, slug, label, level, duration_minutes,
                               list_price_minor, currency, tax_rate, status, sort_order)
select t.id, v.slug, v.label, v.level, v.duration_minutes,
       v.list_price_minor, 'INR', null, v.status, v.sort_order
  from (select id from public.tenants order by created_at limit 1) t,
       (values ('ai_governance','AI Governance','foundation',3747,1000000,'live',1),
               ('fde','Forward Deployed Engineer','advanced',7200,1500000,'locked',2)
       ) as v(slug,label,level,duration_minutes,list_price_minor,status,sort_order)
on conflict (slug) do nothing;

-- 2. money capture (nullable; nothing computes)
alter table public.payments
  add column if not exists tax_cents   int,
  add column if not exists tax_rate    numeric(5,4),
  add column if not exists hsn_code    text,
  add column if not exists invoice_id  text,
  add column if not exists invoice_url text;

-- 3. programme_interest
create table if not exists public.programme_interest ( ... as Part C ... );
alter table public.programme_interest enable row level security;
-- policies: insert own, select own, select all for admin

-- 4. enrolment provenance: COLUMN -> BACKFILL -> CONSTRAINT
alter table public.enrollments
  add column if not exists granted_by   text,
  add column if not exists granted_at   timestamptz,
  add column if not exists granted_note text;

update public.enrollments
   set granted_by = 'grandfathered', granted_at = created_at,
       granted_note = 'predates payment gating; access preserved by BUILD-PLATFORM-026'
 where granted_by is null;

alter table public.enrollments
  add constraint enrollments_granted_by_check
  check (granted_by is null or granted_by in
         ('payment','admin','complimentary','grandfathered','org_sponsor')) not valid;
alter table public.enrollments validate constraint enrollments_granted_by_check;

alter table public.enrollments
  add constraint enrollments_active_requires_grant
  check (status <> 'active' or granted_by is not null) not valid;
alter table public.enrollments validate constraint enrollments_active_requires_grant;

-- 5. profile identity + onboarding state
alter table public.profiles
  add column if not exists phone                   text,
  add column if not exists avatar_path             text,
  add column if not exists onboarding_completed_at timestamptz,
  add column if not exists onboarding_version      int not null default 1,
  add column if not exists onboarding_requested_at timestamptz,
  add column if not exists onboarding_requested_by uuid,
  add column if not exists onboarding_previous    jsonb,
  add column if not exists locale                  text,
  add column if not exists timezone                text;

-- 6. mark the 18 existing completions, so nobody is re-asked by accident
update public.profiles
   set onboarding_completed_at = coalesce(updated_at, now())
 where onboarding_data is not null and onboarding_data <> '{}'::jsonb
   and onboarding_completed_at is null;

-- 7. avatars bucket + policies (Part G)

commit;
```

**Two notes on step 6, both deliberate:** **the timestamp is `updated_at`, not `now()`** — it is the closest true record of when they finished, and using `now()` would claim today. **And `onboarding_version` stays `1` for everyone**, which is what makes the Part H re-ask fire on next sign-in **once** rather than for each profile as it is touched.

---

## PART L.1 — APPLIED AND VERIFIED

**Ledger version on the production project (`dqveqtiypwbgvwromfhd`): `20261104225141` / `platform_programme_identity_and_onboarding`.**

**The migration was present in `supabase_migrations.schema_migrations` when this pass began.** *This pass therefore verified it object by object rather than re-running it* — **a second application of the same DDL is not a safety measure, it is a chance to create a second `programmes` row or a second constraint name.**

**Measured after: every object the packet specifies exists, in the shape it specifies.**

| Object | Measured state |
|---|---|
| `programmes` | **2 rows** — `ai_governance` / live / `3747` min / `1000000` / `tax_rate` null · `fde` / locked / `7200` min / `1500000` / `tax_rate` null · both on tenant `3333…3333` |
| `programme_interest` | **0 rows**, RLS on, **3 policies** — insert own + programme not archived · select own · select all for admin |
| `payments` | **5 capture columns present** (`tax_cents`, `tax_rate`, `hsn_code`, `invoice_id`, `invoice_url`); **still 7 rows, none backfilled** |
| `enrollments.granted_by` | **15 `grandfathered`, 1 null** (`pending_payment`) — the null is correct and the CHECK permits it |
| `enrollments_active_requires_grant` | **present and `convalidated = true`** |
| `enrollments_granted_by_check` | **present and validated**, five permitted values |
| `profiles` | **9 columns present**; **18 of 20 rows have `onboarding_completed_at`**; **`onboarding_version` = 1 on all 20** (so the v2 re-ask is pending for everyone, as designed) |
| `storage.buckets` | **`avatars` — public, `2097152` byte limit, `image/jpeg|png|webp`**; `certificates` untouched |
| `storage.objects` | **4 policies for `avatars`** — public read · insert/update/delete inside `(storage.foldername(name))[1] = auth.uid()` |
| untouched counts | **payments 7 · consent_events 78 · enrollments 16 · profiles 20** — nothing added, nothing removed |

**The constraint was tested against a live row, not merely inspected:** an `update … set granted_by = null` on an `active` enrolment returns

```
23514: new row for relation "enrollments" violates check constraint "enrollments_active_requires_grant"
```

**That is acceptance check 4, passed by the database refusing the write. The update did not commit, and the row is unchanged.**

**One consequence worth stating plainly: `granted_by` is now the answer to "why does this person have access", and 15 rows answer `grandfathered`.** **A future report that counts `granted_by = 'payment'` will therefore return far fewer than the enrolment count — and that is the honest number, not a regression.**

## PART Q — HANDOVER: WHAT A SECOND AGENT ACTUALLY BUILT, AND WHAT IT LEFT

**Step 3 was written by an agent that hit a usage limit mid-run.** **Its work is in the working tree of `academy-api`, uncommitted, and `npm run build` (`tsc`) passes.** **What follows is read from its own transcript, not from the tree — treat it as a claim to verify, not a state to assume.**

### Q.1 — Believed done and proven at runtime

| Item | Evidence |
|---|---|
| The migration | applied; ledger `20261104225141`; verified object by object in Part L.1 |
| `src/config/fde-syllabus.ts` | 36 lessons / 5 strands / 7,200 min, with a construction-time assertion |
| `GET /v1/programmes/:slug` | returned `ai_governance` 25 lessons / 3,747 min and `fde` 36 / 7,200 |
| `GET /v1/programmes/:slug/syllabus` | F1…F5 with units; `Cache-Control: public, max-age=300` |
| `POST /v1/programmes/:slug/interest` | **201 then 200 with the same id** — idempotency held; test row deleted afterwards |
| unauthenticated gates | `/v1/profile`, `/v1/me/*` → 401; admin route → 403 for a student, 404 for a missing profile |
| `GET /v1/me/preferences`, `PUT /v1/me/preferences`, `GET /v1/me/billing`, `POST /v1/admin/users/:id/request-onboarding` | routes exist and mount |

### Q.2 — The four gaps that make parts of the above dead code

1. **`GET /v1/programmes` (the list) was never written.** The packet's endpoint 1. **Without it the catalogue still cannot be read from the database.**
2. **Nothing writes `profiles.avatar_path`, `phone`, `locale`, `timezone`.** The bucket, the four policies and the columns all exist; **there is no endpoint that stores a path, so an upload would be orphaned.**
3. **Nothing writes `onboarding_completed_at`, `onboarding_version` or `onboarding_previous`.** **`PUT /v1/profile` merges `onboarding_data` and stamps `updated_at`, nothing more** — so the wizard can never *complete*, and the v2 re-ask can never fire.
4. **`onboarding_required` ignores the version.** It compares `completed_at` with `requested_at` only, so **the "re-ask everyone once" ruling has no mechanism behind it.**

### Q.3 — The regression this packet created and has not yet closed

**`enrollments_active_requires_grant` now rejects any row that becomes `active` with a null `granted_by` (23514).** **Every existing code path that sets `enrollments.status = 'active'` — the payment webhook, the admin access actions — predates that constraint.** **The next successful payment will fail to activate.** **This is the single highest-stakes item in the handover, and it is a live risk, not a theoretical one.**

### Q.4 — Unproven

**`GET /v1/profile` returned no `id`, and `GET /v1/me/billing` returned `[]` for a user with two payment rows.** **Either the profile query was left malformed by the edit, or the test harness' minted token does not reproduce a real session.** **Both are cheap to distinguish and neither has been.** **A happy path that has only ever been seen to fail is not a happy path.**

### Q.5 — Not started

**The frontend `+ GST (₹X)` removal. It is the only change in this packet that quotes a number the company cannot charge.**

### Q.6 — The 0/0 result, resolved: the test was wrong

**The `GET /v1/profile` → no id and `GET /v1/me/billing` → `[]` findings in Q.4 were a harness artefact, and I produced them.**

**Measured on production under `SET LOCAL ROLE authenticated`:**

| Claim shape | `current_tenant_id()` | profiles | payments |
|---|---|---|---|
| `{"sub":…, "tenant_id":…}` — **what I supplied** | **null** | **0** | **0** |
| `{"sub":…, "app_metadata":{"tenant_id":…}}` | `3333…3333` | **1** | **7** |

**`current_tenant_id()` reads `request.jwt.claim.app_metadata.tenant_id`, then `user_metadata.tenant_id`, then `auth.jwt()->'app_metadata'->>'tenant_id'`.** **It never reads a top-level `tenant_id`.** **So my fixture published no tenant, every tenant-scoped policy failed closed, and the emptiness I reported was the emptiness of a session that did not exist.**

**The correct simulation, for every future probe:**

```sql
begin;
set local role authenticated;
select set_config('request.jwt.claims',
  '{"sub":"<user id>","app_metadata":{"tenant_id":"33333333-3333-4333-8333-333333333333"}}', true);
-- probe here
rollback;
```

**A claims fixture must mirror the function under test, not the convenience of the test.** **The RLS model was correct throughout, and the API branch was never blocked by a product fault.**

## PART R — STEPS 3 AND 4 ARE CLOSED; THE DEPLOY GATE THAT REPLACES THEM

### R.1 — What is proven

**`academy-api` `e2ecbb0` on `build-026-step3`, PR #15. `academy-frontend` `c32d64a`, PR #17.** **Both open, neither merged, neither deployed.**

| Check | Result |
|---|---|
| `/v1/profile` | **200** for admin and learner, with `onboarding_required` and the version |
| `/v1/me/billing` | **200**; `tax_minor` null, `invoice_url` null, pending rows labelled **Not completed** |
| `/v1/programmes` | **200**, two rows, `tax_rate` null on both |
| `/v1/programmes/fde/syllabus` | **200**, 36 lessons / 5 strands / 7,200 minutes |
| `POST /:slug/interest` | **201 then 200 with the same id**; test row deleted |
| constraint probe | **`23514`**, rolled back |
| preferences | **two appended rows, prior rows untouched** |
| onboarding POST | completed_at set, version 2, `onboarding_previous` holds the prior answers |

**Restoration verified independently after the run:** both test profiles are back at `onboarding_version` 1, `onboarding_previous` null, and their original `onboarding_completed_at`. **The test left the learner record as it found it.**

### R.2 — The one thing that must change before `r3` deploys

**Step 2c of the implementation makes `onboarding_required` true when `onboarding_version < 2`.** **All 20 profiles are at version 1.** **So on the day `r3` ships, eighteen learners are told they must answer onboarding again — and the frontend does not yet have a v2 wizard.**

**And the loop closes hard:** **the v1 wizard saves through `PUT /v1/profile`, which stamps neither `onboarding_completed_at` nor the version.** **A learner who dutifully re-answers remains `onboarding_required: true` and is asked again at the next session. Forever.**

**The fix is one constant, not a migration:**

> **Ship `r3` with `CURRENT_ONBOARDING_VERSION = 1`.**
> **Bump it to `2` in the same release that carries the v2 wizard.**
> **No data change, no schema change, and the re-ask ruling happens exactly once, when there is a wizard to answer it.**

**This is a deploy-ordering fact, not a code defect.** **The code is right; the calendar is wrong.**

### R.3 — What the test run left behind

**`consent_events` moved 78 → 80.** **One `personalization` withdraw and one grant, 285 ms apart, on the test student.** **Net state unchanged — the purpose is still granted — but the ledger is append-only by trigger, so the two rows are permanent and read as a learner who changed their mind twice in a quarter of a second.**

**Deleting them would be the worse fault: it would prove the ledger is not append-only.** **They stay, and they are recorded here so nobody later mistakes them for signal.**

### R.4 — What remains

| # | Step | Note |
|---|---|---|
| 1 | **Set `CURRENT_ONBOARDING_VERSION = 1`**, rebuild, amend PR #15 | **blocks the deploy** |
| 2 | **Re-baseline the API test suite against a migrated schema** | 24 of 325 fail on `42703` because the local DB predates the migration. **A red suite cannot distinguish new breakage from old** |
| 3 | Merge #15 and #17; deploy `r3` (api) then the frontend | order matters: the API first, or the frontend calls routes that do not exist |
| 4 | Frontend reads the catalogue and syllabus from `/v1/programmes` | step 6 |
| 5 | Onboarding v2 wizard | step 7 — **and the version bump rides with it** |
| 6 | Profile · Preferences · Billing screens | step 8 — **layout is the design workstream's** |

## PART S — MERGED, NOT DEPLOYED: THE STATE THE NEXT LANE INHERITS

### S.1 — Two repos, two different states

| Repo | main | The box |
|---|---|---|
| `academy-api` | **`8f26ea2`** — PR #15 merged | **`r2`. Does not know `/v1/programmes`, `/v1/me/*`, or the new profile fields** |
| `academy-frontend` | **behind PR #17** — the GST removal is `c32d64a`, still open | **`r12`** |
| `academy-platform` | unchanged since `a8a06df` | migration `20261104225141` **already applied** |

**The database is ahead of both services. The API is ahead of the frontend. Nothing is deployed.** **That ordering is fine — a schema that supports code which has not shipped is inert — and it must not be mistaken for "done".**

### S.2 — The constant is the reason `r3` is safe to deploy

**`CURRENT_ONBOARDING_VERSION = 1`.** **`onboarding_required` reads `false` for a version-1 profile.** **Verified: `GET /v1/profile` → `200`, `onboarding_required: false`, `onboarding_version: 1`.**

**The bump to `2` travels with the v2 wizard, not with this deploy.** **Nothing else in the API's behaviour depends on the number.**

### S.3 — Deploy order, and why it is not symmetric

1. **Merge #17 first, deploy neither, then:**
2. **Deploy the API (`r3`).** **It adds routes; nothing existing changes shape.** **The current frontend keeps working — it calls none of the new endpoints.**
3. **Verify the new routes live**, unauthenticated where that is meaningful: **`GET /v1/programmes` → 200 with two rows, one `live` and one `locked`; `/v1/programmes/fde/syllabus` → 200 with 36 lessons.** **These are public, so they prove the deploy without a token.**
4. **Deploy the frontend.** **It stops advertising `+ GST (₹1,800)`.**

**Reversing 2 and 3 breaks nothing today** — the frontend does not yet read `/v1/programmes`; **it still imports the constants file.** **The order matters from step 6 of this packet onward, when it does.**

### S.4 — Untracked files, classified by what they can be

**`academy-api` clean. `academy-platform` 1 untracked. `academy-frontend` 27 untracked. Zero modified tracked files.**

**Three possibilities, and only one of them is work:**

- **build output** (`dist/`, `dist-ssr/`, `.vite/`) → **`.gitignore`**
- **OS and editor debris** (`.DS_Store`, `*.local`) → **`.gitignore`**
- **source the GST change created** → **would mean `c32d64a` is incomplete**, because a removal should create no new files

**The platform repo's single entry is almost certainly `supabase/.temp/`, which holds `linked-project.json`.** **It must never be committed.** **If `.gitignore` does not already cover it, that is the only commit worth making in that repo today.**

## PART T — `r3` IS LIVE, AND IT CREATED THE CONDITION IT WAS BUILT TO REMOVE

### T.1 — Deployment record

| Fact | Value |
|---|---|
| Deployed commit | **`aa239d9a`** — the merge commit, and `/health` reports it |
| Previous `/health` sha | `9a715b95` (that is `r2`) |
| Rollback target | **`local/academy-api:r2`**, image `sha256:db08c5a3…` — **recorded before the rebuild** |
| Scope | **the API compose service only.** No migration, no frontend |
| Rollback needed | **no** |

**Proven live:** `/health` 200 reporting `aa239d9a` · **`GET /v1/programmes` 200, two rows (`ai_governance` live, `fde` locked), both `tax_rate: null`** · `/v1/programmes/fde/syllabus` 200 at **36 lessons / 5 strands / 7,200 minutes** · `/v1/programmes/nope` **404** · unauthenticated `/v1/me/billing` **401** · **`https://api.quintt.co.in/v1/programmes` 200 from the open internet** · authenticated `/v1/enrollments` **200, unchanged shape**.

**Data re-measured after the deploy and identical:** **programmes 2 · grandfathered 15 · profiles at version 1 = 20 · consent_events 80 · enrollments 16.** **A deploy that changes no row is a deploy that did what it said.**

**One weakness worth fixing while it is cheap:** **`local/academy-api:r2` exists only on that host.** **If the instance is ever replaced, the rollback goes with it.** **The durable fallback is the commit `9a715b95` plus the documented build command — which exists, but nobody has written it down as the procedure.** **A rollback plan that depends on a single unbacked local image is a plan with one failure mode already baked in.**

### T.2 — There are now two catalogues

**`/v1/programmes` is live and authoritative. `academy-frontend` still imports `CATALOGUE` from `src/lib/curriculum/programmes.ts`. Nothing reads the table yet.**

**This is not a bug; it is a fork in the road that stays harmless for roughly one edit.** **The original defect was never "the price is wrong" — it was "three surfaces disagree because a constants file is the only source."** **The table now exists so that a price can be changed in one place. Until the frontend reads it, a price change still has two places to go, and the day one of them is updated alone the platform has three opinions instead of two.**

**Therefore step 6 — the frontend reads the catalogue and syllabus from the API — is now the highest-value remaining item, above the account screens.** **It is also the smallest of the remaining items: two imports, one fetch, one fallback for the locked programme.**

### T.3 — The unauthenticated route made `N-421` real

**`programmes_read_all` is `using (status <> 'draft')`. The API route filters by slug and status. Neither has a tenant predicate.**

**With one tenant and no public URL, that was a note. With `https://api.quintt.co.in/v1/programmes` answering 200 to anyone, it is an exposure waiting for a second tenant.**

**The decision — global catalogue, or per-tenant catalogue — cannot be deferred quietly any longer.** **Whichever way it goes, it is one of:**

- **global:** keep the route public, **drop `tenant_id` from `programmes`**, and say in the schema that a programme is platform-wide;
- **per-tenant:** add `tenant_id = current_tenant_id()` to the policy **and** to the query, **and decide what an anonymous caller is supposed to see** — probably the single public tenant, or nothing.

**The wrong outcome is leaving it ambiguous, because the ambiguity is what makes a future tenant's catalogue readable by a stranger.**

### T.4 — What is left, in the order that now matters

| # | Item | Why this order |
|---|---|---|
| 1 | **Merge #17 and deploy the frontend** | **the site still advertises `+ GST (₹1,800)`** — the only customer-visible false statement left |
| 2 | **Step 6: read the catalogue from the API** | closes the two-catalogue window before it widens |
| 3 | **Onboarding v2 wizard, and `CURRENT_ONBOARDING_VERSION` → 2 in the same release** | the version bump is the wizard's release note, not a separate change |
| 4 | **Profile · Preferences · Billing screens** | layout is the design workstream's; the data is ready |
| 5 | **Re-baseline the API test suite on a migrated schema** | 24 of 325 fail on `42703`; a red suite cannot tell new breakage from old |
| 6 | **Decide `N-421`** | one decision, two ways to implement it |

## PART U — `r13` WAS RIGHT AND WENT BACK OUT

### U.1 — What the rollback actually proved

**`r12` is live. The `r13` image exists on the host and is inactive.** **PR #17 was merged as `f25a0c8` and the source checks passed before the build.**

| Page | `r13` | `r12` |
|---|---|---|
| `/programmes` | 200, **0** `GST` matches | 200, **4** matches |
| `/pricing` | 200, 0 matches | 200, 0 matches |
| `/programmes/fde/enrol` | 200, **0** matches | 200, **3** matches |
| dashboard | 200; FDE price present, **no GST** | 200; FDE price **with** `+ GST (₹2,700)` |

**The three public routes decide this question on their own: seven GST fragments became zero, and every route stayed up.** **That is the fix, verified against the served HTML rather than the source tree — which is the stronger of the two checks and the one that matters.**

**The rollback was triggered by the dashboard's AI Governance price being unavailable behind a `401`.** **That same `401` occurs on `r12`.** **So the triggering condition does not distinguish the build under test from the baseline**, and a rollback rule that fires on a check the baseline also fails is a rule that can never be satisfied.

**None of this is a criticism of the judgement — restoring a known-good build when a check fails is the right instinct, and it cost nothing.** **The point is narrower and worth stating plainly: the evidence that was discriminating said "ship", and the evidence that was not said "stop".**

### U.2 — The `401` is the real finding, and it is older than `r13`

**It appears on both builds, in an authenticated dashboard, on requests the page needs in order to render a price.** **The response body is `Missing or invalid Authorization header` — which is the sentence for "no token was sent", not "the token was rejected".**

**Two hypotheses, unequal in weight:**

1. **The harness had no valid session.** **Most likely.** **A headless check that navigates to `/dashboard` without completing a real sign-in will send no bearer token, and every authenticated route will answer exactly this way.**
2. **`r3` broke token validation.** **Weaker: `r3` touched no auth middleware and no JWT code.** **But it is testable and should be closed rather than assumed.**

**The question that settles it, and only a human can answer it in ten seconds:**

> **Open `https://learn.quintt.co.in` in a normal browser, sign in as a learner, and load `/dashboard`. Does the AI Governance price appear?**

- **If yes** — **the harness is the fault. Re-deploy `r13`.** **The dashboard check cannot be satisfied by an automated session that does not exist, and holding the GST removal behind it holds a false price live indefinitely.**
- **If no** — **the site has a live fault older than today's work, and it outranks the GST string.** **Then `r12` staying up is correct, and the `401` becomes the next packet.**

### U.3 — The provenance gap that made this rollback an act of archaeology

**`r12`'s source commit is not stamped in the image.** **The report attributes it to `4bf13cd2` by inference — the latest `main` commit shortly before the image was built.** **That is reasoning from a timestamp, not provenance from a build.**

**The API already does this correctly: `GIT_SHA` is supplied at build time, `/health` returns it, and the `r3` deploy could therefore state `aa239d9a` exactly.** **The frontend has no equivalent.**

**Consequence: every frontend rollback is now a guess about what you rolled back to.** **One build argument and one injected constant (`VITE_GIT_SHA`) rendered somewhere machine-readable — a footer comment, a `/build.json`, or an HTML meta tag — makes it permanent.**

**This is the highest value-per-minute item in the workstream, because it is the only one that improves every future incident rather than this one.**

### U.4 — What not to do next

- **Do not re-run the dashboard regression check the same way.** **It cannot pass without a session, and it failed identically twice.**
- **Do not roll `r13` back a second time on the same evidence.**
- **Do not "fix" the AI Governance price by hard-coding it.** **The price belongs to the API now; a constant in the component would recreate exactly the two-catalogue problem this packet exists to remove.**
- **Do not deploy `r13` together with step 6.** **One change per deploy is what made today's rollback clean.**

### U.5 — The provenance gap is closed

**`academy-frontend` PR #18 merged as `dd6432a9`.** **`VITE_GIT_SHA` is a Docker build argument, the publish workflow passes `GITHUB_SHA`, and the image emits a static `/build.json`.** **No visible UI, no new dependency.**

| Build | `/build.json` |
|---|---|
| test, `VITE_GIT_SHA=deadbeef` | `{"git_sha":"deadbeef"}` |
| main-based, real commit | `{"git_sha":"dd6432a9e527d7ec5b711683672d902217dcaabc"}` |

**Both directions proven: the variable reaches the build, and the build reports itself truthfully.** **`N-432` is closed.**

**Two caveats worth keeping:**

1. **`r12` predates the fix.** **The live image will answer `/build.json` with 404 until a build carrying this change is deployed.** **Absence of the file is not evidence of a wrong build — it is evidence of an old one.**
2. **The API's equivalent, `/health`'s `sha`, is now the pattern for both.** **Every future deploy should read its own build identity back and quote it** — **the API deploy did that with `aa239d9a` and it is why that deployment can be discussed without ambiguity.**

**This was the only change in the workstream that improves every future incident rather than the current one.** **A rollback no longer begins with archaeology.**

### U.6 — The state, stated once

**`r12` live. `r13` parked on the host. `/programmes` carries 4 `GST` matches; `/programmes/fde/enrol` carries 3.** **The fix exists, was measured against served HTML, and is inactive.**

**The gate is one question, and no automated check can answer it:**

> **Signed in as a learner, does `/dashboard` render the AI Governance price?**

- **Yes** → **re-deploy `r13` from the parked image.** **No rebuild. The dashboard 401 is the harness.**
- **No** → **`r12` stays and the 401 becomes the next packet.** **It is older than today's work and it outranks a GST string.**

**Every day the question stays open, the platform advertises ₹1,800 it will never charge, to every visitor, including companies who will later notice the invoice does not match.**

### U.7 — The screenshot is `r12`, and it confirms the count exactly

**Founder screenshot of `/programmes`, signed in as administrator.** **What is on the page:**

| Surface | Text |
|---|---|
| AI Governance card | `Rs 10,000 + GST (Rs 1,800)` |
| FDE card | `Rs 15,000 + GST (Rs 2,700)` |
| **Bundle card** | `Rs 15,000 + GST (Rs 2,700)` |
| Intro sentence | `Every price is shown before GST, with the tax stated separately.` |

**One sentence plus three price strings — the four `GST` matches the route grep reported.** **The measurement was a complete inventory, not an approximation.**

**It also shows something the grep could not: the claim is on the bundle card too.** **A visitor is told they are paying tax three times, and told about it in prose a fourth.** **Three SKUs, four assertions, none of them true until a GSTIN exists.**

### U.8 — Why this does not mean the fix failed

**The screenshot proves one thing: `r12` is still serving.** **That is precisely what the rollback left in place, and it is why the page looks unchanged.**

**`r13` exists on the host and was measured at zero `GST` matches on this page and on `/programmes/fde/enrol`, with every route at 200.** **It has never been activated.**

**Nor does the screenshot answer the dashboard question.** **`/programmes` renders without an authenticated API call, so a working session here says nothing about why `/dashboard` returned `401`.** **What it does establish: the browser session is valid — the shell shows the signed-in administrator — and the nav bar is present on this route.**

**The outstanding item is unchanged, and it is one action: activate the parked `r13` image.**

## PART V — THE ROLLBACK RULE IS NOW COSTING MORE THAN IT PROTECTS

### V.1 — Second activation, second proof, second rollback

| Fact | Value |
|---|---|
| Image | `local/academy-frontend:r13`, `sha256:03bf9506…`, created `2026-11-05 01:41:07 +05:30` |
| Source | the GST-removal tree, matching `f25a0c8` |
| Build | **none — the parked image was reused** |
| Rollback target | `r12` `sha256:6f84b8c1…`, recorded before activation |
| On `r13` | `/programmes` **0**, `/programmes/fde/enrol` **0**, `/pricing` **0**, all **200**, `/build.json` **404** (expected) |
| Founder, in a browser | **three cards, three prices, no GST wording, updated intro** |

**The GST removal has now been measured twice against served HTML and confirmed by eye once.** **There is no version of this that is still in doubt.**

### V.2 — What the rollback restored, and what it did not

**It restored `r12`. Therefore it restored `Rs 10,000 + GST (Rs 1,800)` — the exact string it was rolled back to prevent.**

**It did not restore a working dashboard.** **The dashboard's missing prices were already observed on `r12`, before `r13` existed.** **The defect is identical on both builds.**

**So the rollback had exactly one effect: it undid the only change that fixed something.**

### V.3 — The rule, restated so it can be applied

> **A check has discriminating power only if it passes on the baseline.**
> **If a check fails on both the candidate and the baseline, it has tested something older than the change, and it may not gate the change.**

**Applied here:** the route greps pass on the baseline, so they discriminate — and they say ship. The dashboard check fails on the baseline, so it does not discriminate — and it must not gate.

**This is not a loosening of standards.** **It is the difference between a gate and a trap.** **A gate stops bad changes; a trap stops all changes.**

### V.4 — The decision, and it is the founder's

**Recommended: keep `r13` live and treat the dashboard as a separate fault.**

**The argument, plainly:** **a learner who cannot see a price and a learner who sees a false price are both wrong, but only one of them can be fixed today.** **`r13` fixes the false price and cannot worsen the missing one — it changes a string and nothing else.**

**The counter-argument, fairly stated:** **if `r13` were somehow contributing to the dashboard failure, shipping it would compound the fault.** **That possibility is testable in one look at the browser console, and it should be closed before the decision rather than assumed away.**

### V.5 — What the dashboard fault actually is — and what nobody has measured

**Observed:** signed-in learner, `/dashboard` returns 200, AI Governance price does not render. **API calls report `Missing or invalid Authorization header`.**

**That sentence has three possible causes that look identical on the page and different in the console:**

1. **no `Authorization` header was attached** — the session token was not available to the fetch layer;
2. **a header was attached and rejected** — token expired, wrong audience, wrong issuer, wrong signing key after the `r3` swap;
3. **the request never left the browser** — CORS rejection, or a base URL that is not `api.quintt.co.in`.

**Also unmeasured: the blast radius.** **"Both dashboard prices do not render" does not say whether progress, enrolment status or the greeting rendered.** **If everything authenticated is empty, it is a session bug; if only the prices are empty, it is a data bug.**

**Both of those are one screenshot of the Network tab and Console away, and neither has been taken.**

## PART W — `r13` LIVE: THE GST CLAIM IS CLOSED

### W.1 — The deploy, and why no rollback was right

| Fact | Value |
|---|---|
| Image | `local/academy-frontend:r13`, `sha256:03bf9506…` — **matched exactly before activation** |
| Rollback target | `r12` `sha256:6f84b8c1…`, container `2672f77ef290…` — **recorded first** |
| Scope | **frontend container only.** API `r3` and Caddy untouched |
| `/programmes` | **200, 0 `GST`** |
| `/programmes/fde/enrol` | **200, 0 `GST`** |
| `/pricing` | **200, 0 `GST`** |
| `/build.json` | **404 — correct.** This image predates PR #18 |

**Founder screenshot:** **`Every price is shown in full.` · `Rs 10,000` · `Rs 15,000` · `Rs 15,000`.** **Four GST matches gone, three prices intact, no claim anywhere.**

**No rollback was performed, and it was the right call.** **Every rollback condition held: public routes 200, served HTML clean, no programme price missing.** **The dashboard was not a rollback condition, which is exactly the correction PART V argued for — and it took effect.**

**The founder's 4 November ruling is now fully implemented on every learner-facing surface.** **From this moment the platform quotes only prices it will actually charge.**

### W.2 — Why this took four deploys

**Worth naming, because it will recur:**

1. **`r13` built and verified, rolled back** on a dashboard check that also failed on `r12`.
2. **`r13` re-verified, rolled back again** on the same check.
3. **Third attempt:** activated, all conditions verified, **kept live.**

**The first two rollbacks were not errors of judgement — they applied a rule faithfully.** **The rule was the error: it treated a pre-existing defect as evidence about the change under test.** **Once the rule was corrected, the deploy took one attempt.**

**The lesson generalises to every future frontend deploy: state the rollback conditions *as a list of what must be true after*, not as "if any check fails, revert."** **Otherwise every unrelated fault becomes a veto.**

### W.3 — The dashboard, and the ask that has now been wrong twice

**Two failures of approach, both mine:**

1. **Asked for a headless check** that could never pass without a session — and it fired twice.
2. **Asked for the Network tab and a verbatim console trace**, which is a lot to request from a founder and was cancelled. **Reasonable to cancel.**

**What actually discriminates, in one screenshot:** **does `/dashboard` render the learner's own data — progress, enrolment status, the greeting — or is only the price missing?**

**And one inference that narrows it further before any evidence arrives:**

**The FDE price on the dashboard renders from `FDE_ENTRY` in `programmes.ts` — a static constant, not an API value.** **So a missing FDE price cannot be a data problem.** **Its absence means that section never reached render**, which points at an authenticated fetch failing before paint — **a session fault, not a price fault.**

**That does not identify the cause. It eliminates a class of cause, which is what the `401` text alone could not do.**

## PART M — Sequence

| # | Step | Repo | Gate |
|---|---|---|---|
| 1 | Migration applied via `create_migration`; **rename the file to the returned version** | platform | founder "go" |
| 2 | Verify: 2 programmes, 0 rows without `granted_by`, 2 constraints validated, 18 `onboarding_completed_at` | platform | 1 |
| 3 | API: `GET /programmes/:slug`, `/syllabus`, `POST /interest`, `GET/PUT /me/preferences`, `GET /me/billing`, `POST /admin/.../request-onboarding` | api | 2 |
| 4 | Frontend: **remove `+ GST (₹X)`** — one string per surface | frontend | independent |
| 5 | `r13` — the four edits from `BUILD-FE-025` Part II plus the GST removal | frontend | 4 |
| 6 | Frontend reads programmes and syllabus from the API instead of the constants file | frontend | 3 |
| 7 | Onboarding v2 wizard (Part H) | frontend | 3 |
| 8 | Profile, Preferences, Billing screens (**layout deferred to design**) | frontend | 3, 7 |

**Steps 1 and 2 are complete** (Part L.1). **Steps 3–8 remain.** **Step 4 does not wait on step 3.**

**Steps 3, 7 and 8's data are backend; steps 4–6 and 8's layout are rendering, and step 8's layout is the design workstream's.** **The backend half can finish before any design work starts, which is the order that was asked for.**

---

## PART N — Acceptance

| # | Check | Pass |
|---|---|---|
| 1 | `select count(*) from programmes` | **2**, `ai_governance` live / `fde` locked |
| 2 | `select count(*) from enrollments where status='active' and granted_by is null` | **0** |
| 3 | `select count(*), granted_by from enrollments group by 2` | **15 `grandfathered`**, 1 null (`pending_payment`) |
| 4 | Insert an `active` enrolment with no `granted_by` | **rejected by `enrollments_active_requires_grant`** |
| 5 | `select count(*) from profiles where onboarding_completed_at is not null` | **18** |
| 6 | `POST /v1/programmes/fde/interest` twice in a row | **one row**, `201` then `200` |
| 7 | `GET /v1/programmes/ai_governance/syllabus` | **25 lessons, 3747 minutes, 2 modules** |
| 8 | `GET /v1/programmes/fde/syllabus` | **36 lessons, 7200 minutes, 5 strands** |
| 9 | Upload a 2.5 MB jpeg to `avatars` | **rejected**; a 200 KB png **succeeds and loads publicly** |
| 10 | `PUT /v1/me/preferences` with `withdraw` on `programme_updates` | **a new `consent_events` row; the prior rows unchanged** |
| 11 | `GET /v1/me/billing` for the founder | 7 pending rows, **no tax line, no invoice link** |
| 12 | Admin requests onboarding for a test user | `onboarding_requested_at` set, **`onboarding_data` intact**, one `audit_log` row |
| 13 | Any learner-facing surface | **the string `+ GST` appears nowhere** |

---

## PART O — Hard constraints

- **Do not compute tax anywhere in this packet.** Capture the fields; charge nothing new.
- **Do not revoke access.** The backfill is a record of what already happened, not a gate on it.
- **Do not delete a `consent_events` row.** The table is append-only by trigger; honour it.
- **Do not store an avatar in `onboarding_data`.**
- **Do not invent programme copy.** `tagline`, `description`, `outcomes`, `requirements` stay null until authored.
- **Do not put a `bundle` value in `enrollments.program`.** The bundle is two enrolments (`BUILD-CATALOGUE-021` A.1).
- **Do not name the migration `0105`.** Timestamp, per `N-375`.
- **Do not carry a design decision into this packet.** Spacing, cards, breadcrumbs and accordions are the design workstream's, and it runs last.

---

## PART P — Deliberately out of scope, with the reason

| Item | Why |
|---|---|
| **Notification bell / notification centre** | **No events exist to show.** A bell with an empty drawer is a facade, and criterion 8 measures exactly that. **Preferences carries the opt-in today.** |
| **Invoice PDF generation** | **No GSTIN, so no lawful invoice.** The columns are ready; the document waits. |
| **Razorpay tax configuration** | **Founder action after registration.** Nothing in this packet assumes it. |
| **`FK modules.programme → programmes.slug`** | A cross-table constraint on a column added today, for no present gain. **Recorded as a follow-up.** |
| **Enforcing "`granted_by='payment'` implies a succeeded payment"** | Cross-table; belongs in the API and is recorded as a follow-up. |
| **Course-page layout, breadcrumbs, accordions, hero** | **The design workstream. Last, by instruction.** |
