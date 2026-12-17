# B-03 v3.5f — prompt packet for Arena 2

**Copy everything inside the fence below and paste it to Arena 2.** Nothing outside the fence is needed.
Approved by the Founder 2026-12-17. It replaces the scrim half of v3.5e; everything else in B-03 stands.

---

```
B-03 v3.5f — THE PICTURE COMES BACK

Target: Home page, image bands. Repo: quintt-ai/quintt. Branch off main; keep PR #26's work intact.
This is a targeted fix. Nothing else on the page changes.

WHY

The three image bands render as flat dark panels. Not a taste problem — arithmetic. fig-01 has a p99
highlight of 202/255. Under the v3.5e scrim at alpha .90 over rgb(18,7,10), that pixel renders at 31.
The scrim itself is 18. The image is not dimmed, it is deleted, and it is deleted on the side of the
band where no text sits.

Two causes, both ours:
1. The .90 zone was extended to the far edge because "text areas span nearly the whole band". They
   don't. Text ends at 35-45%; cards and the ledger start at 50-52%. What spans the band is .veil-in,
   a full-width grid wrapper with no text in its right half. The audit measured the container's box.
2. Three darkening mechanisms stacked, all global: brightness(.95), a plum multiply at .24 over the
   whole surface, and the scrim. Only the scrim needs to be global.

TASK 1 — the scrim keeps its value, loses its extent

Replace the .veil-l and .veil-b scrim gradients with these exact values:

.veil-l .veil-scrim{background:linear-gradient(100deg,
  rgba(18,7,10,.95) 0%,
  rgba(18,7,10,.92) 30%,
  rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.45) 58%,
  rgba(18,7,10,.18) 74%,
  rgba(18,7,10,.12) 100%)}

.veil-b .veil-scrim{background:linear-gradient(to top,
  rgba(18,7,10,.95) 0%,
  rgba(18,7,10,.92) 30%,
  rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.45) 58%,
  rgba(18,7,10,.18) 74%,
  rgba(18,7,10,.12) 100%)}

@media (max-width:1080px){
  .veil-l .veil-scrim,.veil-b .veil-scrim{background:linear-gradient(170deg,
    rgba(18,7,10,.95) 0%,rgba(18,7,10,.92) 55%,rgba(18,7,10,.90) 100%)}
}

The .90 value does not change. Only its extent does. Contrast is untouched: text still sits only where
alpha >= .90, which is still 5.76 / 5.09 / 4.81:1 at rice opacity 1 / .86 / .80 against a pure-white
image.

TASK 2 — lift the open side, stop darkening it twice

.veil-bg img{filter:saturate(.46) contrast(1.18) brightness(1.06)}
.veil-bg::after{opacity:.12}                            /* was .24 — plum multiply */
.veil-bg::before{opacity:var(--matcha-strength,.46)}    /* matcha overlay, unchanged */

THE RULER — how to place the .90 stop, and how this is checked

Measure the right edge of the TEXT BLOCK — the h1/h2/p/ledger bounding box. Never .veil-in, never a
grid container. Put the .90 stop at that edge + 10 points, never below 46%. Where a card, ledger or
diagram sits to the right of the copy, the stop lands between the text edge and that element, so the
scrim never bleeds onto it.

ACCEPTANCE — four numbers per band, and a retention floor

Per band report: text right edge % | .90 stop % | stop >= edge+10 (Y/N) | retention %

Retention = the rendered composite's mean luminance over the open zone (x > stop), divided by the
graded image's mean luminance over the same zone, from the same band. It is a ratio, so a deliberately
dark render passes and a scrimmed one cannot.

  >= 75%  PASS
  60-75%  report and stop
  <  60%  FAIL, the scrim has crept back over the picture

Expected after this change, on the three Home renders: 91% / 93% / 92%. Before it: 33% / 50% / 42%.
A band that passes at one width and fails at another is a FAIL. Report both widths.

DO NOT

- Do not add backdrop-filter, glass panels, frosted cards, blur panels or translucent text surfaces
  over the images. This was proposed and declined. It is banned in DESIGN.md §5 and in B-03 v3.1 by
  name, and it does not work: a blur over a 31/255 image is a 31/255 smear. It also destroys the
  contrast proof, because a panel's effective alpha depends on the image behind it.
- Do not extend the .90 zone to the band edge again. That is the regression being fixed.
- Do not change type, sizes, colours, spacing, copy, the CTA, the cards, the odometer or the motion
  map. The diff should touch veil CSS and grade values only.
- Do not re-render or replace the images. They are approved.

ALSO — copy gate closed

The six method-card glosses are approved as written. If the build shipped without them, add them now:
  01 Identity     — Who is asking, and in what role.
  02 Policy       — What this role is allowed to reach.
  03 Retrieval    — Which passages are assembled before the model speaks.
  04 Evaluation   — Whether the answer is supported by what was retrieved.
  05 Record       — What is kept, so the decision can be reconstructed.
  06 Orchestrator — Which layer is asked, and in what order.
Verbatim. No rewording, no seventh card. Home then has no unapproved strings.

REPORT BACK

B-03v3.5f
1. Bands found: N (list them; count mobile separately if the scrim differs)
2. Per band: text right edge %, .90 stop %, stop >= edge+10, retention %
3. Retention: >= 75% __ / 60-75% __ / < 60% __   (expect 3 / 0 / 0)
4. Grade confirmed: saturate(.46) contrast(1.18) brightness(1.06), multiply .12, matcha var unchanged
5. Confirm no backdrop-filter anywhere in the repo
6. Diff check: only veil CSS and grade values changed
7. Screenshots: hero, method, limits — one per band
```
