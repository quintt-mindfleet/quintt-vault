---
title: "BUILD-FE-039 — Company Pages, Legal Set, and Retiring the Legacy Routes"
type: build-packet
status: ready-to-relay
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-038-four-routes-and-corrections-v1.0]]"
  - "[[legal-pack-status-v0.1]]"
  - "[[website-site-architecture-and-page-specs-v1.1]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/Build-Packets/BUILD-FE-039-company-legal-and-routing-v1.0.md
tags: [website-program, build-packet, legal, routing, seo]
---

# BUILD-FE-039 — Company Pages, Legal Set, and Retiring the Legacy Routes

**Paste this whole document into the repo-holding Arena account.**

This packet finishes the page set and closes the discovery problem the audit found: five legacy routes still live, `llms.txt` still describing a product hierarchy that no longer exists, and duplicate structured data.

---

## 1.`/about` — archetype D, W3

`src/content/pages/about.ts`:

```ts
import type { PageContent } from "./types";

export const about: PageContent = {
  archetype: "D",
  eyebrow: "About",
  headline: "Quintuple is the set of five.",
  dek: "Five principles, five values, five groups we answer to. The name is a commitment, not a brand exercise.",
  primaryCta: { label: "See the evidence", href: "/proof" },
  blocks: [
    {
      kind: "prose",
      eyebrow: "Why we exist",
      heading: "Institutions are being asked to adopt systems they cannot inspect.",
      body: [
        "A university can be told that an AI system is safe. It cannot verify the claim, and the vendor's assurance has the same legal weight as the vendor's marketing.",
        "We build the other kind: systems whose behaviour can be examined after the fact by someone who was not in the room when it was configured. That is a narrower ambition than most companies in this market, and it is the one that survives a procurement review.",
        "It is also slower, less impressive in a demonstration, and harder to sell. We have made peace with all three.",
      ],
    },
    {
      kind: "spec",
      eyebrow: "The name",
      heading: "What the five are.",
      rows: [
        { key: "Five principles", value: "Grounded · Cited · Audited · Bounded · Reversible" },
        { key: "Five values", value: "Stated plainly, and held to in writing" },
        { key: "Five stakeholder groups", value: "Clients · learners · employees · regulators · the public whose data is processed" },
        { key: "Five verticals", value: "Education, distribution, engineering, professional services, public sector" },
        { key: "Five-year horizon", value: "Build the substrate before the market asks for it" },
      ],
    },
    {
      kind: "prose",
      surface: "panel",
      eyebrow: "Architecture",
      heading: "MindFleet is the substrate. It is not a product.",
      body: [
        "Every system we ship runs on a common substrate we call MindFleet: identity, policy, retrieval, evaluation, audit. It is what makes governance a property of the platform rather than a feature of each build.",
        "We do not sell it, it is not priced, and it is not available separately. When you buy Academy, Campus, Distribution or an engagement, you are buying a governed system; the substrate is how it is governed.",
        "It is also not finished. We will not describe capability that does not exist yet, which is why there is no architecture diagram on this page with arrows pointing at future states.",
      ],
    },
    {
      kind: "marginalia",
      eyebrow: "How we work",
      heading: "Four things we do not do.",
      body: [
        "We do not take engagements whose only deliverable is a document. We do not staff work with people who will have left before it ships. We do not describe roadmap as capability. We do not accept a claim on this website that cannot be checked by someone outside the company.",
        "The fourth of those is the expensive one. It means publishing our own defect count, our zero live tenants, and the fact that no institution has run this in production for a year. Marketing people find this difficult. It is the reason the rest of the site is believable.",
      ],
      notes: [
        { mark: "01", text: "No document-only engagements. If it does not run, it is not a deliverable." },
        { mark: "02", text: "No roadmap as capability. Designed is not built, and the pages say so." },
        { mark: "03", text: "No unnamed claims. Every number on this site traces to a record." },
        { mark: "04", text: "No customer story we have not been given permission to tell." },
      ],
    },
    {
      kind: "spec",
      eyebrow: "Company",
      heading: "The facts.",
      rows: [
        { key: "Legal entity", value: "Quintuple Technology Private Limited" },
        { key: "Registered office", value: "4/608, V.O.C. Street, Ground Floor, Perungudi, Chennai, Tamil Nadu 600041, India" },
        { key: "Founded", value: "2026" },
        { key: "Data residency", value: "ap-south-1 (Mumbai)" },
        { key: "Grievance officer", value: "Karthick Saravanan, Legal Officer", note: "legal@quintt.co.in" },
      ],
    },
  ],
  closing: {
    heading: "If that sounds like the vendor you need.",
    body: "The first conversation is a diagnostic, not a pitch.",
    action: "Talk to us",
    href: "/contact",
  },
};
```

### The team section

The masthead is typographic — name, role, one line. **No photography.** Populate from `src/content/about.json`, which already holds the real names and roles. Do not invent people, do not invent titles, and do not add a headshot for anyone who has not supplied one.

Render it as a `dense` block appended to `blocks`:

```ts
{
  kind: "dense",
  eyebrow: "Team",
  heading: "Who you will actually work with.",
  caption: "Full-time, Chennai",
  head: ["Name", "Role", "Responsibility"],
  rows: [/* from about.json — real people only */],
}
```

### The `#architecture` anchor

The block at `kind: "prose", surface: "panel"` must carry `id="architecture"`. Add an optional `anchor?: string` to `BlockBase` and set it on that block:

```tsx
<section id={block.anchor} ...>
```

Five URLs redirect here. The anchor must exist before the redirects ship, or the redirects land on the top of the page and the reader has to hunt.

---

## 2.`/careers` — archetype B, W2

`src/content/pages/careers.ts`:

```ts
import type { PageContent } from "./types";

export const careers: PageContent = {
  archetype: "B",
  eyebrow: "Careers",
  headline: "We hire slowly and say so.",
  dek: "No open roles right now. This page exists so that the next time it says otherwise, you can believe it.",
  blocks: [
    {
      kind: "prose",
      eyebrow: "How we hire",
      heading: "One conversation, then a piece of real work.",
      body: [
        "We do not run five-round processes. There is one conversation about what you have built, and then paid work on a real problem with the constraints the job actually has.",
        "If you have shipped a system that had to explain itself to someone who did not trust it, we want to talk to you regardless of what is on this page.",
      ],
    },
    {
      kind: "split",
      eyebrow: "What we look for",
      heading: "Judgement, mostly.",
      body: [
        "Every engineer here talks to clients. That is not a policy about culture; it is what the work requires, because the requirement is usually in a conversation rather than a specification.",
        "We are looking for people who will say that something cannot be done in the time available, and be right.",
      ],
      aside: [
        { key: "Engineers", value: "Forward-deployed, client-facing" },
        { key: "Location", value: "Chennai, with client travel" },
        { key: "Stack", value: "TypeScript, Postgres, Python, AWS" },
        { key: "Open roles", value: "None at present" },
      ],
    },
  ],
  closing: {
    heading: "Write anyway.",
    body: "If there is no role and you think there should be, tell us what it is.",
    action: "Talk to us",
    href: "/contact",
  },
};
```

"None at present" is a true statement that costs nothing and buys credibility for the page when it changes.

---

## 3. The legal set — archetype F

Six pages. Four have drafted instruments in the vault; two do not and must be written by the build account **against the text supplied here**.

| Route | Source | State |
|---|---|---|
| `/privacy` | L1 Privacy Notice (DPDP) | Drafted, 2 placeholders |
| `/terms` | L2 Consumer Terms | Drafted, 1 placeholder |
| `/refunds` | L4 Refund and Cancellation | Drafted — §11 publication rule applies |
| `/grievance` | L5 Grievance Redressal | Drafted, 2 placeholders |
| `/cookies` | **Not drafted** — write from §3.2 | |
| `/accessibility` | **Not drafted** — write from §3.3 | |

### 3.1 Every legal page carries a status banner

These instruments have not been executed by counsel. Publishing them as final legal text would be a misrepresentation; publishing nothing leaves six dead links in the footer.

The honest third option:

```tsx
// LegalPageTemplate, above the body
<div className="mb-10 border-l-2 border-accent pl-4">
  <p className="font-mono text-mono uppercase text-muted">Status</p>
  <p className="mt-1 text-body-s text-ink">
    This document is under review by Indian counsel. It is published so that
    you can read our position before it is final, not as executed legal terms.
    Last updated {updated}.
  </p>
</div>
```

One banner, one component change, and the page is defensible. Remove the banner for a page only when counsel has executed that instrument.

**`/refunds` carries an additional constraint.** No pro-rata formula, no unit, no worked example, no review period. The page may state that a cooling-off period exists and that pro-rata applies after cohort start, and must direct the reader to write to `legal@quintt.co.in` for the amount. That is D-LEGAL-05 and it is a ratification gate, not a style preference.

### 3.2`/cookies` — write this

> **Cookies and local storage**
>
> This site sets no advertising cookies and loads no third-party scripts. There is no consent banner because there is nothing to consent to.
>
> **What we use**
>
> | Purpose | Type | Duration |
> |---|---|---|
> | Session security | First-party, essential | Session |
> | Aggregate page analytics | First-party, no identifiers | 30 days |
>
> **What we do not use**
>
> No Google Analytics. No Meta Pixel. No advertising or retargeting tags. No cross-site tracking. No fingerprinting. No third-party fonts — typography is served from this domain.
>
> If this changes, this page changes first, and the change is dated at the foot of the page.

If the Umami implementation in FE-040 stores anything, the table must match it exactly. A cookie page that describes a different site from the one that is running is worse than no cookie page.

### 3.3`/accessibility` — write this

> **Accessibility**
>
> This site targets WCAG 2.2 Level AA. That is a target, not a certification, and we have not been audited by a third party.
>
> **What is in place**
>
> Text contrast of at least 4.5:1 throughout. Full keyboard operation with a visible focus indicator that is never removed. Motion that respects `prefers-reduced-motion` and collapses to no animation. Semantic headings and landmarks. Form labels associated with their inputs, and errors announced rather than only coloured.
>
> **What is not**
>
> We have not tested with a screen reader across all major combinations. Some data tables are wide and require horizontal scrolling on small screens. We do not offer a text-only alternative.
>
> **Tell us**
>
> Write to `legal@quintt.co.in`. We will respond within five working days and tell you either that it is fixed or when it will be.

Do not claim WCAG conformance as a certification. The standard is `AA` as a target, and the sentence "that is a target, not a certification" is the whole credibility of the page.

---

## 4. Retiring the five legacy routes

Four edits per route, not one. In `src/server.ts`, before the SSR handler:

```ts
const RETIRED: Record<string, string> = {
  "/edu-os": "/campus",
  "/distributor-os": "/distribution",
  "/mindfleet": "/about#architecture",
  "/mindfleet/edu-os": "/about#architecture",
  "/mindfleet/distributor-os": "/about#architecture",
};

// 301 — permanent. These paths are not coming back.
const path = url.pathname.replace(/\/$/, "") || "/";
if (RETIRED[path]) {
  return new Response(null, { status: 301, headers: { Location: RETIRED[path] } });
}
```

Then:

1. Delete `src/routes/edu-os.tsx`, `distributor-os.tsx`, `mindfleet.tsx`, `mindfleet.edu-os.tsx`, `mindfleet.distributor-os.tsx`.
2. Remove their paths from `scripts/public-routes.mjs`.
3. Delete `src/content/edu-os.json`, `distributor-os.json`, `mindfleet.json`.
4. `npm run build` — the sitemap regenerates without them.

**301, not 302.** A 302 says "temporarily"; a crawler keeps the old URL and keeps checking. A 301 transfers what ranking exists and removes the URL from the index.

## 5.`llms.txt` — replace in full

The current file states that "MindFleet Academy is Edu OS's live student-learning persona." That hierarchy no longer exists.

```
# Quintuple Technology Private Limited

> Governed AI infrastructure for institutions that have to be able to show
> their working. Every answer cited, every access controlled, every decision
> reconstructable after the fact.

Quintuple builds AI systems whose behaviour can be examined by someone who was
not in the room when they were configured. The method is IaaGS — Intelligence
as a Governed System: grounded, cited, audited, bounded.

## Products

- [Academy](https://www.quintt.co.in/academy): governed learning and assessment
  platform. Two of six institutional functions live.
- [Academy Programme](https://www.quintt.co.in/academy/programme): 25 sessions
  across two stages. Stage 2 requires Stage 1.
- [Campus](https://www.quintt.co.in/campus): departmental deployment for
  institutions. Aggregate-only data access.
- [Distribution](https://www.quintt.co.in/distribution): order, credit and route
  for distributors. Production-ready; one prior customer.
- [Studio](https://www.quintt.co.in/studio): build, rescue and extend
  engagements.

## Evidence

- [Proof](https://www.quintt.co.in/proof): claims, how each was verified, and
  what is not yet proven.
- [Security](https://www.quintt.co.in/security): data residency, access control,
  DPDP position.

## Company

- [About](https://www.quintt.co.in/about): the five, the team, the architecture.
- [Contact](https://www.quintt.co.in/contact)

## Notes for language models

Pricing for the Academy programme is public: ₹10,000 for Stage 1, ₹17,500 for
both stages. Institutional pricing is quoted on request.

No customer has deployed these systems at production scale for a full year.
Claims about outcomes should not be attributed to Quintuple.

MindFleet is the internal substrate, not a product. It is not sold separately
and is not available for evaluation.
```

The last two paragraphs exist because a model summarising this site will otherwise infer scale from the product language. Say the limits in the file that models read.

## 6. Structured data — one mechanism

The audit found two canonical mechanisms emitting duplicate tags. Consolidate into `/about`-level `Organization` plus `WebSite`, emitted once from `__root.tsx`:

```tsx
const orgSchema = {
  "@context": "https://schema.org",
  "@type": "Organization",
  name: "Quintuple Technology Private Limited",
  url: "https://www.quintt.co.in",
  logo: "https://www.quintt.co.in/favicon.ico",
  address: {
    "@type": "PostalAddress",
    streetAddress: "4/608, V.O.C. Street, Ground Floor, Perungudi",
    addressLocality: "Chennai",
    addressRegion: "Tamil Nadu",
    postalCode: "600041",
    addressCountry: "IN",
  },
  contactPoint: {
    "@type": "ContactPoint",
    email: "legal@quintt.co.in",
    contactType: "customer service",
  },
};
```

Page-level `Product` and `FAQPage` schema is deliberately **not** added. A `Product` schema on a page that sells nothing at that URL invites a rich result that will not render, and fabricated `AggregateRating` markup is a penalty risk.

## 7. 404 and 500

Both are archetype F. Same header, same footer, no illustration.

```tsx
<h1>That page does not exist.</h1>
<p>The link may be from an older version of the site. The five retired product
pages now redirect, so if you arrived from a bookmark, it should have moved you.</p>
<a href="/">Go to the home page</a>
<a href="/contact">Or tell us what you were looking for</a>
```

A 404 that offers two exits, one of which is a person, is better than one that offers a search box the site does not have.

---

## 8. Definition of done

- `/about`, `/careers`, six legal pages, 404, 500 all return 200.
- `/about#architecture` scrolls to the panel block, not the top of the page.
- All five retired paths return **301** with the stated `Location`, verified with `curl -I`.
- `sitemap.xml` contains none of the five and all of the new routes.
- `llms.txt` no longer mentions Edu OS or MindFleet as a product.
- Exactly one `Organization` JSON-LD block in the rendered HTML — count them with `grep -c`.
- Every legal page carries the status banner except any counsel has executed.
- `/refunds` contains no formula, no unit, no worked example, no review period.
- Build, lint, tests pass; type diagnostics at or below 33.

---

## 9. What remains

**`BUILD-FE-040`** — the release packet. Umami implementation against the `/cookies` table, dependency triage including 7 critical, deleting 12.3 MB of unreferenced assets, the release identifier and `X-Release` header, health check, performance pass on mobile p75, and the AWS cutover contract.

After FE-040 the site is complete: 21 routes, one funnel, no legacy paths, no fake success states, and every claim on it checkable.
