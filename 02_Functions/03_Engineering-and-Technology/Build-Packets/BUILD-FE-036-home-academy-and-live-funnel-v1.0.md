---
title: "BUILD-FE-036 — The Home Page, /academy, and the Live Funnel"
type: build-packet
status: ready-to-relay
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-035-page-templates-and-first-route-v1.0]]"
  - "[[website-content-and-claim-register-v1.0]]"
  - "[[website-funnel-and-data-requirements-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-036-home-academy-and-live-funnel-v1.0.md
tags: [website-program, build-packet, pages, funnel]
---

# BUILD-FE-036 — The Home Page, `/academy`, and the Live Funnel

**Paste this whole document into the repo-holding Arena account.**

This packet delivers the front door, the programme's parent page, and the thing the whole site exists to do: a contact form that writes to the website database and cannot lie about it.

At the end of it, the funnel is live end to end.

---

## 1. Two additions to the renderer

The home page is archetype **A** and needs one thing `PageTemplate` does not yet do: a right column in the hero, at W4–W5 only.

In `types.ts`, add to `PageContent`:

```ts
  heroAside?: { label: string; rows: SpecRow[] };
```

In `PageTemplate`, inside the hero grid, after the left column:

```tsx
{content.heroAside && (
  <div className="hidden md:col-span-5 md:block md:justify-self-end md:self-end">
    <p className="font-mono text-mono uppercase text-muted">{content.heroAside.label}</p>
    <div className="mt-4">
      <SpecTable rows={content.heroAside.rows} inverse={heroInverse} />
    </div>
  </div>
)}
```

`hidden md:block` is deliberate: below 1024px the aside disappears rather than reflowing. It is supporting evidence, and a phone does not need it competing with the headline.

**No other change to the renderer.** If the home page needs more than this, the archetype is wrong, not the component.

---

## 2. The home page

`src/content/pages/home.ts`:

```ts
import type { PageContent } from "./types";

export const home: PageContent = {
  archetype: "A",
  eyebrow: "Quintuple Technology",
  headline: "AI infrastructure your institution can defend.",
  dek: "Every answer cited. Every access controlled. Every decision reconstructable after the fact — by someone who was not in the room.",
  primaryCta: { label: "Enrol", href: "/academy/programme" },
  secondaryCta: { label: "See the evidence", href: "/proof" },
  heroAside: {
    label: "At a glance",
    rows: [
      { key: "Category", value: "Governed AI infrastructure" },
      { key: "Method", value: "IaaGS" },
      { key: "Region", value: "ap-south-1" },
    ],
  },
  blocks: [
    {
      kind: "prose",
      eyebrow: "What we do",
      heading: "We build the part that decides whether AI is allowed to answer.",
      body: [
        "Most AI systems are judged on how good their answers sound. Ours are judged on whether we can show where each answer came from, who was permitted to ask, and what the system did when it was not sure.",
        "That is a different engineering problem, and it is the one institutions actually face. A bank cannot deploy a system that cannot explain a refusal. A university cannot deploy one that cannot show which student records it touched.",
        "Governed AI infrastructure is the plain description. It is unglamorous. It is also the reason a system survives its first audit.",
      ],
    },
    {
      kind: "split",
      eyebrow: "The commercial story",
      heading: "Forward deployed, and governed by default.",
      body: [
        "We place engineers inside institutions to build systems in place, against real data, under real constraints. The engagement is not advisory. Something runs at the end of it.",
        "Forward deployment and AI governance are sold together because they cannot be separated in practice. An engineer who builds fast and governs nothing leaves a system nobody can defend. Governance that arrives after the build is a document about a decision already made.",
      ],
      aside: [
        { key: "FDE", value: "Embedded engineering, on your systems" },
        { key: "Governance", value: "Required with every engagement" },
        { key: "Outcome", value: "A running system, auditable" },
        { key: "Not", value: "Staff augmentation" },
      ],
    },
    {
      kind: "spec",
      eyebrow: "The method",
      heading: "IaaGS.",
      intro:
        "Intelligence as a Governed System. Four properties that every build must have before it leaves our hands, and which we will not trade for a faster demo.",
      rows: [
        { key: "Grounded", value: "Answers come from a corpus you own", note: "Not from a model's recollection" },
        { key: "Cited", value: "Every claim carries its source", note: "Uncited output is a defect, not a style" },
        { key: "Audited", value: "Every action is reconstructable", note: "Including the ones that were refused" },
        { key: "Bounded", value: "Policy decides what may be asked", note: "Enforced at the data layer" },
      ],
    },
    {
      kind: "prose",
      surface: "inverse",
      eyebrow: "What is not yet proven",
      heading: "No customer has deployed this at scale.",
      body: [
        "We can show you the mechanism: a running system, the tests that hold it, and a failed query that stays failed because a boundary held. We cannot yet show you an outcome at an institution that has run it for a year, because there is not one yet.",
        "You will find companies who can show you the second thing. Several of them are excellent and you should talk to them too.",
        "We would rather tell you where the line is than have you discover it after signing.",
      ],
    },
    {
      kind: "dense",
      eyebrow: "What we offer",
      heading: "Four things, in order of maturity.",
      caption: "Pricing for Academy is public. Institutional pricing is quoted",
      head: ["Product", "Who it is for", "State", "From"],
      rows: [
        ["Academy", "Individuals who must build and defend AI systems", "Live", "₹10,000"],
        ["Campus", "Institutions deploying across departments", "Pilot-ready", "On request"],
        ["Distribution OS", "Distributors running governed operations", "Production-ready", "On request"],
        ["Studio", "Teams that need work built or rescued", "Engaging", "On request"],
      ],
    },
    {
      kind: "prose",
      eyebrow: "Why now",
      heading: "The deadline is not ours.",
      body: [
        "India's data protection framework puts obligations on organisations that process personal data through automated systems, with enforcement expectations tightening through 2027. Institutions that cannot show what their systems did will have a harder conversation than institutions that can.",
        "Most vendors are selling you an attestation layer — a dashboard that watches AI somebody else built. That is a useful product. It is not the same as building the system so that it is governable from the first commit.",
      ],
    },
  ],
  closing: {
    heading: "Start where the evidence is.",
    body: "The programme is open. The first conversation is not a sales call.",
    action: "Enrol",
    href: "/academy/programme",
  },
};
```

### Why this copy is shaped as it is

- **The headline is a claim an institution can test.** "Can defend" is an auditable property, not an adjective. Every alternative that tested better in the abstract — "the future of intelligence", "AI, reimagined" — was a claim nobody could disprove, and therefore worth nothing.
- **The concession block is the load-bearing element.** "No customer has deployed this at scale" is true, it is on the home page, and it is what makes the other five blocks credible. It is also the block a marketing instinct will try to remove. Do not remove it.
- **"Several of them are excellent and you should talk to them too"** is not weakness. It is the only sentence on the page that a competitor's salesperson could not have written, and buyers notice.
- **The dense table is the anti-symmetry element**, and it is the only place on the home page where four things are compared rather than described.

---

## 3.`/academy`

`src/content/pages/academy.ts`:

```ts
import type { PageContent } from "./types";

export const academy: PageContent = {
  archetype: "B",
  eyebrow: "Academy",
  headline: "A platform that shows its working.",
  dek: "Six institutional functions. Two of them live. We would rather run two properly than demonstrate six on a slide.",
  primaryCta: { label: "See the programme", href: "/academy/programme" },
  evidence: [
    { value: "2 of 6", label: "Functions live" },
    { value: "DPDP", label: "Native, not bolted on" },
    { value: "ap-south-1", label: "Data residency" },
    { value: "v1.4", label: "Current instance" },
  ],
  blocks: [
    {
      kind: "prose",
      eyebrow: "The platform",
      heading: "Learning infrastructure that can answer for itself.",
      body: [
        "Academy is a governed learning and assessment platform. Every learner action is attributable, every generated explanation is traceable to a source, and every access decision is recorded before it is made.",
        "It is built for two audiences with one codebase. A learner sees their own work. An institution sees aggregate behaviour and never the individual record.",
      ],
    },
    {
      kind: "dense",
      eyebrow: "Capabilities",
      heading: "Six functions. Two of them running.",
      caption: "Status is stated, not implied",
      head: ["Function", "What it does", "State"],
      rows: [
        ["Grounded explanation", "Answers built from your corpus, with citations", "Live"],
        ["Assessment integrity", "Work is attributed to a verifiable session", "Live"],
        ["Curriculum mapping", "Outcomes mapped to framework requirements", "In build"],
        ["Cohort analytics", "Aggregate behaviour, never individual records", "In build"],
        ["Institutional reporting", "NAAC and NEP-aligned evidence packs", "Designed"],
        ["Delegated administration", "Departments manage their own scope", "Designed"],
      ],
    },
    {
      kind: "split",
      eyebrow: "Two audiences",
      heading: "One system, two views, no shared record.",
      body: [
        "A learner can see what they built and how it was assessed. An institution can see how a cohort is progressing and where it is struggling.",
        "What an institution cannot do is read an individual learner's record. That is not a permission setting somebody can switch, because the aggregation is upstream of the permission.",
      ],
      aside: [
        { key: "Learner sees", value: "Their own work, their own assessment" },
        { key: "Institution sees", value: "Aggregate only" },
        { key: "Never", value: "An individual record" },
        { key: "Enforced", value: "At the data layer" },
      ],
    },
    {
      kind: "prose",
      surface: "inverse",
      eyebrow: "Deployment",
      heading: "Two of six is the honest number.",
      body: [
        "Four of the six functions above are not live. We could describe all six as though they were, and it would take a reviewer about twenty minutes to find out.",
        "What is live runs in ap-south-1, on infrastructure that processes personal data under Indian jurisdiction, with row-level policy enforced in the database rather than in the application.",
        "When an institution needs more than two functions, the path is a Campus deployment. It is scoped, priced and assessed separately, and we will tell you plainly if what you need is not built yet.",
      ],
    },
    {
      kind: "spec",
      eyebrow: "Framework coverage",
      heading: "What the platform is built against.",
      rows: [
        { key: "DPDP Act", value: "Purpose limitation, consent, processor obligations", note: "Design constraint, not a feature" },
        { key: "NEP 2020", value: "Outcome-based credit and multidisciplinary structure" },
        { key: "NAAC", value: "Evidence collection aligned to criterion reporting" },
        { key: "UGC", value: "Programme structure and assessment norms" },
      ],
    },
  ],
  closing: {
    heading: "The programme is where it starts.",
    body: "Twenty-five sessions, two stages, one governing requirement.",
    action: "See the programme",
    href: "/academy/programme",
  },
};
```

`src/routes/academy.index.tsx` renders it — same fifteen-line shape as `/academy/programme`.

**The evidence rail `2 of 6` is the same fact as the concession block.** That is intentional, not repetitive: the rail states the number before the reader has scrolled far enough to be told why.

---

## 4. The live funnel

This is the part that has never worked. Today the form writes to a database in another organisation, and a malformed response shows the user success.

### 4.1 The database

Run against **`zhjwxamqeypgtvbvwcpd`** — confirmed by inspection to have no `public` schema at all.

```sql
-- 1. The table
create table public.enquiries (
  id            uuid primary key default gen_random_uuid(),
  created_at    timestamptz not null default now(),
  name          text not null check (char_length(name) between 1 and 120),
  email         text not null check (
                  char_length(email) between 5 and 254
                  and email ~* '^[^@[:space:]]+@[^@[:space:]]+\.[^@[:space:]]+$'
                ),
  organisation  text check (char_length(organisation) <= 200),
  role          text check (char_length(role) <= 120),
  interest      text not null default 'unspecified'
                  check (interest in ('academy','campus','distribution','studio','fde','other','unspecified')),
  message       text check (char_length(message) <= 4000),
  source_route  text check (char_length(source_route) <= 200),
  consent_at    timestamptz not null default now(),
  status        text not null default 'new'
                  check (status in ('new','contacted','qualified','enrolled','closed','spam'))
);

create index enquiries_created_at_idx on public.enquiries (created_at desc);
create index enquiries_status_idx     on public.enquiries (status);

-- 2. Nobody can read it through the API. Not a policy gap — the point.
alter table public.enquiries enable row level security;

-- No SELECT, INSERT, UPDATE or DELETE policy is created for anon or authenticated.
-- With RLS enabled and no policy, both roles are denied by default.

-- 3. The only write path
create or replace function public.create_contact_submission(payload jsonb)
returns jsonb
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
    lower(trim(payload->>'email')),
    nullif(trim(payload->>'organisation'), ''),
    nullif(trim(payload->>'role'), ''),
    coalesce(nullif(trim(payload->>'interest'), ''), 'unspecified'),
    nullif(trim(payload->>'message'), ''),
    nullif(trim(payload->>'source_route'), '')
  )
  returning id into v_id;

  return jsonb_build_object('ok', true, 'submissionId', v_id);
end;
$$;

-- 4. Only the edge function may call it
revoke all on function public.create_contact_submission(jsonb) from public;
revoke all on function public.create_contact_submission(jsonb) from anon, authenticated;
grant execute on function public.create_contact_submission(jsonb) to service_role;
```

**Why `security definer` plus a revoked grant, rather than an insert policy:**

An insert policy on the table would let anyone holding the anon key — which ships to every browser — post rows directly, bypassing validation and rate limiting. A definer function that only `service_role` may execute means the anon key cannot write, and cannot read, under any circumstance. The acceptance criterion "the anon key cannot read `enquiries`" is satisfied by absence of policy, which is the only version of it that cannot be misconfigured later.

**Verify it, don't assume it.** With the anon key, from a terminal:

```bash
curl "https://zhjwxamqeypgtvbvwcpd.supabase.co/rest/v1/enquiries?select=*" \
  -H "apikey: <ANON_KEY>" -H "Authorization: Bearer <ANON_KEY>"
# must return [] or a permission error — never rows

curl -X POST "https://zhjwxamqeypgtvbvwcpd.supabase.co/rest/v1/rpc/create_contact_submission" \
  -H "apikey: <ANON_KEY>" -H "Authorization: Bearer <ANON_KEY>" \
  -H "Content-Type: application/json" -d '{"payload":{"name":"x","email":"x@y.z"}}'
# must be refused — permission denied
```

Paste both results into the completion report. A claim that a key cannot read a table is a claim that must be tested.

### 4.2 The edge function

`supabase/functions/contact-submit/index.ts` — change one thing: `supabase/config.toml` currently pins `project_id = "adbmjmkguhzcaxjeldxq"`. Repoint to `zhjwxamqeypgtvbvwcpd` and set `SUPABASE_URL` / `SUPABASE_SERVICE_ROLE_KEY` in the function's environment for that project.

The function's validation logic is good. Leave it.

Add one guard — a submission-count throttle, since the function is the only write path and it is public:

```ts
// Reject obvious bulk submission without storing anything about the sender.
const since = new Date(Date.now() - 60_000).toISOString();
const { count } = await supabase
  .from("enquiries")
  .select("id", { count: "exact", head: true })
  .gte("created_at", since);

if ((count ?? 0) > 60) {
  return new Response(
    JSON.stringify({ ok: false, error: "rate_limited" }),
    { status: 429, headers: { "Content-Type": "application/json" } }
  );
}
```

Crude, global, and deliberately so — a per-IP store would mean retaining IP addresses, which contradicts the privacy position. Throttling globally costs nothing and stops a naive flood.

### 4.3 The client — fix the false success

`src/lib/api/contact-submit.ts`, replace the response handling:

```ts
const res = await fetch(endpoint, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(payload),
});

// A 2xx is not success. Success is a 2xx whose body says so, with an id.
const body = await res.json().catch(() => null);

const succeeded =
  res.ok &&
  body !== null &&
  body.ok === true &&
  (typeof body.submissionId === "string" || typeof body.submissionId === "number");

if (!succeeded) {
  throw new Error("Submission was not accepted. Please try again.");
}

return { ok: true as const, submissionId: body.submissionId };
```

That single change closes the last of the fake-success paths. If the network drops mid-request, or the function returns an HTML error page, or the RPC fails after insert, the user is told. **A form that reports success without a stored row is worse than a form that fails**, because the prospect believes they have contacted you and stops trying.

### 4.4 The form itself

Fields, in this order: name, email, organisation, role, interest (select: Academy / Campus / Distribution / Studio / Something else), message.

- Interest defaults to the page the user came from — `source_route` — not to a blank option.
- Required: name, email, interest. Everything else optional. Every extra required field loses submissions.
- The submit button is disabled while in flight and shows the error inline on failure. It never navigates away.
- Consent line above the button: *"We will use this to reply to you. Nothing else."* — and it must be true, so no newsletter checkbox.
- On success: replace the form with a short confirmation naming what happens next. Not a redirect, not a modal.

---

## 5. Route wiring

```
src/routes/index.tsx                      → home            (replaces existing)
src/routes/academy.index.tsx              → academy         (new)
src/routes/academy.programme.tsx          → exists
```

Add `/` and `/academy` to `scripts/public-routes.mjs` if not present. Run `npm run build` — with the sitemap generation now wired into the build (BUILD-FE-035 §5), the artifact regenerates itself.

---

## 6. Definition of done

- `npm run build` passes; baseline type errors still **34**.
- `/` and `/academy` return 200 with SSR content.
- **Both curl checks in §4.1 behave as stated.** Paste the output.
- Form submission writes a row, the row appears in the table, and the success screen names a next step.
- Submitting with the network blocked shows an error — verified by devtools offline mode, not by reading the code.
- Two inverse surfaces per page maximum, non-adjacent, confirmed visually.
- No two consecutive sections share a padding rhythm.
- Tab order through the home page reaches every link and control in reading order.
- Contrast: headline, dek, mono labels and the inverse block all clear AA — check `--ink-muted` on `--panel`, which is the tightest pair in the system.

---

## 7. What remains

| Packet | Contents |
|---|---|
| **FE-037** | `/proof`, `/security`, `/about` — archetypes C and D |
| **FE-038** | `/campus`, `/distribution`, `/studio`, `/contact`, `/careers` |
| **FE-039** | Eight legal pages, the five 301s, `llms.txt` rewrite, JSON-LD consolidation, release identifier |
| **FE-040** | Umami, dependency triage, `public/` asset pruning, performance pass |

Five packets to a complete site. Every one of them is content data plus a known amount of plumbing.
