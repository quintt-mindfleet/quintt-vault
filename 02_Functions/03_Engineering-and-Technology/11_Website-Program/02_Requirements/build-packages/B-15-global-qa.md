# B-15 · Global QA — final build stage

**Status:** issued. Last build stage before deploy.
**Precondition:** B-14 reconciliation shipped (242 tests, copy and links verified).

---

## 0. Three things the reconciliation surfaced

1. **The grievance page named a person, and the name was removed.** Correct instinct — never publish a name that hasn't consented to be the contact — but the result is a grievance page with **no reachable officer**, which is not a grievance mechanism. **Deploy blocker.** Resolved only by the Founder naming the officer, or by a published working channel.
2. **Home's `#method` pinch did not exist.** `D-NAME-06` treated footer + home pinch as the two entries; the home one was aspirational. It now exists, but the earlier Home acceptance claiming it was satisfied was wrong about its premise.
3. **The branch carries pre-existing uncommitted work.** Enumerate it, commit or stash it separately. A deploy that ships unknown diffs ships unknown risk.

---

## 1. Known defects to close

| # | Defect | Where | Owner |
|---|---|---|---|
| 1 | Footer outline clipped at 314px / 300px | shared chrome | build |
| 2 | Five lint warnings | `/contact` | build |
| 3 | Grievance officer unnamed | `/grievance` | **Founder** |
| 4 | Privacy contact address unverified | `/privacy` | **Founder** |
| 5 | HubSpot region unverified | Privacy processor wording | **Founder** |
| 6 | First-response owner unnamed | funnel `owner` field | **Founder** |

---

## 2. Route pass — every page, both states

| Check | Applies to |
|---|---|
| 200 on the canonical path | **17 routes: 11 public + 6 legal** (corrected 2026-12-21 — "twelve" was my error; Arena 2's T1 inventory counts 11 non-legal routes and an inline confirmation state, not a route) |
| No horizontal overflow at 320 / 375 / 768 / 1024 / 1440 / 1920 | all |
| Ten+ sections in SSR with JS disabled | all narrative pages |
| Reduced motion: static, nothing hidden, nothing collapsed | all |
| Every treatment reverses on scroll-up | all |
| Type roles per section, N / 3 max; no word in mono | all |
| No horizontal rule, no card grid used as a table | all |
| Contrast: body ≥ 4.5:1, large ≥ 3:1 | all |
| Focus visible on every interactive element | all |
| Keyboard order matches visual order | all |

---

## 3. Cross-page invariants

- `/mindfleet` 200, reachable from footer and home pinch
- `/platform/*` → 301 → `/mindfleet`; `/platform/architecture` → 301 → `/mindfleet`
- No page claims another page's product is unlaunched, absent or unreachable
- No counts anywhere except registered ones
- "FY27" everywhere, "Q2 2027" nowhere
- No `SOC 2` or `ISO 42001` except as absent
- No DPDP penalty figure
- The word "vault" absent sitewide
- "persona" absent on Campus

---

## 4. Discovery and hygiene

- `sitemap.xml` lists every route, no orphans, no 404s
- `robots.txt` correct; staging blocked if a staging host exists
- `llms.txt` present and matching the published claims
- One `<h1>` per page; meta descriptions distinct
- OG/Twitter cards resolve with real images
- 404 page exists, branded, with routes back
- No `<img>` without `alt`; decorative images `alt=""`
- No third-party script on any public page — verify the network tab, not the source

---

## 5. Funnel live path

- Submit a real enquiry per intent from each of the ten entry links; each produces the right context card and the right queue row
- Acknowledgement arrives, contains no time promise, carries no tracking pixel
- HubSpot mirror creates one contact, one company, one deal — no duplicates on a second run
- Consent rows: two per submission
- The same enquiry submitted twice within 10 minutes produces one row
- Erasure command removes the contact from both stores

---

## 6. Delivery

- Every row above reported as a row, pass or fail, with the method
- Failures listed, not summarised away
- The diff for this stage contains only QA fixes
- **No deploy until rows 3–6 of §1 are answered by the Founder**

---

## 7. The four gates — answered

| Gate | Founder's answer | Consequence |
|---|---|---|
| Grievance officer | **Restore the person the page already named** | The page becomes a mechanism again; the contact line ships beside the name |
| Fallback address | **info@quintt.co.in confirmed** | **Contact becomes deployable** — in both states |
| HubSpot region | **United States** | Privacy Notice names the country instead of "outside India" |
| First response | **Founder, for now** | `owner = "founder"` on all ten intents; same-day is his to hold |

### The unlock nobody expected

With a **verified address**, Contact's row 9 stops being an either/or:

- **Store live** → success over a committed row.
- **Store not yet live** → honest failure that **names a real inbox**: *"This form isn't connected yet. Email us at info@quintt.co.in and we'll pick it up from there."*

Both states are now honest and useful. The page is **deployable today**, and improves when `DATABASE_URL` is set. It no longer needs to wait for infrastructure — only for the address, which now exists.

**The rule is unchanged:** never a success message over a failed write. The address makes the pre-launch state honest, not green.

### Same-day now has a name and a machine

`owner = "founder"`, and the saved view `Needs first response` is the thing to open each morning. A same-day target with neither an owner nor a view is a sentence; with both, it is a promise that can be kept or broken where someone can see it.

### Grievance — restored with a caveat

Restoring the previously published name is the Founder's call as fiduciary. The page must carry a **reachable contact beside the name**, because a named officer with no route to them is a name on a page, not redressal.
