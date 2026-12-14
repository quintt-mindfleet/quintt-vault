# Contact & Lead Database — Requirements

- file: `website-website-program/contact-and-lead-db-requirements-v1.0.md`
- version: v1.1 (field taxonomy approved; open facts pending)
- status: DRAFT — v1.0 authored 2026-12-14 · **v1.1 field taxonomy APPROVED by Founder 2026-12-14**
- owner: Founder
- depends-on: `website-content-narrative-plan-v1.0.md` v2.7 (§11 rule 12 enterprise funnel · §3b brochure system)
- implements-when: **infra phase** (Founder ruling: AWS-hosted, discussion parked as W-14) · modal UX = design phase

## Scope

One data store — **two consumers** (W-14, single bucket):

1. **Contact form** — the site's single convergence (`/contact`, §11 rule 12)
2. **Brochure modal** — lead capture before PDF unlock (§3b)

Out of scope for this document: hosting provisioning, engine choice, schema DDL, modal visual design — infra/design phases. This document states *what must be true*, not how it is built.

## 1. Data captured

**Field principles (Founder-approved 2026-12-14):**

- **Minimal required, rest optional** — required = the unlock friction ceiling; every other field is optional-but-one-tap.
- **Selection-based over typing** — prefilled dropdowns/multi-selects wherever possible; **every taxonomy ends with "Other (type)"** so it never traps a user.
- **Conditional display** — respondents see only their branch (student fields OR professional fields, never both).
- **Data minimisation (DPDP, C18):** every field carries a stated use (below); a field with no use does not enter the form. Consent line covers profile-based follow-up.
- **Capture now (Founder):** all qualifiers collected at capture for the brochure — taps are cheap, the PDF is the reward; the contact form adopts the same taxonomies.

### Brochure modal — B2C variant (Individual)

**Required (unlock set):** Name (text) · Email (text) · **Current state** (dropdown: Student · Working professional · Other)

**Optional qualifiers:**

| Field | Type | Options |
|---|---|---|
| Industry | dropdown | IT/ITES · BFSI · Manufacturing · Healthcare · Education · Government · Retail & E-commerce · Logistics & Supply chain · Consulting · Media & Telecom · Other (text) |
| Job profile / role | dropdown | Software/Engineering · Data & AI · Product · Operations · Sales & Marketing · Management · HR/People · Finance · Fresher/seeking role · Other (text) |
| Education level *(if Student)* | dropdown | UG · PG · PhD · Diploma/Certification |
| Field of study *(if Student)* | dropdown | CS/IT · Engineering (other) · Management · Science · Commerce/Finance · Arts/Humanities · Other (text) |
| Company name *(if Professional)* | text | **Optional** (the one intentional typing field — Founder) |
| Company size band *(if Professional)* | dropdown | 1–10 · 11–50 · 51–200 · 201–1000 · 1000+ |
| Programme interest | dropdown (multi allowed) | AG · FDE · Both / not sure |

### Brochure modal — College variant (government | private)

Institution name (text, required) · Department (dropdown: CSE/IT · ECE · Mechanical · Management · Science · Administration · Other) · Designation (dropdown: Faculty · HOD · Dean · Training & Placement · Admin · Other) · Student intake band (dropdown: <100 · 100–500 · 501–2000 · 2000+) · Programme interest (as above)

### Brochure modal — Organisation variant

Company name (text, required) · Industry (as B2C list) · Designation (dropdown: L&D/HR · Engineering manager · Department head · Executive · Other) · Trainee count band (dropdown: <10 · 10–25 · 26–100 · 100+) · Deployment timeline (dropdown: now · this quarter · exploring) · Programme interest (as above)

### Contact form

Core (all intents): name · email · organisation · role · intent (journey tag) · free-text "what you're trying to move forward" · source page + `?intent=` param. **Role/organisation/institution fields use the taxonomies above** (industry, designation, institution type, size bands — Founder: contact adopts the same selection-based treatment). Intent-specific fields (adaptive intake, plan §11 rule 12):

| Intent | Additional fields |
|---|---|
| `fqp` / `cohort` | institution type (college/organisation), cohort size band |
| `studio-requirement` / `studio-agency` | requirement text (free text) |
| `distribution-operation` | operation description (free text) |
| `security-review` | questionnaire-handoff flag (link or file reference) |
| `campus-briefing` | briefing topic (free text) |
| `talk` / `evidence` / `enrol` | none beyond core |

### Stated uses (DPDP purpose record)

Programme interest + current state → PDF variant routing + follow-up segment · industry/role/education → personalised follow-up and content · company size / trainee / intake bands → qualification · email → delivery + follow-up. No field ships without a use here.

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

- [x] Field taxonomy approved (v1.1, Founder 2026-12-14) — required set, option lists, conditional branches, capture-now, company-name-optional, contact-form adoption
- [ ] Full promotion to approved — open facts 1–3 filled or explicitly deferred (SLA channel, PDF delivery method, retention window)
- [ ] Infra phase picks up §6–§7 as its input
- [ ] Design phase picks up §3 delivery behaviour + §1 taxonomies for the modal UX

## Document change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-14 | Initial draft: scope (one store, two consumers), record schema, behaviour, DPDP posture, access/security, AWS constraints, 5 open facts. |
| v1.1 | 2026-12-14 | **Field taxonomy APPROVED (Founder):** minimal required set (name, email, current state) + optional selection-based qualifiers with full option lists for B2C / College / Organisation variants; conditional display; "Other (type)" escape on every dropdown; capture-now for brochure; company name optional; contact form adopts same taxonomies; stated-uses record added (DPDP). |
