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
| 200 on the canonical path | all twelve public routes + six legal |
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
