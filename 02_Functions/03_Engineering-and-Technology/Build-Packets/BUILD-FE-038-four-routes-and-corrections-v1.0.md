---
title: "BUILD-FE-038 — Corrections, and the Four Remaining Product Routes"
type: build-packet
status: ready-to-relay
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[build-fe-037-implementation-review-v1.0]]"
  - "[[BUILD-FE-037-corrections-and-evidence-pages-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/Build-Packets/BUILD-FE-038-four-routes-and-corrections-v1.0.md
tags: [website-program, build-packet, routes]
---

# BUILD-FE-038 — Corrections, and the Four Remaining Product Routes

**Paste this whole document into the repo-holding Arena account.**

Section 1 is same-day and urgent. Sections 2–5 are four routes, all content data, **no new components**.

---

## 1. Same-day corrections

### 1.1 Deploy the function, or relax the check

The RPC requires `consent`. The deployed edge function is **version 1** and does not send it. Every call to the deployed function today returns a 500.

Deploy v2 from the repository now. If deployment is blocked, relax the check until it is not:

```sql
create or replace function public.create_contact_submission(payload jsonb)
returns uuid language plpgsql security definer set search_path to ''
as $$
declare
  recent_count bigint;
  created_id uuid;
begin
  if payload is null or pg_catalog.jsonb_typeof(payload) <> 'object' then
    raise exception 'invalid_contact_payload' using errcode = '22023';
  end if;

  -- TEMPORARY: consent optional until edge function v2 is deployed.
  -- Remove this block the moment v2 is live.
  if payload->'consent' is distinct from 'true'::jsonb then
    raise warning 'contact submission without consent — pre-v2 client';
  end if;

  perform pg_catalog.pg_advisory_xact_lock(42136, 60);
  select pg_catalog.count(*) into recent_count
    from public.enquiries
   where created_at >= pg_catalog.now() - interval '60 seconds';
  if recent_count >= 60 then
    raise exception 'rate_limited' using errcode = 'P0001';
  end if;

  insert into public.enquiries (
    name, email, organisation, role, interest, message, source_route
  ) values (
    pg_catalog.btrim(payload->>'name'),
    pg_catalog.lower(pg_catalog.btrim(payload->>'email')),
    nullif(pg_catalog.btrim(payload->>'organisation'), ''),
    nullif(pg_catalog.btrim(payload->>'role'), ''),
    coalesce(nullif(pg_catalog.btrim(payload->>'interest'), ''), 'unspecified'),
    nullif(pg_catalog.btrim(payload->>'message'), ''),
    nullif(pg_catalog.btrim(payload->>'source_route'), '')
  )
  returning id into created_id;

  return created_id;
end;
$$;
```

Leave a `-- TEMPORARY` marker in the file and a line in the commit message. A temporary relaxation that nobody can find later becomes permanent by accident.

### 1.2 Constraint corrections

```sql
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

**Then mirror every constraint in the client**, so the database is never the first thing to tell a visitor they are wrong. The form currently treats message as optional against a `NOT NULL` column with a 20-character minimum — that is an unexplained failure screen, and it is the kind of bug that looks like the site is broken.

### 1.3 Restore the price

`/academy/programme` currently says to ask for pricing. Publish it:

| | |
|---|---|
| Stage 1 | **₹10,000** |
| Stage 2 | ₹7,500 incremental |
| Both stages | **₹17,500** |

Individual programme pricing is public by decision. Institutional pricing — Campus, Distribution, Studio — is on request. Restore the pricing spec block from `BUILD-FE-036` §2, and keep the refund row as "per the refund policy" with no formula and no timing.

### 1.4 Test count drift

`/proof`'s evidence rail says 28 tests; the suite is 31. Either update it or make the rail state something that will not drift. Prefer the number — it is checkable, and checkable is the point of the page — but it must be updated whenever the suite changes, which is a maintenance obligation, not a one-off edit.

---

## 2.`/campus` — archetype B, W4

`src/content/pages/campus.ts`:

```ts
import type { PageContent } from "./types";

export const campus: PageContent = {
  archetype: "B",
  eyebrow: "Campus",
  headline: "Deployed in one department, or not deployed at all.",
  dek: "A pilot is how an institution finds out whether this works. It is also the only honest way to buy it.",
  primaryCta: { label: "Discuss a pilot", href: "/contact" },
  evidence: [
    { value: "6", label: "Institutional functions" },
    { value: "Aggregate", label: "Only, by design" },
    { value: "DPDP", label: "Processor position" },
    { value: "ap-south-1", label: "Region" },
  ],
  blocks: [
    {
      kind: "prose",
      eyebrow: "The problem",
      heading: "Institution-wide rollouts fail quietly.",
      body: [
        "A platform bought for an entire institution is approved by a committee, deployed by an IT team, and abandoned by the second semester because the first department never got it working.",
        "We do not sell institution-wide deployments as a first step. One department, one cohort, one term. If it does not work there, you have lost a term rather than a budget cycle.",
      ],
    },
    {
      kind: "dense",
      eyebrow: "Functions",
      heading: "What an institution actually gets.",
      caption: "State is stated, not implied",
      head: ["Function", "For", "State"],
      rows: [
        ["Cohort analytics", "Department heads", "Live"],
        ["Assessment integrity", "Examination cell", "Live"],
        ["Curriculum mapping", "Academic council", "In build"],
        ["Institutional reporting", "IQAC and accreditation", "Designed"],
        ["Delegated administration", "Departments, scoped", "Designed"],
        ["Cross-institution benchmarking", "Leadership", "Designed"],
      ],
    },
    {
      kind: "split",
      eyebrow: "Scope",
      heading: "Department and institution see different things.",
      body: [
        "A department head sees how their own cohort is progressing. The institution sees aggregates across departments and never a learner's individual record.",
        "That boundary is not a permission somebody can grant themselves. The aggregation happens upstream of the access check, so there is no query an administrator can write to reach the individual row.",
      ],
      aside: [
        { key: "Department", value: "Own cohort, own faculty" },
        { key: "Institution", value: "Aggregates only" },
        { key: "Never", value: "An individual record" },
        { key: "Enforced", value: "At the data layer" },
      ],
    },
    {
      kind: "prose",
      surface: "inverse",
      eyebrow: "What we will not claim",
      heading: "Four of the six functions are not built.",
      body: [
        "They are designed, which means there is a specification and an engineer who can build them. It does not mean they run.",
        "A pilot today covers cohort analytics and assessment integrity. If your requirement is cross-institution benchmarking, the honest answer is that we are not ready and you should not wait for us.",
        "We would rather lose the conversation at this point than have it at the point where a term's data is already in the system.",
      ],
    },
    {
      kind: "spec",
      eyebrow: "Compliance",
      heading: "What the platform is built against.",
      rows: [
        { key: "DPDP Act", value: "Processor, under written instruction", note: "Sub-processor register available" },
        { key: "NEP 2020", value: "Outcome-based credit structure" },
        { key: "NAAC", value: "Evidence collection by criterion" },
        { key: "UGC", value: "Programme and assessment norms" },
        { key: "Residency", value: "All learner data in ap-south-1" },
      ],
    },
  ],
  closing: {
    heading: "Start with one department.",
    body: "One cohort, one term, a written scope. If it works, you will know why.",
    action: "Discuss a pilot",
    href: "/contact",
  },
};
```

---

## 3.`/distribution` — archetype B, W3

`src/content/pages/distribution.ts`:

```ts
import type { PageContent } from "./types";

export const distribution: PageContent = {
  archetype: "B",
  eyebrow: "Distribution",
  headline: "Software for distributors who answer to someone.",
  dek: "Production-ready, one prior deployment, no live tenants. That is the whole status line, and it is on this page for a reason.",
  primaryCta: { label: "Talk to us", href: "/contact" },
  evidence: [
    { value: "Production-ready", label: "Code state" },
    { value: "1", label: "Prior customer" },
    { value: "0", label: "Live tenants" },
    { value: "₹1.5L", label: "Revenue to date" },
  ],
  blocks: [
    {
      kind: "prose",
      eyebrow: "The problem",
      heading: "Field operations run on WhatsApp and goodwill.",
      body: [
        "A distributor with fifteen field staff and three hundred retailers knows what happened last month, approximately. Orders arrive by phone, credit is tracked in one person's head, and the reconciliation takes four days at month end.",
        "The software sold to them is either an enterprise ERP priced for a company ten times their size, or a spreadsheet with a database behind it that nobody maintains.",
      ],
    },
    {
      kind: "split",
      eyebrow: "What it does",
      heading: "Order, credit and route, in one record.",
      body: [
        "Orders are captured at the retailer, priced against a rate card the distributor controls, and settled against a credit limit that is enforced rather than remembered.",
        "Every action is attributed to a person and reconstructable afterwards, which matters the first time an outstanding is disputed and both sides are certain.",
      ],
      aside: [
        { key: "Orders", value: "Captured in field, priced on rate card" },
        { key: "Credit", value: "Enforced against a limit" },
        { key: "Routes", value: "Planned and recorded" },
        { key: "Audit", value: "Every action attributed" },
      ],
    },
    {
      kind: "prose",
      eyebrow: "The story",
      heading: "One deployment, then a decision.",
      body: [
        "It was built for a single distributor, funded by that engagement, and earned ₹1.5 lakh before the second conversation about selling it had happened.",
        "That is a small number. It is also a real number, from a real operator, with real money — which is more than most products at this stage can say.",
        "We have not sold it twice. Until we have, this page will not describe it as validated.",
      ],
    },
    {
      kind: "prose",
      surface: "panel",
      eyebrow: "Status",
      heading: "Stated plainly.",
      body: [
        "Production-ready code, one prior deployment, zero live tenants. The first customer ran it inside their own operation rather than as a hosted tenant, so a multi-tenant deployment has not been tested under load.",
        "If you need a reference site using it today, we will introduce you to the one that exists and let them tell you what they think. We will not summarise it for you.",
      ],
    },
  ],
  closing: {
    heading: "See whether your operation fits.",
    body: "Fifteen field staff is roughly the point where this stops being a spreadsheet problem.",
    action: "Talk to us",
    href: "/contact",
  },
};
```

---

## 4.`/studio` — archetype B, W2

`src/content/pages/studio.ts`:

```ts
import type { PageContent } from "./types";

export const studio: PageContent = {
  archetype: "B",
  eyebrow: "Studio",
  headline: "We build it, we rescue it, then we leave.",
  dek: "Studio funds the work that becomes the product. It is not the product, and it is not consulting.",
  primaryCta: { label: "Talk to us", href: "/contact" },
  blocks: [
    {
      kind: "prose",
      eyebrow: "Positioning",
      heading: "Three kinds of work, one standard.",
      body: [
        "Studio takes engagements where the outcome is a system that runs, governed the same way everything else we ship is governed. It exists to fund product development and to keep our engineers close to real constraints.",
        "We are not an agency. We do not take work we cannot staff with people who will still be here at the end, and we do not take work whose only output is a document.",
      ],
    },
    {
      kind: "spec",
      eyebrow: "Engagements",
      heading: "Build, rescue, extend.",
      rows: [
        { key: "Build", value: "A system from a defined problem", note: "Fixed scope, fixed price, running software at the end" },
        { key: "Rescue", value: "A system that has stopped working", note: "Assessment first; we will tell you if it should be rewritten" },
        { key: "Extend", value: "A working system that needs a capability", note: "Scoped against the existing architecture, not around it" },
      ],
    },
    {
      kind: "split",
      eyebrow: "Terms",
      heading: "IP and payment, before the first line of code.",
      body: [
        "Work product belongs to the client on final payment. Our pre-existing components remain ours, licensed to the client perpetually and without royalty.",
        "Payment is staged against milestones, and each milestone is something that runs rather than something that is described. If a milestone is a document, it is not a milestone.",
      ],
      aside: [
        { key: "IP", value: "Client owns work product on final payment" },
        { key: "Our components", value: "Perpetual licence, no royalty" },
        { key: "Payment", value: "Staged against running milestones" },
        { key: "Minimum", value: "Scoped per engagement" },
      ],
    },
  ],
  closing: {
    heading: "Tell us what is broken.",
    body: "If it cannot be fixed economically, we will say so before taking the engagement.",
    action: "Talk to us",
    href: "/contact",
  },
};
```

**Studio is W2.** Three body blocks, no proof block, one CTA. Resist adding a fourth.

---

## 5.`/contact` — archetype E, W1

`src/content/pages/contact.ts`:

```ts
import type { PageContent } from "./types";

export const contact: PageContent = {
  archetype: "E",
  eyebrow: "Contact",
  headline: "One conversation.",
  dek: "Tell us what you are trying to do. If we are the wrong people for it, you will hear that in the first reply rather than the third.",
  blocks: [],
  closing: {
    heading: "Prefer email?",
    body: "legal@quintt.co.in reaches a person. Grievances go to Karthick Saravanan, Legal Officer.",
    action: "Read the grievance policy",
    href: "/grievance",
  },
};
```

Archetype E ignores `blocks` — the hero and the form are the page. The form component from `BUILD-FE-036` §4.4 renders beneath the hero; nothing else goes here.

**`/contact` is W1.** No evidence rail, no product grid, no FAQ. A conversion page that offers options is a page that offers exits.

---

## 6. Definition of done

- Deployed edge function and database agree — verified by one real submission through the deployed endpoint.
- `message` and `source_route` nullable; email regex and `interest` enum in place; all mirrored in client validation.
- ₹10,000 / ₹17,500 visible on `/academy/programme`.
- `/campus`, `/distribution`, `/studio`, `/contact` return 200.
- **Zero new components.** If any of these four needed one, the template is wrong and it should be fixed rather than worked around.
- Each page's inverse count within limit, non-adjacent; no two consecutive blocks share a rhythm.
- Every claim on these four pages traces to a claim-register row. The `₹1.5L` on `/distribution` and the `1 prior customer` are ratified; if either changes, the page changes the same day.
- Build, lint, tests pass; type diagnostics at or below 33.

---

## 7. What remains after this

| Packet | Contents |
|---|---|
| **FE-039** | `/about`, `/careers`, the eight legal pages, the five 301s, `llms.txt`, JSON-LD consolidation |
| **FE-040** | Umami implementation, dependency triage (7 critical), `public/` pruning (12.3 MB unreferenced), release identifier, performance pass |

After FE-040 the site is complete: 21 routes, one funnel, no legacy paths, no fake success states.
