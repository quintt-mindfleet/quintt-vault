---
title: "BUILD-FE-037 — Corrections, /proof and /security"
type: build-packet
status: ready-to-relay
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[build-fe-036-implementation-review-v1.0]]"
  - "[[BUILD-FE-035-page-templates-and-first-route-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-037-corrections-and-evidence-pages-v1.0.md
tags: [website-program, build-packet, corrections, evidence]
---

# BUILD-FE-037 — Corrections, `/proof` and `/security`

**Paste this whole document into the repo-holding Arena account.**

Sections 1–4 are corrections and come first. Sections 5–6 are the evidence pages.

---

## 1. Commit first

FE-034 and FE-036 exist only in the worktree. Commit and push before touching anything else.

Two packets of work on disk and nothing in git is not a process detail — it is the difference between a recoverable mistake and a lost week.

---

## 2. Database corrections

Zero rows in `enquiries`, so both changes are free now.

```sql
-- C-2: pipeline state. Without this, every enquiry is indistinguishable.
alter table public.enquiries
  add column status text not null default 'new'
    check (status in ('new','contacted','qualified','enrolled','closed','spam'));

create index enquiries_status_idx on public.enquiries (status);
```

```sql
-- C-3: email normalisation.
create or replace function public.create_contact_submission(payload jsonb)
returns uuid
language plpgsql
security definer
set search_path = public
as $$
declare
  v_id uuid;
begin
  if payload is null or jsonb_typeof(payload) <> 'object' then
    raise exception 'payload must be an object' using errcode = '22023';
  end if;

  insert into public.enquiries (
    name, email, organisation, role, interest, message, source_route
  ) values (
    trim(payload->>'name'),
    lower(trim(payload->>'email')),          -- was missing lower()
    nullif(trim(payload->>'organisation'), ''),
    nullif(trim(payload->>'role'), ''),
    coalesce(nullif(trim(payload->>'interest'), ''), 'unspecified'),
    nullif(trim(payload->>'message'), ''),
    nullif(trim(payload->>'source_route'), '')
  )
  returning id into v_id;

  return v_id;
end;
$$;

revoke all on function public.create_contact_submission(jsonb) from public;
revoke all on function public.create_contact_submission(jsonb) from anon, authenticated;
grant execute on function public.create_contact_submission(jsonb) to service_role;
```

`consent_at` is **not** to be added. `created_at` is the consent timestamp — consent is a precondition of submission, and a second column holding the same instant is ceremony.

**C-4 — contract test.** The RPC returns `uuid` and the edge function wraps it into `{ ok, submissionId }`. That coupling is implicit in two places. Add a test that submits a fixture through the edge function and asserts the exact response shape. If either side drifts, the test fails instead of a user seeing a blank screen.

---

## 3. Delete the `/academy/programme` redirect

The route renders the page from `BUILD-FE-035` §4. That is not a preference.

**Enrol** sits in the header of every page and in the closing band of the home page. All of it points at `/academy/programme`. A 307 sends those visitors to an authentication screen having never been told the price, the structure, or why Stage 2 requires Stage 1.

Correct state:

| Element | Destination |
|---|---|
| `Enrol` in the header | `/academy/programme` |
| `Enrol` in the home closing band | `/academy/programme` |
| `Enrol` **on** `/academy/programme` | `learn.quintt.co.in` |
| Any redirect | none |

The page earns the enrolment; the learning platform takes it.

---

## 4. Implement the template layer

`BUILD-FE-035` §1–3, as written. Then migrate `/` and `/academy` onto `PageTemplate`, moving their content into `src/content/pages/home.ts` and `academy.ts`.

The home copy from `BUILD-FE-036` §2 is the copy — including the disclosure block. The implementation changed the page's containers, not its words, and the words are the part that was designed.

**The test for whether the template earns its place:** adding `/campus` in FE-038 must require zero new components and zero new layout decisions. If it needs either, this step was skipped.

---

## 5.`/proof` — archetype C

`src/content/pages/proof.ts`:

```ts
import type { PageContent } from "./types";

export const proof: PageContent = {
  archetype: "C",
  eyebrow: "Proof",
  headline: "Claims, and what stands behind each one.",
  dek: "This page is the audit trail for the rest of the site. Where something is not yet proven, it says so at the same type size as everything else.",
  evidence: [
    { value: "0", label: "Rows an anon key can read" },
    { value: "ap-south-1", label: "Data residency" },
    { value: "28", label: "Tests on this repository" },
    { value: "7 Nov 2026", label: "Last verified" },
  ],
  blocks: [
    {
      kind: "prose",
      surface: "inverse",
      eyebrow: "Demonstrated, not asserted",
      heading: "The refusal.",
      body: [
        "The marketing database holds prospect enquiries. The public key that ships to every browser in the world cannot read it. That is not a policy we wrote down; it is a permission the database refuses.",
        "On 7 November 2026, signed in as the anonymous role, this query was run against the live project:",
      ],
      notes: [],
    },
    {
      kind: "dense",
      caption: "Illustrative transcript — reproduced from the live project",
      head: ["Step", "Result"],
      rows: [
        ["SET ROLE anon", "accepted"],
        ["SELECT count(*) FROM public.enquiries", "42501 permission denied for table enquiries"],
        ["EXECUTE create_contact_submission(...)", "permission denied — service role only"],
        ["RLS policies on the table", "none — denied by default, not by rule"],
      ],
    },
    {
      kind: "spec",
      eyebrow: "What is proven",
      heading: "Each claim, and how it was checked.",
      rows: [
        { key: "Enquiries are unreadable by the anon key", value: "Role-level denial, tested 7 Nov 2026", note: "Not a policy — an absence of grant" },
        { key: "Data stays in India", value: "Project region ap-south-1", note: "Verified in project settings" },
        { key: "The write path works", value: "RPC invoked, row created, row deleted", note: "Verified end to end against the live project" },
        { key: "No tracking after page load", value: "One analytics beacon, first-party", note: "No Google, no Meta, no third-party script" },
      ],
    },
    {
      kind: "prose",
      surface: "panel",
      eyebrow: "What is not proven",
      heading: "The other column.",
      body: [
        "No institution has run a Quintuple system in production for a year. We have no outcome data, no renewal data, and no reference customer who will take your call.",
        "We have not been through a third-party security audit. We have not been through a DPDP assessment by an external assessor. Our own review of this website found 33 type errors in the codebase it inherits, and we have published that number rather than quietly clearing it.",
        "If you need a vendor with a case study and a SOC 2 report, we are not it yet, and we would rather you knew that in the first meeting than the third.",
      ],
    },
    {
      kind: "dense",
      eyebrow: "Framework coverage",
      heading: "What we build against, and how far it goes.",
      head: ["Framework", "Position", "Evidence available"],
      rows: [
        ["DPDP Act 2023", "Design constraint", "Data-flow map, consent record, residency confirmation"],
        ["NEP 2020", "Aligned", "Outcome mapping for Campus deployments"],
        ["NAAC", "Aligned", "Evidence pack structure"],
        ["EU AI Act", "Monitored", "No conformity claim made"],
        ["ISO 42001", "Not certified", "No audit performed"],
        ["SOC 2", "Not certified", "No audit performed"],
      ],
    },
  ],
  closing: {
    heading: "Ask us the hard question.",
    body: "The answer is on this page or it is on its way to being true.",
    action: "Talk to us",
    href: "/contact",
  },
};
```

**The `panel` surface is new usage but not a new component.** `PageTemplate` already accepts `surface: "panel"`; this is the first page that needs it. The "not proven" block must not be inverse — a dark panel reads as confident, and this block is the opposite of confident.

**Publishing "33 type errors" is deliberate.** Every vendor claims rigour. Almost none will put their own defect count on a public page. On a site whose entire proposition is *show your working*, a proof page that only lists victories reads as an advert, and the reader discounts it accordingly.

The `notes: []` on the first block is required by the type only if `kind` were `marginalia`; remove it and keep the block as `prose` — the transcript follows as its own block.

---

## 6.`/security` — archetype C, W4

`src/content/pages/security.ts`:

```ts
import type { PageContent } from "./types";

export const security: PageContent = {
  archetype: "C",
  eyebrow: "Security",
  headline: "Where the data lives, and who can reach it.",
  dek: "Written for the person who will be asked to approve this. No badge, no logo, no claim we have not tested.",
  evidence: [
    { value: "ap-south-1", label: "Region" },
    { value: "Deny", label: "RLS default" },
    { value: "0", label: "Third-party scripts" },
    { value: "TLS 1.2+", label: "In transit" },
  ],
  blocks: [
    {
      kind: "spec",
      eyebrow: "Controls",
      heading: "What is in place today.",
      rows: [
        { key: "Residency", value: "All website data in ap-south-1 (Mumbai)", note: "Supabase, India region" },
        { key: "Encryption at rest", value: "AES-256, provider-managed" },
        { key: "Encryption in transit", value: "TLS 1.2 minimum, HSTS with preload" },
        { key: "Access to enquiries", value: "Service role only; no human reads via the API" },
        { key: "Row-level security", value: "Enabled, zero policies — deny by default" },
        { key: "Backups", value: "Provider-managed daily, 7-day retention" },
        { key: "Monitoring", value: "Request logs retained 7 days" },
        { key: "Disclosure", value: "security@quintt.co.in, acknowledged in 2 working days" },
      ],
    },
    {
      kind: "prose",
      surface: "inverse",
      eyebrow: "Data separation",
      heading: "The marketing site is not the product.",
      body: [
        "This website has one database, and it holds enquiries. Name, email, organisation, what you asked about, and what you wrote.",
        "It does not hold learner records, assessment data, institutional data, or anything belonging to a client. Those live in separate AWS accounts under separate controls, and the marketing site has no credential that can reach them.",
        "The separation is structural rather than procedural. There is no configuration in which this site's key opens that door.",
      ],
    },
    {
      kind: "prose",
      eyebrow: "DPDP",
      heading: "Our position, stated plainly.",
      body: [
        "For website enquiries Quintuple is the data fiduciary: we decide why the data is collected and how long it is kept. For client deployments Quintuple is a processor acting on written instructions.",
        "We collect the minimum needed to reply. We do not sell it, we do not enrich it from third parties, and we do not use it to train models.",
        "Retention for enquiries is 24 months from last contact, then deletion. A request to delete is honoured within 30 days by writing to legal@quintt.co.in.",
      ],
    },
    {
      kind: "prose",
      eyebrow: "Disclosure",
      heading: "If you find something.",
      body: [
        "Write to security@quintt.co.in with enough detail to reproduce it. We will acknowledge within two working days and tell you what we intend to do.",
        "We do not offer a bounty. We do not pursue researchers who act in good faith, report privately, and give us time to fix what they find.",
        "We will credit you on this page if you want to be credited, and we will not if you do not.",
      ],
    },
  ],
  closing: {
    heading: "Need this in a form procurement can file?",
    body: "Ask, and you will get a document with the same claims and the same caveats.",
    action: "Contact us",
    href: "/contact",
  },
};
```

**Every row here must be true before it ships.** `security@quintt.co.in`, the backup retention, the log retention and the 2-day acknowledgement are operational commitments, not page copy. If any is not yet operating, change the row to what is true or remove it — a security page that overstates is worse than no security page, because it converts a gap into a misrepresentation.

---

## 7. Definition of done

- Work committed and pushed.
- `status` column exists; `email` stored lowercase — verify with one row, then delete it.
- Contract test asserts `{ ok: true, submissionId }` from the edge function.
- `/academy/programme` renders, 200 not 307, and its Enrol button reaches `learn.quintt.co.in`.
- `/` and `/academy` render through `PageTemplate`; their copy lives in `src/content/pages/`.
- `/proof` and `/security` return 200.
- `/proof` carries exactly one inverse body block and one panel block.
- Every operational claim on `/security` confirmed by whoever owns it.
- Type baseline: **33 or lower**, none in new files.
- Anon key present in the deployment environment; browser-to-function hop verified and reported.

---

## 8. Remaining

| Packet | Contents |
|---|---|
| **FE-038** | `/campus`, `/distribution`, `/studio`, `/contact` — four routes, zero new components |
| **FE-039** | `/about`, `/careers`, eight legal pages, the five 301s, `llms.txt`, JSON-LD |
| **FE-040** | Umami, dependency triage, asset pruning, performance, release identifier |
