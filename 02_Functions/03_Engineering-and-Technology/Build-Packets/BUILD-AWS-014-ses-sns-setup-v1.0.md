---
title: "BUILD-AWS-014 — SES + SNS Setup: email and OTP live before the RDS cutover"
type: sop
status: living
version: v1.1
last_updated: 2026-11-12
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-api
changes_repository: true
estimated_minutes: 240
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-AWS-014-ses-sns-setup-v1.0.md"
tags: [build-packet, aws, ses, sns, otp, email, supabase-decommission, resend-replacement]
related:
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Frontend-Completion-Plan-v1.0]]"
  - "[[BUILD-AWS-013-event-deploy-v1.0]]"
---

# BUILD-AWS-014 — SES + SNS Setup

**RUNS ON: mac — AWS console + Wix DNS, founder-executed.**
**Account `486208158119`, region `ap-south-1` (Mumbai), same region as the box.**

**Why this first.** The Founder ruled (2026-11-12) that SES + SNS land **before** the RDS
cutover (N-576), so that email and OTP are already working when Supabase Auth and Resend are
decommissioned in the same event. The migration then removes the last two third-party
dependencies without a gap.

**What this replaces.** Resend (transactional email) → **Amazon SES**. Supabase OTP (phone
verification) → **Amazon SNS**.

**What this does NOT touch.** The database, the tutor, Cognito user-pool creation (N-584), and
the frontend. It is messaging infrastructure only.

---

## 0 — Scope

| Item | State |
|---|---|
| SES production access | requested (long pole) |
| SES domain + DKIM verification | pending DNS |
| SNS OTP topic + Lambda + DynamoDB | to build |
| India sender ID + DLT | requested (longest pole) |
| academy-api integration (SES client, OTP endpoints) | to build |
| RDS / DB / tutor | untouched |

---

## 1 — Cost (ap-south-1, verify against the console)

| Item | Approx $/month |
|---|---|
| SES — ~10k emails | ~$1 |
| SNS SMS to India — per message | ~$0.06–0.10 (varies); budget per OTP request |
| DynamoDB OTP table | ~$0 (on-demand, tiny) |
| Lambda | $0 (free tier) |

SES is effectively free at this volume. **SNS India SMS is the only real variable cost** — it is
charged per message, so rate-limit the OTP requests.

---

## 2 — The two long poles (start these first)

These are approvals and registrations, not engineering. **Begin them before anything else.**

1. **SES production access.** Without it the account is in **sandbox** — SES sends only to
   verified addresses. Request it in the console (§3.1); approval can take up to ~24 hours.
2. **SNS India sender ID + TRAI DLT.** India A2P SMS requires a registered sender ID and DLT
   compliance. This is a multi-day registration, not a console click. **Start it first** and
   verify the exact current process with AWS Support.

Plus **DNS propagation** for the SES domain (§3.2) — add the records at Wix and allow time.

---

## 3 — SES (replaces Resend)

### 3.1 Request production access
Console → **Amazon SES** → left nav **Account dashboard** → **Request production access**.
Provide: business justification, the website URL (`learn.quintt.co.in`), how you will comply with
anti-spam rules, and a contact. Record the request date; it is the gate for §3.7.

### 3.2 Verify the sending domain
Console → **Identity management** → **Domain identities** → **Create domain identity** → enter
`learn.quintt.co.in` (or `quintt.co.in`).
- SES returns a **TXT record** to prove ownership.
- **DNS is at Wix** (the domain does not use Route 53). Add the TXT record in the **Wix DNS
  manager** → DNS settings → custom records.
- Wait for propagation, then click **Verify**.

### 3.3 Easy DKIM (recommended)
On the same domain page → **Set up Easy DKIM** → SES returns **three CNAME records**. Add them at
Wix. DKIM signing improves deliverability and is required for good inbox placement.

### 3.4 From address
Send from a verified identity, e.g. **`no-reply@learn.quintt.co.in`**, with a **Reply-To** of
`support@quintt.co.in`. (Verify the address if you do not verify the whole domain.)

### 3.5 Configuration set + event tracking
Create a **configuration set** (e.g. `academy-transactional`). Add an **event destination** to
CloudWatch (or SNS) for **send / bounce / complaint** so bounces are visible and the account
suppression list stays healthy.

### 3.6 IAM for the API box
The `academy-api` container needs permission to send. Add to its instance role (or the role the
container assumes):

```
ses:SendEmail, ses:SendRawEmail
resource: arn:aws:ses:ap-south-1:486208158119:identity/<your-domain>
```

Scope the resource to the verified identity — never `ses:*` on `*`.

### 3.7 Test
- **Sandbox (before approval):** send only to a verified address.
- **After approval:** send to a real external address and confirm delivery.

---

## 4 — SNS (replaces Supabase OTP) — **NOT A PRIORITY**

**Founder ruling (2026-11-12): SMS/OTP is NOT a priority; email verification is.** Set this up in
parallel but let it wait until email and auth are done.

### 4.1 Create the OTP topic
Console → **Amazon SNS** → **Topics** → **Create topic** → name **`academy-otp-sms`**, type
**Standard**, region `ap-south-1`. Copy its ARN.

### 4.2 India sender ID + DLT (start first)
Console → **Amazon SNS** → **SMS** → **Sender IDs** → request a sender ID. **India requires TRAI
DLT registration** for A2P SMS. Confirm the current process and lead time with AWS Support. This
is the longest single item in the packet.

### 4.3 OTP generation + storage
Create a Lambda (`academy-otp`) that, given a phone number:
1. generates a **6-digit code**,
2. writes it to a **DynamoDB** table `otp_codes` — PK `phone_number`, plus `code`,
   `expires_at`, `attempts` — with **TTL = 600 s**,
3. publishes an SMS to the `academy-otp-sms` topic.

**Pattern note.** Cognito's built-in phone verification also sends over SNS (N-584). Two
options: (a) reuse Cognito's phone verification, or (b) this custom flow for full control of the
onboarding screen. **Recommend (b)** — the Founder wants a specific onboarding flow where the
mobile number is verified before the account is created.

### 4.4 OTP API (academy-api)
- `POST /v1/otp/request` `{ phone }` → generate + send.
- `POST /v1/otp/verify` `{ phone, code }` → verify and consume.
- **Rate-limit:** max 3 requests per phone per hour (a simple DynamoDB count or the table itself).

### 4.5 IAM
- `sns:Publish` on the topic ARN.
- DynamoDB `PutItem` / `GetItem` / `DeleteItem` / `UpdateItem` on `otp_codes`.

### 4.6 Test
Subscribe **your own Indian number** to the topic, trigger a request, confirm the SMS arrives,
then hit `/v1/otp/verify` with the code (accepts) and with a wrong code (rejects).

---

## 5 — academy-api integration checklist

- Replace the **Resend** client with an SES client (`@aws-sdk/client-sesv2` `SendEmail`, or
  Nodemailer + the `ses` transport).
- Env: `SES_REGION=ap-south-1`, `SES_FROM_ADDRESS=no-reply@learn.quintt.co.in`,
  `SNS_OTP_TOPIC_ARN`, `DYNAMODB_OTP_TABLE=otp_codes`, `OTP_TTL_SECONDS=600`.
- Remove the Resend keys/env from the compose env and the secrets manager.
- The OTP endpoints are consumed by the frontend later (onboarding screen) — no frontend change
  in this packet.

---

## 6 — Sequencing

| When | Action |
|---|---|
| Now | Request **SES production access**; add the SES TXT + DKIM records at Wix; create **SES SMTP credentials** |
| Then (priority) | Verify domain + DKIM; flip **Supabase Auth SMTP → SES** and decommission Resend (N-588) |
| Later | SNS OTP topic + Lambda + table (N-586 — **not a priority**) |
| Before RDS cutover (N-576) | SES green (test email delivered to a real address) |

---

## 7 — Acceptance (verification)

- **SES:** production access **APPROVED**; domain **VERIFIED**; DKIM records **3/3**; a test
  email delivered to a non-verified external address.
- **SNS:** sender ID registered / DLT approved; an OTP SMS delivered to a real Indian number;
  `/v1/otp/verify` accepts the correct code and rejects a wrong one.
- **API:** the Resend client is removed; a send-email path returns `202`; the Resend env vars
  are gone from the compose env.

---

## 8 — What this does NOT do

- No RDS, no database migration (that is N-576).
- No Cognito user-pool creation (N-584) — the OTP flow is independent of it.
- No frontend changes — the OTP endpoints are wired into the onboarding screen later.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-12 | **SMS deprioritized; SMTP credentials added.** Founder ruling: SES (email verification) is the priority; SNS SMS/OTP is NOT a priority. §4 marked not-a-priority; §6 sequencing reordered (SES now → Supabase Auth SMTP → SES → SNS later); added **SES SMTP credentials** as a deliverable (needed for the Supabase Auth SMTP flip, N-588). | AG via session |
| v1.0 | 2026-11-12 | Initial packet. SES + SNS land before the RDS cutover (Founder ruling). SES: production access, domain + Easy DKIM verification at Wix DNS, From address, configuration set, scoped IAM, test. SNS: OTP topic, India sender ID + TRAI DLT (longest pole), OTP Lambda + DynamoDB with TTL, `/v1/otp/request` + `/v1/otp/verify`, rate limit, IAM, test. academy-api integration checklist and acceptance criteria. | AG via session |
