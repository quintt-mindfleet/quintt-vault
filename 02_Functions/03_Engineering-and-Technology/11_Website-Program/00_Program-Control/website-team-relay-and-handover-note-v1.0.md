---
title: "Website Team Relay and Handover Note"
type: plan
status: draft
version: v1.0
last_updated: 2026-11-12
owner: "Anand Ganesan (Founder)"
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, pmopod, engineer]
related:
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[website-program-index-v1.0]]"
  - "[[website-funnel-and-data-requirements-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/website-team-relay-and-handover-note-v1.0.md"
tags: [website, relay, handover, rds, supabase, ses, requirements]
---

# Website Team Relay and Handover Note

## 1. What this is

A running note of **everything the website team (quintt-official-website, the sixth repo) needs
from the Academy platform work**, so nothing is lost while the frontend is being designed. The
website is **out of scope for the Academy build** — the Academy team does not touch it — but it
depends on three things we are changing: the database, the messaging vendor, and the identity
provider.

**The final handover is sent once the Academy frontend designs are complete.** Until then this
note is the accumulating list; it is not a handover itself.

## 2. Website-related requirements noted so far

### 2.1 Database — website DB moves to the Academy RDS instance

The Academy RDS instance (N-576, `ap-south-1`, one instance) will host the website database as
**a second database on the same instance** (ruling D33, Migration ADR §8.3). Two shapes:

- **Option A (default now):** website DB stays on the Supabase free tier while it is
  funneling-only — zero AWS cost.
- **Option B (when ready):** website DB moves to a second database on the Academy RDS instance —
  **storage-only cost (~$1–2/month)**, no extra compute.

The Academy team hands over: the second database, its credentials, its connection string, and the
`pg_dump`/`pg_restore` migration steps. The website team validates and executes. Keep the website
database **separate with its own credentials**; it must not see the Academy tables.

### 2.2 Website build defects (found by the read-only audit — deferred, not fixed here)

| Defect | Effect | Fix (website team executes) |
|---|---|---|
| Deployed Contact bundle has **empty `VITE_SUPABASE_URL`** | The contact form posts to the website origin at `/functions/v1/contact-submit` → **HTTP 406** `{"error":"Only HTML requests are supported here"}` — not a function proxy | Rebuild with `VITE_SUPABASE_URL` set to the website project URL |
| `VITE_SUPABASE_ANON_KEY` absent from **both** bundles | The `apikey`/`authorization` header branch is compiled away; requests carry no auth | Rebuild with `VITE_SUPABASE_ANON_KEY` set to the intended browser-safe key |
| Brochure bundle **hardcodes** `https://zhjwxamqeypgtvbvwcpd.supabase.co` | Hardcoded Supabase host baked into the bundle | Remove the hardcoded host; use the build variable |
| Brochure PDFs are **public by direct GET** (200, ~1.45 MB each) | Only the UI gates them; direct URL serves them | Add an access gate if the PDFs are not meant to be public |

Minimal fix set: rebuild with both `VITE_SUPABASE_URL` and `VITE_SUPABASE_ANON_KEY` set, plus a
defensive hardcoded fallback in the contact client.

### 2.3 Messaging — website email moves to Amazon SES

If the website contact form or notifications send email, they move from Resend to **Amazon SES**
(N-585). SES must be granted **production access** first (starts in sandbox). **WhatsApp is not an
AWS service** — it runs on Meta's Cloud API, so it stays a separate vendor.

### 2.4 Hosting — website home on S3 + CloudFront

The official website was on Fly and is down. Its static build goes to **S3 + CloudFront, ~$1/mo**
(N-580). This is the website team's own packet; it is outside the five-repo Academy relay.

## 3. Handover plan

1. **Now:** this note accumulates the website-related requirements.
2. **After the Academy frontend designs are complete:** send **one final handover** to the
   website team covering §2.1 (RDS second database + migration), §2.2 (build defects), §2.3
   (SES), and §2.4 (S3/CloudFront), with the connection details and migration steps.
3. The website team validates and executes. The Academy team does not deploy website changes.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-12 | Initial note. Records all website-related requirements found so far: RDS second database for the website DB (D33/§8.3), the four deferred website build defects from the read-only audit, SES for website email, and S3/CloudFront for the website home. Final handover deferred until the Academy frontend designs are complete. | AG via session |
