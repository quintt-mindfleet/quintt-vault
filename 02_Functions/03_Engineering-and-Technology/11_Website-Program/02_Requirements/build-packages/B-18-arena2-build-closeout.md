# B-18 · Arena 2 build closeout — everything before handover

**Status:** issued 2026-12-21. Supersedes B-17 as Arena 2's work order; B-17 stands, addressed to the
operator.
**Remit:** Arena 2 builds the website. Arena 2 does not hold production credentials, does not apply
migrations to the real database, and does not deploy. Anything requiring those is out of scope and is
reported as such — which is what B-17 Task 0 correctly did.
**Gate:** this package is closed when T1–T7 are reported and all ten T5 checks are pass or
not-applicable with a reason. Then
the repository is tagged and pulled to the operator machine.

---

## T1 — State the route inventory, exactly

Report the count and the list from the code, not from memory:

- every route that returns 200, with its source file
- every redirect, with source · destination · status code
- every route that returns 404 by design

B-15 §2 says "all twelve public routes + six legal". The six legal are `/privacy`, `/terms`,
`/refunds`, `/cookies`, `/grievance`, `/accessibility`. **Name the twelve.** If the twelfth is a
confirmation route, say so. If the count in B-15 is wrong, say that instead — a number I cannot map
to a list is a number I cannot sign.

## T2 — The build must emit the brochure PDFs

No credentials needed; this is a build-configuration question.

- The four PDFs live at `assets/brochure/`, outside the web root.
- Confirm the production build copies that directory into the artefact. If the copy step covers only
  `public/`, extend it. Report the exact config line you changed.
- Prove it against the **production** build output, not the dev server: list the four files in the
  artefact with byte sizes, and confirm a direct request to each is a 404.

This is the single defect most likely to survive to production unnoticed: works locally, absent in
the artefact, every download 404s.

## T3 — Write the environment contract into the repo

A file a person with credentials can follow without reading source. Exactly:

| Variable | Purpose | Required | Format |
|---|---|---|---|
| `DATABASE_URL` | application database | yes | postgres URL |
| `BROCHURE_TOKEN_SECRET` | HMAC key for download tokens | yes | ≥32 random bytes, hex |
| *(add the rest — every variable the app reads)* | | | |

Plus, in the same document: the migrate command (verbatim), the build command, the start command,
the port the app binds, and the health endpoint. No values, no secrets — names and formats only.

Arena 2's own Task 0 was blocked because "the deployment runbook does not identify an actual account
or database". Half of that is ours to fix and half is the operator's: the runbook can name the
*shape* of the environment even before the account exists.

## T4 — Close the two build-owned defects

| # | Defect | Where |
|---|---|---|
| 1 | Footer outline clipped at 314px and 300px | shared chrome |
| 2 | Five lint warnings | `/contact` |

Both were carried from B-15 §1. They are cosmetic and they are also the only two rows in that table
that belong to the build. Either fix them or state that they ship as known defects — carried twice
now, so decide rather than carry a third time.

## T5 — Ten checks, ten verdicts

Run each against the tree that would ship. Report **pass**, **fail**, or **not-applicable**, with the
evidence that settles it. Ten verdicts, not a summary. This list is the whole of it — you do not need
any other document to complete it.

| # | Check | Evidence that settles it |
|---|---|---|
| 1 | Every `intent_key` reaches storage: submission row + consent row written together | one submit per intent, rows shown |
| 2 | Dedupe: same email + same intent inside 10 minutes returns 200 without a second row | two submits 30 s apart, count shown |
| 3 | Routing: owner and priority resolve for every intent, including `brochure` → programme queue p3, 540 min | resolved table, all intents |
| 4 | `respond_by` computed Mon–Fri 09:00–19:00 IST from a submit at 20:00 Friday | computed timestamp shown |
| 5 | Retention enumeration includes `brochure` — a brochure lead older than the window appears in the plan | the list, with `brochure` present |
| 6 | Erasure enumeration includes `brochure` — PII scrubbed, audit row retained | before/after rows |
| 7 | CRM mirror sends `brochure` leads like every other intent, with `qt_intent` set | mirrored deal or payload |
| 8 | Token: single-use, 24 h, variant-bound. Replay → 403. Cross-variant → 403. Unknown variant → 400 | four responses |
| 9 | Rate limits enforced: 5/IP/hour, 3/email/day, 429 with no row written | the responses |
| 10 | Database failure returns 503, never 200 over a failed write | induced failure, response shown |

**Rows 5, 6 and 7 are the reason this package exists.** Retention, erasure and the CRM mirror all run
from lists written before `brochure` existed; a new intent escapes them silently, and a funnel that
stores brochure leads outside its own retention and erasure scope cannot ship. If any of the three
fails, fix it here and re-run that row.

## T6 — Name the four headers

Your report's row 14 reads "required". Name the four headers and their exact values:

```
Content-Type: application/pdf
Content-Disposition: attachment; filename="<exact filename per variant>"
Cache-Control: private, no-store
X-Robots-Tag: noindex
```

Confirm each is present on the live response, and give the exact `filename=` string for all four
variants. A row that says "required" cannot be verified.

## T7 — Tag the handover

- Commit everything; report the final commit SHA on the branch.
- Report total test count and the build result.
- Report any uncommitted or untracked file left in the tree. A deploy that ships unknown diffs ships
  unknown risk.

---

## Closeout

When T1–T7 are reported, the build is done and the repository is tagged. The operator then pulls it
and executes B-17 on the production machine, where the credentials live.

**Not in this package:** migrations against the real database, secrets, ingress configuration, host
checks, timers, DNS. Those are B-17 and they need access Arena 2 does not have.
