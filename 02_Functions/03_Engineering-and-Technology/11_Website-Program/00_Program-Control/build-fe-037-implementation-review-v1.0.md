---
title: "BUILD-FE-037 Implementation Review"
type: verification-record
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-037-corrections-and-evidence-pages-v1.0]]"
  - "[[build-fe-036-implementation-review-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/build-fe-037-implementation-review-v1.0.md
tags: [website-program, review, verification]
---

# BUILD-FE-037 Implementation Review

Returned 7 November 2026. Live repo `ea1ab7d`, PR #3 merged to `main`.

---

## 1. Accepted, and better than specified in three places

The build account improved on the packet rather than transcribing it. That is the behaviour I want, and the three improvements are real:

| Improvement | Why it is better |
|---|---|
| `SET search_path TO ''` with fully-qualified `pg_catalog.` calls | Hardened against `search_path` injection. My version set `search_path = public`, which is safe but weaker |
| Rate limiter moved **into the RPC**, guarded by `pg_advisory_xact_lock` | My version counted in the edge function, where concurrent calls race past the cap. This is race-safe and lives where the write happens |
| Consent enforced at the database layer | A client bug cannot bypass it. The right place for a legal precondition |

Also accepted:

- Template implemented; `/` and `/academy` migrated; content in `src/content/pages/`.
- `/academy/programme` restored as a page. Enrol on the page → `learn.quintt.co.in`; header and home CTA → the page. Correct.
- `status` column with an enum check.
- Contract test asserting `{ ok: true, submissionId }`.
- Proof content test enforcing one inverse and one panel block.
- 31 tests, lint and build pass; 33 type diagnostics, none in new files.

## 2. Independently verified

| Check | Result |
|---|---|
| `enquiries` row count | **0** — test fixture cleaned up, as reported |
| Email normalisation | `TEST@Example.Invalid` stored as `test@example.invalid` ✓ |
| Consent enforced | RPC raises `22023 consent_required` when absent ✓ |
| Valid submission | Row created with `status: new` ✓, then deleted ✓ |
| anon / authenticated | `42501 permission denied` ✓ |

**The write path works end to end at the database layer.** What remains unproven is the browser→function hop, which needs the anon key in a deployment environment.

---

## 3. Defects

### D-8 — A breaking contract is live, and the caller is not deployed

**This is the urgent one.**

The RPC now requires `consent`. The edge function is **version 1, ACTIVE** — the updated source is in the repo, not deployed. Any request reaching the deployed function today calls the new RPC without `consent` and receives `22023`, which the function surfaces as a 500.

Live traffic is probably unaffected only because the production site still points at `adbmjmkguhzcaxjeldxq`. That is luck, not design.

**Rule, and it applies to every future database change on this programme: never land a breaking RPC contract before the caller is deployed.** Either migrate and deploy in one step, or make the change backward-compatible for a window — accept a missing `consent` with a default of `false` and log it, then tighten once the client is out.

**Immediate action:** deploy edge function v2, or temporarily relax the consent check. Do not leave the deployed function and the deployed schema disagreeing.

### D-4 — `message` is required, with an undisclosed 20-character minimum

Applied constraint: `char_length(btrim(message)) >= 20 and <= 5000`, `NOT NULL`. The packet said optional, ≤4000.

The form treats message as optional. A visitor who submits without one — or writes "Call me" — gets a database error and a generic failure screen, with no idea why.

A 20-character minimum on a contact message is also a conversion tax. Someone with a one-line question is a real lead.

**Fix:** make `message` nullable with no minimum. Let the form *invite* detail rather than demand it.

### D-5 — `source_route` is required

Any client that omits it — a deep link, a form variant, a future embed — fails. Should be nullable: it is diagnostic metadata, not a required field.

### D-6 — Email has no format validation

Applied: `char_length(email) between 3 and 320`. That accepts `abc`, `a@`, and `@.`.

The regex from the specification was dropped. Format validation belongs in the database as well as the client, because it is the check that survives a client bug.

### D-7 — `interest` is free text, not an enum

Applied: `char_length(btrim(interest)) between 2 and 120`. Any two characters pass.

The form's select sends fixed values, so this works by convention. But the console groups by `interest`, and a crafted call or a client regression storing `zz` breaks that grouping silently. Restore the enum.

```sql
-- D-4, D-5, D-6, D-7
alter table public.enquiries
  drop constraint if exists enquiries_message_check,
  drop constraint if exists enquiries_source_route_check,
  drop constraint if exists enquiries_email_check,
  drop constraint if exists enquiries_interest_check;

alter table public.enquiries
  alter column message drop not null,
  alter column source_route drop not null,
  add constraint enquiries_message_check
    check (message is null or char_length(btrim(message)) <= 5000),
  add constraint enquiries_email_check
    check (
      char_length(email) between 5 and 254
      and email ~* '^[^@[:space:]]+@[^@[:space:]]+\.[^@[:space:]]+$'
    ),
  add constraint enquiries_interest_check
    check (interest in ('academy','campus','distribution','studio','fde','other','unspecified'));
```

Email constraints on existing rows: the table has zero rows, so `email` can be validated without a backfill. If it ever needs a backfill, do it before adding the constraint, not after.

### D-9 — Pricing was removed from `/academy/programme`

The page now directs visitors to ask for current pricing. The build account had no access to the vault, so it declined to invent a number — **the correct instinct, applied to the wrong fact.**

Pricing is a ratified decision, not an unknown: **₹10,000 for Stage 1, ₹17,500 for both stages, published.** Institutional pricing is on request; individual programme pricing is public by ruling.

**Fix:** restore the figures from `BUILD-FE-036` §2's pricing block. A page that hides a price it has already decided to publish does not read as cautious — it reads as evasive, on a site whose entire argument is candour.

### D-10 — Security commitments

"Unverified security-operation commitments are disclosed rather than asserted" — acceptable, but the wording matters. A hedged row must read as deliberate:

> **Backups** — Provider-managed daily. Retention confirmation pending.

Not:

> **Backups** — Managed, subject to confirmation.

The first tells the reader you know exactly what is unconfirmed. The second tells them you are unsure. Same facts, different competence.

---

## 4. Corrections required

| # | Correction |
|---|---|
| C-1 | Deploy edge function v2, or relax the consent check. Do not leave schema and function disagreeing |
| C-2 | Relax `message`; make `source_route` nullable; restore the email regex and the `interest` enum |
| C-3 | Restore ₹10,000 / ₹17,500 on `/academy/programme` |
| C-4 | Mirror every database constraint in client validation, so no constraint is the first thing to tell a user they are wrong |
| C-5 | Anon key in the deployment environment; verify the browser→function hop |

C-1 is same-day. The rest are in `BUILD-FE-038`.
