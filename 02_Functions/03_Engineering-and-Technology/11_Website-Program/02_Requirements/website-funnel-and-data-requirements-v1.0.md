---
title: "Website Funnel and Data Requirements"
type: system-document
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, salespod, supportpod]
related:
  - "[[website-requirements-specification-v1.0]]"
  - "[[Business-Sales-and-GTM-Blueprint-v1.0]]"
  - "[[Platform-Architecture-ADR-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-funnel-and-data-requirements-v1.0.md
tags: [funnel, supabase, schema, rls, consent]
---

# 14 — Funnel and Data Requirements

**Quintuple Technology Private Limited**
Version v1.0 · 7 November 2026 · **Authority: what must be stored, and how**

Governed by D-DATA-01…07 and D-FUNNEL-01…04.

---

## 1. Architecture

```
                    ┌──────────────────────────────┐
   Visitor ────────►│  Website (AWS: CloudFront+S3) │
                    └───────────────┬──────────────┘
                                    │ HTTPS POST (no keys in browser)
                                    ▼
                    ┌──────────────────────────────┐
                    │ Edge Function: enquiry-submit │  rate-limit · honeypot
                    │              (verify Turnstile)│  consent · SLA stamp
                    └───────────────┬──────────────┘
                                    ▼
                    ┌──────────────────────────────┐
                    │  NEW Supabase project         │
                    │  (marketing data only)        │
                    └───────────────┬──────────────┘
                                    │ nightly pull (read-only)
                    ┌───────────────▼──────────────┐
                    │  Academy project (AWS/RDS)    │  ← never written to
                    └──────────────────────────────┘
```

**Hard constraint (D-DATA-01):** this database contains no learner, assessment, certificate or child data. Ever. It is enforceable by policy, not convention: no table may reference a learner identity.

## 2. Why a new project

The existing project exposes an anonymous key to every visitor's browser and holds 45 users, 7 payments, certificates and 1,153 corpus chunks. RLS holds, but the entire product surface then depends on every policy being correct forever. A separate project confines any abuse of that public key to marketing data.

## 3. Schema

### 3.1 `enquiries` — the lead record

| Column | Type | Notes |
|---|---|---|
| `id` | uuid pk | `gen_random_uuid()` |
| `created_at` | timestamptz | default `now()` |
| `audience` | text | `b2b` \| `b2g` \| `b2c` — constraint |
| `intent` | text | `demo` \| `briefing` \| `pilot` \| `requirement` \| `enrol_question` |
| `product` | text | `academy` \| `campus` \| `distribution` \| `studio` |
| `name`, `email`, `phone`, `org_name`, `role`, `message` | text | `email` required |
| `person_key` | text | `hmac_sha256(normalise(email))` — never null |
| `source` | text | `organic` \| `direct` \| `referral` \| `ai_engine` \| `campaign` \| `chatbot` |
| `utm` | jsonb | all utm_* + referrer + landing path |
| `consent_event_id` | uuid | FK → `consent_events`, not null |
| `status` | text | derived: see §5 |
| `owner_id` | uuid | FK → `staff`, nullable |
| `sla_due_at` | timestamptz | stamped at insert from `sla_policies` |
| `first_response_at` | timestamptz | set on first outbound event |

### 3.2 `enquiry_events` — append-only history

| Column | Type | Notes |
|---|---|---|
| `id` | bigserial pk | |
| `enquiry_id` | uuid | FK |
| `event_type` | text | see §6 |
| `actor_id` | uuid | nullable |
| `actor_type` | text | `human` \| `kaniyan` \| `system` |
| `payload` | jsonb | free-form |
| `created_at` | timestamptz | |

**No UPDATE or DELETE grants. Ever.** Status is derived, history is immutable. This mirrors the append-only ledger the products use — the funnel should obey the same discipline the product sells.

### 3.3 `assignments`

`enquiry_id`, `user_id`, `role` (`owner` \| `watcher`), `assigned_at`, `assigned_by`. Many-to-many: this is what makes "appoint as many users as I want" true (D-FUNNEL-02).

### 3.4 `consent_events`

`id`, `person_key`, `purpose` (`marketing_followup` \| `analytics` \| `product_comms`), `granted` bool, `policy_version`, `surface`, `created_at`.
Append-only. Withdrawal is a new row, never a mutation.

### 3.5 `funnel_events` — B2C journey

`id`, `session_id`, `person_key` (nullable pre-signup), `event` (`programme_viewed`, `pricing_viewed`, `enrol_clicked`, `signup_started`, `checkout_started`, `payment_succeeded`), `product`, `properties` jsonb, `created_at`.
B2C has no enquiry — it has a journey. The loss mode is abandonment, not a lost email.

### 3.6 `sla_policies`

`audience`, `intent`, `first_response_minutes`, `cadence_days[]`. Seeded:
- b2b/demo → 240 min, cadence `[1,3,7,14,21,30]`
- b2g/briefing → 480 min
- b2c/* → no human SLA

### 3.7 `staff`

Console users only. `id`, `email`, `name`, `role` (`admin` \| `responder` \| `watcher`), `active`.
Auth exists **only** for staff — the website has no end-user auth (D-DATA-04).

### 3.8 `rate_limits`

`key` (ip hash + form id), `window_start`, `count`. Enforced in the edge function.

### 3.9 P1 tables

`kaniyan_conversations`, `kaniyan_messages`, `kaniyan_corpus`, `fact_enrolments` (imported, read-only), `dpdpa_consents`.

## 4. Row-level security

| Table | anon | authenticated (staff) |
|---|---|---|
| `enquiries` | **no access** — insert via edge function only (service role) | select/update per role |
| `enquiry_events` | none | insert/select; **no update/delete** |
| `assignments` | none | full per role |
| `consent_events` | insert via edge function only | select |
| `funnel_events` | insert via edge function only | select |
| `sla_policies` | none | select |
| `staff` | none | select (admin: full) |

**Launch acceptance test (must be performed, not assumed):** with the anon key, attempt `select * from enquiries` → must return zero rows / permission denied. Record the result in the launch checklist.

## 5. Enquiry lifecycle

Derived from the latest event, never stored as truth:

```
captured → notified → assigned → contacted → qualified → demo_booked
        → proposed → won | lost | snoozed
```

`status` column is a materialised convenience; `enquiry_events` is authoritative. If they disagree, events win.

## 6. Event taxonomy

`captured`, `notified`, `assigned`, `reassigned`, `viewed`, `contacted`, `qualified`, `disqualified`, `demo_booked`, `demo_completed`, `proposed`, `won`, `lost`, `snoozed`, `sla_breached`, `consent_withdrawn`.

## 7. Edge functions

| Function | Trigger | Responsibilities |
|---|---|---|
| `enquiry-submit` | form POST | Turnstile verify → rate limit → consent row → enquiry row → SLA stamp → event `captured` → notify → event `notified` |
| `kaniyan-chat` (P1) | widget | retrieve from corpus → answer with citations or abstain → log conversation |
| `export-receiver` (P1) | scheduled | HMAC-verified upsert into `fact_enrolments` |

**Rule:** the browser never holds a service-role key. All writes go through edge functions.

## 8. Identity and cross-project linkage

```
person_key = HMAC-SHA256( lower(trim(email)), SERVER_SIDE_KEY )
```
Same key material in both projects; key held in secrets, never in code or the browser. This permits end-to-end attribution without moving an email address between databases.

**Add `person_key` to the Academy project's `enrollments` and `payments` before it is populated.** Retrofitting later means back-filling against data that cannot be joined.

## 9. Anti-abuse

Honeypot field · Cloudflare Turnstile · per-IP rate limit (5/hour, 20/day) · email domain sanity check · duplicate suppression within 10 minutes on `(person_key, intent)` · WAF rules at the edge.

## 10. Analytics

Privacy-first (D-SEO-02): Plausible or Umami, self-hosted or EU/India region, no cookies by default, no cross-site tracking, no personal data. Server-side funnel events remain the system of record for conversion. Attribution via `utm` captured at land, stored on the enquiry — not inferred later.

## 11. Retention

| Data | Retention | Basis |
|---|---|---|
| `enquiries` + `enquiry_events` | 24 months from last activity | Legitimate pursuit of a business relationship |
| `consent_events` | 7 years | Proof of consent |
| `funnel_events` | 90 days, then aggregate | Minimisation |
| `kaniyan_*` transcripts | 90 days, then delete | Minimisation |
| Withdrawn consent | purge within 30 days | DPDP erasure |

Retention must be **enforced by a scheduled job**, not documented as an intention.

## 12. Console requirements (P1)

Minimum viable: list with filters (status, audience, owner, SLA state) · detail view with full event timeline · assign/reassign · log a response · change status · export CSV.
Built as a **read model over events** — no business logic in the UI, so the console can be replaced without touching data.

## 13. Launch-scope decision

**At launch:** `enquiries`, `enquiry_events`, `consent_events`, `funnel_events`, `rate_limits`, `sla_policies` + `enquiry-submit` + notification + the anon-key refusal test.

**After launch:** everything else. A complete funnel in three days is not achievable; a funnel that loses nothing is.
