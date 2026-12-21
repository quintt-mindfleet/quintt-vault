# Contact funnel — architecture v0.1

- status: DRAFT for Founder decision · supersedes `contact-and-lead-db-requirements-v1.0.md` v1.1 where the two differ
- scope: `/contact` and the brochure modal — one store, two consumers (unchanged)
- authority: plan §11 rule 12 · `C18` `C20` `C21` `C23` · `legal-pages-copy-v1.0.md`
- replaces: `W-14` "parked" — this is now a build, not a discussion

---

## 0. The shift

The old spec described **what the form captures**. This describes **what the system does with it** — which is the part that makes it enterprise-grade or not.

A lead that lands in an inbox and is read on Thursday is not a funnel. A lead that is stored, deduplicated, consented, routed, owned, SLA-tracked, audit-logged and erasable on request is.

---

## 1. One rule above all others

**Quintuple is the Data Fiduciary for site leads.** Not the Processor.

`/security` says: *institution = Data Fiduciary, Quintuple = Data Processor* — that is true for **customer learner data inside the products**. Site visit data is different: the person filling the form is the data principal, and Quintuple decides why and how that data is used. That makes Quintuple the Fiduciary for this flow, with the obligations that follow.

Both statements are true at once and they must never be conflated on either page.

---

## 2. Data model — nine tables

```
organisations     id · name_norm · domain · industry · size_band · institution_type
                  created_at · updated_at

contacts          id · email_norm (unique) · full_name · role · organisation_id
                  first_seen · last_seen · status(active|erased|suppressed)
                  consent_version · erasure_requested_at

submissions       id · contact_id · organisation_id
                  intent_key · intent_raw · source_page · source_param
                  payload (typed jsonb) · free_text
                  priority · queue · owner · state · created_at
                  first_response_at · closed_at · close_reason
                  idempotency_key (unique)

consent_events    id · contact_id · purpose · granted(bool) · notice_version
                  surface(form|brochure) · ip_hash · user_agent_hash · created_at
                  withdrawn_at

state_history     id · submission_id · from_state · to_state · actor · reason · created_at

routing_rules     intent_key · queue · priority · sla_minutes · notify_to

notifications     id · submission_id · channel · template · provider_id · status · sent_at

audit_log         id · actor · action · entity · entity_id · before · after · created_at

suppression       email_norm · reason(erasure|marketing_optout|complaint) · created_at
```

**Design notes**

- **`contacts` is keyed on normalised email, not on a submission.** The same buyer arriving from Studio and later from Security is one person with two submissions — that is the difference between a funnel and a spreadsheet.
- **`organisations` is keyed on email domain.** Nineteen people from one institution is one account with nineteen contacts.
- **`intent_raw` and `intent_key` are separate columns.** Pages have shipped three dialects (`?cta=`, `?intent=campus`, `?intent=campus-briefing`). Store what arrived, normalise to a canonical key, keep the history — never rewrite the URL.
- **`payload` is typed JSONB**, validated by a shared schema before write. Free text is a field, not a dumping ground.
- **`consent_events` is append-only.** Consent is an event, not a checkbox state. Withdrawal adds a row; nothing is updated in place.
- **`audit_log` is append-only too.** Who changed a state, when. This is what makes "records that hold" true rather than aspirational.
- **No file uploads in v1.** `security-review` takes a link or a file reference. This removes malware scanning, size limits and a whole class of DPDP exposure from the launch path.

---

## 3. Pipeline states

```
new → acknowledged → routed → in_conversation → qualified → proposal
                                                          → won
                                                          → lost
      any state → spam | duplicate | erased
```

Every transition writes `state_history` and, where a human did it, `audit_log`. `lost` requires a reason from a closed list — "no reason" is not an option, because a funnel that can't say why it lost can't be improved.

---

## 4. Routing and priority

| Intent | Queue | Priority | First response target |
|---|---|---|---|
| `security-review` | Founder | P1 | see OPEN-3 |
| `campus-briefing` | Founder | P1 | see OPEN-3 |
| `distribution-operation` | Founder | P1 | see OPEN-3 |
| `studio-requirement` | Founder | P2 | see OPEN-3 |
| `studio-agency` | Founder | P3 | see OPEN-3 |
| `cohort` / `fqp` | Programme | P2 | see OPEN-3 |
| `enrol` | Programme | P3 | see OPEN-3 |
| `evidence` | Founder | P2 | see OPEN-3 |
| `talk` | Founder | P3 | see OPEN-3 |

P1 means a notification that is hard to miss, not an email in a pile. Priority is set by `routing_rules`, not in code — a rule change must not need a deploy.

**The SLA is only published once it is measured.** The page promises nothing today. When `sla_minutes` is set and the timer has run for a month, the page can say what is actually true — and only then.

---

## 5. Compliance — DPDP, as it applies to this flow

1. **Notice before collection.** A short purpose notice on the form itself, linked to the Privacy Notice. Not a link alone.
2. **Consent is specific and per-purpose.** "Contact me about this enquiry" and "send me occasional updates" are **two separate, unticked** controls. Marketing consent is never bundled into a submission.
3. **Consent record** — notice version, timestamp, surface, hashed IP. Append-only. If we can't produce it, we didn't have it.
4. **Withdrawal is as easy as giving.** One link in every non-transactional email; withdrawal writes a `consent_events` row and a `suppression` row in the same transaction.
5. **Erasure** — a verified request sets `contacts.status = erased`, scrubs PII from `contacts` and `submissions.payload`, and keeps the `audit_log` row. Deleting the audit row would defeat its purpose; the audit row holds no PII.
6. **Grievance officer** must be named and reachable on the legal pages. This is a statutory requirement, not a nicety — and it's currently a gap.
7. **Retention** — submissions and contact records auto-purged after OPEN-4; audit rows retained; suppression rows retained indefinitely (they are the record of a refusal).
8. **No third-party analytics on the form.** No pixels, no session recording, no ad network. The page's own claims make that mandatory.
9. **Existing consent bar stands.** No second cookie banner appears because the form exists — one bar, sitewide.

---

## 6. Anti-abuse, without contradicting /security

Recommended: **self-hosted proof-of-work** challenge plus a honeypot field and per-IP rate limiting at the edge.

**Not recommended: reCAPTCHA or hCaptcha.** Both send visitor data to a third party for scoring. On a site that says *"never trained on your data"* and *"data separation"*, silently shipping Google a behavioural signal is a contradiction a procurement reviewer will find. If a managed challenge is chosen later, it goes in the Privacy Notice as a named processor and on `/security`'s CURRENT TODAY list.

SES handles transactional mail. Rate limit: 5 submissions per IP per hour, 3 per email per day, both configurable.

---

## 7. Internal visibility

**No custom admin UI in P0.** Two options, in order of preference:

1. **CRM as the workspace** (OPEN-2). The DB stays the system of record; the CRM is a synced view. Sales-shaped work happens where it belongs.
2. **A read-only internal route** behind SSO with a queue view and state transitions — only if no CRM is chosen.

Either way: no public admin path, no shared password, no PII in application logs.

---

## 8. Phasing

**P0 — launch blocking**
store · validation · normalisation · dedupe · consent capture · acknowledgement email · routing rules · queue visibility · retention job · audit log · erasure path · anti-abuse.

**P1 — the funnel proper**
CRM sync · SLA timers and breach alerting · priority escalation · state transitions with reasons · intent-alias normalisation across all shipped pages.

**P2 — measurement**
Internal dashboard: submissions by intent and week, time to first response p50/p90, conversion by intent, loss reasons. Internal only.

---

## 9. What this changes on other pages

- `/contact` row 9 becomes passable and the page becomes deployable.
- `/security` CURRENT TODAY can gain the funnel's real controls once built — but **not** as a claim until each is live and tested.
- The Privacy Notice needs the purpose list and the grievance officer named.
- Home's legacy `intent=` values stay as links; normalisation happens at the store, not the URL.

---

## 10. OPEN — Founder decisions required

| # | Question | Why it blocks |
|---|---|---|
| OPEN-1 | Where does the store live: Supabase (Mumbai) or AWS-native (RDS/Postgres in ap-south-1)? | Determines `C20` wording and the whole build |
| OPEN-2 | Is there a CRM from day one, or does the DB stand alone behind an internal queue view? | Determines P0 scope |
| OPEN-3 | What first-response target can actually be held, and who owns the queue? | The only number the page may ever publish |
| OPEN-4 | Retention window for submissions and contact records | Statutory + page copy |
| OPEN-5 | Who is the named grievance officer? | Statutory, published, currently missing |

---

## 11. DECIDED — Founder, this session

| # | Decision | Value |
|---|---|---|
| OPEN-1 | Store | **AWS-native** — Postgres in `ap-south-1`. No third-party processor for the authoritative store. |
| OPEN-2 | CRM | **HubSpot Free** — account created by Founder with Quintuple's official email. Workspace mirror only. |
| OPEN-3 | SLA | **Same business day.** Target tracked from day one; published only after measured for a month. |
| OPEN-4 | Retention | **12 months after last contact.** Resets on any new interaction. |
| OPEN-5 | Grievance officer | **Still open.** Statutory, published, unresolved. |

### The consequence of OPEN-2 that must not be lost

HubSpot Free is **US-hosted** — EU data residency is not offered on the free tier. So a mirror is not a preference, it is the only defensible design:

- **RDS in `ap-south-1` is the system of record.** Every submission, every consent event, every state transition lives there and only there.
- **HubSpot holds a working copy** of the fields needed to answer a lead, keyed on the same normalised email, with `qt_`-prefixed properties and a stable external id back to the RDS row.
- **Consent fields are read-only in HubSpot.** Our DB is authoritative; a CRM edit must never overwrite a consent record.
- **The Privacy Notice names HubSpot as a processor and discloses cross-border transfer.** The `/security` page's CURRENT TODAY list gains the mirror once it is live — not before.

**No HubSpot tracking script, no HubSpot forms, no HubSpot chat on the site.** A client-side HubSpot script would set cookies and ship visitor behaviour to a third party, contradicting "data separation" and the no-third-party-analytics rule in §5. HubSpot is back-office only; the public surface never loads it.

### Capability rule

**No HubSpot capability is load-bearing.** If the free tier lacks workflows, sequences, scoring or SLA automation — as it may — none of it matters: routing, priority, timers and escalation live in the RDS tables and the Lambda that writes them. HubSpot is where a human works the lead, not where the funnel runs.

---

## 12. HubSpot is temporary — configuration rules that follow

Founder: a custom CRM is already being built in-house. HubSpot is a **bridge**, not a destination. Four rules follow, and they make the eventual switch cheap:

1. **Nothing unique lives in HubSpot.** Every field mirrors an RDS column. Switching CRMs becomes re-pointing the mirror, not migrating data.
2. **Standard objects and properties wherever possible.** Custom properties only for `qt_` fields that have no standard equivalent. No custom objects (not on free tier anyway).
3. **Two pipelines, not one.** `Academy` (B2C learners — `enrol`) and `Enterprise` (institutions and organisations — `campus-briefing`, `studio-requirement`, `studio-agency`, `distribution-operation`, `security-review`, `cohort`, `fqp`, `evidence`, `talk`). Two buying motions, two shapes of follow-up.
4. **Never import learner records.** Academy learner data belongs to the platform, where Quintuple is a **Processor** under `C18`. Site leads are Quintuple's own **Fiduciary** obligation. Putting learner PII into a US-hosted CRM would breach the purpose limitation the Academy DPA depends on — and cannot be undone.

**Public-surface rule stands:** no HubSpot script, forms, chat or tracking on quintt.co.in.

---

## 13. Correction — one pipeline, not two

§12 rule 3 said two pipelines. **Superseded.** HubSpot Free provides **one deal pipeline**; a second requires an upgrade the bridge account does not need. Worse, HubSpot's onboarding proposed a six-stage **student enrolment** funnel — Enrollment Interest · Program Selected · Enrollment Started · Payment Pending · Closed Won · Closed Lost — which is the B2C motion wearing the institution's name.

**Corrected model — one pipeline, eight stages:**

```
New → Acknowledged → In conversation → Qualified → Proposal sent → Procurement / PO → Closed Won
                                                                                   → Closed Lost
```

- `Payment Pending` is deleted. Payment lives on the Academy platform; a CRM stage that waits on a payment gateway is a second source of truth for money.
- `Procurement / PO` is added. Institutional buyers go to legal and purchasing before signature; a funnel that jumps from proposal to won will report wins that haven't been signed.
- **B2C and B2B are separated by property, not by pipeline**: views filtered on `qt_intent` (`enrol` = learner, everything else = institution). This is what the single-pipeline limit actually costs, and it costs little.

**Loss reasons:** no budget · no fit · timing · chose competitor · unresponsive · duplicate. Required on every `Closed Lost`.

---

## 14. HubSpot onboarding — what was accepted, changed and refused

| Step | Offered | Decision | Why |
|---|---|---|---|
| 1 | Business description, audience | **Replaced** | Scraped the old live narrative; named no product |
| 2 | Six "first goal" options | **Track institutional deals** | The only one whose scaffold matches post-arrival work |
| 4 | 8 qualification properties | **Accepted** | Semantically right; 4 edits afterwards (dropdowns, dedupe) |
| 5 | 6-stage student enrolment funnel | **Edited** | Wrong buying motion; `Procurement / PO` added, `Payment Pending` deleted |
| 6 | 5-report sales dashboard | **Skipped** | No data yet; two reports need figures nobody agreed to |

**Dashboard reasoning.** `Deal closed totals vs goal` and `Sales forecast by deal stage` both require a target and deal amounts that do not exist. An empty chart is harmless; a chart against an invented goal becomes a number someone repeats in a meeting. The bridge account does not need to manufacture instrumentation — and since the custom CRM is coming, HubSpot dashboard work is throwaway.

**Instead — three saved views, thirty seconds each:**

1. `Needs first response` — stage `New` or `Acknowledged`, oldest first. This is the same-day SLA, made visible.
2. `Learner enquiries` — `qt_intent = enrol`.
3. `Institutional live` — stage `In conversation` or `Qualified`.

**Real reporting is built on the RDS data in P2**, where time-in-stage is a query rather than a widget: submissions by intent and week, time to first response p50/p90, conversion by intent, loss reasons.
