# Contact & Lead Database — Requirements

- file: `website-website-program/contact-and-lead-db-requirements-v1.0.md`
- version: v1.0 (draft for Founder review)
- status: DRAFT — authored 2026-12-14
- owner: Founder
- depends-on: `website-content-narrative-plan-v1.0.md` v2.7 (§11 rule 12 enterprise funnel · §3b brochure system)
- implements-when: **infra phase** (Founder ruling: AWS-hosted, discussion parked as W-14) · modal UX = design phase

## Scope

One data store — **two consumers** (W-14, single bucket):

1. **Contact form** — the site's single convergence (`/contact`, §11 rule 12)
2. **Brochure modal** — lead capture before PDF unlock (§3b)

Out of scope for this document: hosting provisioning, engine choice, schema DDL, modal visual design — infra/design phases. This document states *what must be true*, not how it is built.

## 1. Data captured

**Contact core (all intents):** name · email · organisation · role · intent (journey tag) · free-text "what you're trying to move forward" · source page + CTA param (`?intent=` value).

**Intent-specific fields (adaptive intake):**

| Intent | Additional fields |
|---|---|
| `fqp` / `cohort` | institution type (college/organisation), cohort size band |
| `studio-requirement` / `studio-agency` | requirement text (free text) |
| `distribution-operation` | operation description (free text) |
| `security-review` | questionnaire-handoff flag (link or file reference) |
| `campus-briefing` | briefing topic (free text) |
| `talk` / `evidence` / `enrol` | none beyond core |

**Brochure modal:** name · email · organisation · **audience type** (individual · college-government · college-private · organisation) → determines which of the four PDF variants unlocks.

## 2. Record requirements

Every submission stores: submission ID · timestamp · intent/journey · source page + `?intent=` param · captured field payload · consumer (`contact` | `brochure`) · brochure variant (when applicable) · unlock token/URL (brochure, single-use, expiring) · status (`new` → `contacted` → `qualified`/`closed` — workflow labels for follow-up, not analytics).

## 3. Behaviour

- **Contact submit:** record stored + notification raised (channel = **W-13 open fact**); success state = confirmation only — **no instant reply promise unless SLA published (W-13)**.
- **Brochure submit:** record stored → PDF access returned (delivery method = open fact below). Unlock must be tied to the stored lead (no bare public PDF URL).
- **Spam protection:** honeypot or equivalent on both forms; rate limiting per source.
- **No field may exceed its purpose** (§11 rule 12: light self-qualification — no budget, no unnecessary PII).

## 4. Compliance posture (DPDP-aligned — C18 current)

- **Consent/purpose line at every form:** states what the submission is used for (follow-up on the request; brochure delivery).
- **Purpose limitation:** contact records used for follow-up only; brochure leads for delivery + Academy follow-up.
- **Retention window:** defined at implementation (open fact below); deletion on request via the published `privacy@quintt.co.in` path (C29).
- Cookie/analytics notice on pages carrying forms (C29) — already a register item.

## 5. Access & security

- Read access = Founder + designated team only (role-based); **no public read, no client-side listing**.
- Encryption at rest and in transit (AWS defaults minimum); audit trail of access at implementation's discretion.
- Backups + export (CSV for follow-up) required.

## 6. Hosting (constraints, not choices)

- **AWS** — Founder ruling (W-14). Application data lives in `ap-south-1` (C23); DB region to confirm with infra (default same region).
- Engine/managed-service choice = infra phase. (Note: Supabase app is connected-but-off in this workspace — if considered later, it must satisfy the same requirements; AWS remains the stated default.)

## 7. Open facts (Founder / infra)

| # | Open fact | Owner |
|---|---|---|
| 1 | Notification channel for new submissions (inbox/CRM) + **published response SLA** (= W-13) | Founder |
| 2 | Brochure PDF delivery method (email link vs on-page unlock) | Founder (design phase input) |
| 3 | Retention window for submissions | Founder |
| 4 | Spam protection choice (honeypot vs captcha) | Infra |
| 5 | Engine + provisioning (RDS/Dynamo/other) | Infra |

## Acceptance (for this document)

- [ ] Founder reviews and promotes v1.0 → v1.1 approved (open facts 1–3 filled or explicitly deferred)
- [ ] Infra phase picks up §6–§7 as its input
- [ ] Design phase picks up §3 delivery behaviour for the modal UX
