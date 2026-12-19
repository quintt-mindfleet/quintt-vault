# B-03 — CLOSED

**Home page, spec and build.** Closed 2026-12-17 after v3.5j (`5895d84`, PR #26).

## What shipped

- **Seven sections, seven behaviours.** S1 scale · S2 band lines · S3 pin · S4 counter-parallax · S5 bento
  stagger · S6 zoom-out + row stagger · S7 wipe. All bidirectional, all resolving under reduced motion.
- **Imagery.** Full-bleed at 100% of band width, one continuous plane, no window, no strip, no seam.
  Scrim `.90` at the copy's right edge, falling `.62 · .30 · .12` beyond it. Grade
  `saturate(.46) contrast(1.18) brightness(1.06)`, plum multiply `.12`, matcha overlay by strength.
- **Surfaces.** Card elevation L1, opaque `#1E0C11` over imagery. Ledger rows filmed
  `rgba(18,7,10,.80)`, hairlines kept. Header-only `backdrop-filter` on a `.92` film, never load-bearing.
- **Logo.** The unmodified PNG on a `--logo-bg` plate. Never recoloured, never re-cut.
- **Copy.** Every string register-verified. The six method-card glosses were approved by the Founder on
  2026-12-17 and are the last strings that were ever pending.

## Four metrics I proposed and withdrew

Recorded because the pattern is more useful than any one of them:

1. **Rightmost-20% mean ≥ 70** — a fixed pixel floor, pointed at the emptiest part of every render.
2. **Retention ≥ 75%** — a ratio. 88% of near-black is near-black, so it passed an empty window.
3. **Window p95 ≥ 70** — a sound test, aimed at floor.
4. **Right-third p95 ≥ 70** — presumed the subject at 70% of frame; it sits at 38–49%.

The lesson, now `DESIGN.md §2.1.4`: **the subject of an image is near the middle, which is where the copy
goes, so the bright part is always under the heaviest scrim.** That is not a defect — it is what a
full-bleed image with text on it is. The band's acceptance is geometric; whether the picture reads is the
Founder's eye on a screenshot.

## A number that was wrong for five packages

`5.76 / 5.09 / 4.81` — the contrast figures quoted from v3.5e onward — were computed against the wrong
backdrop. Corrected: a `.90` scrim over pure white composites to `rgb(42,32,34)`, and rice on that measures
**13.27 : 1** (11.68 at .86, 9.42 at .80). The rule was never wrong; the arithmetic justifying it was.

## Found after close — unsourced copy on the method band

The Home method lead block carried three paragraphs. None of them exists in the vault: not in any file, not
in any commit across the repository's whole history.

| String | Vault status |
|---|---|
| "QUINT stands for Quality, Utility, Integrity, Novelty and Trust — five things an output has to satisfy…" | **never existed.** Contradicts `C46` |
| "Every governed answer begins from the learner's own material…" | never existed |
| "Every claim in the answer carries a citation…" | never existed |

`C46` (LIVE, 2026-12-14, from `D-554`) defines QUINT as **Quintuple Unified Intelligence Neural
Technology** — the governance-first technology layer. That is the only definition in the record.

`B-03-v31-delta.md` line 83 describes these paragraphs as "the three approved method paragraphs" and
instructs that they not be deleted. No vault file has ever contained their text. **The block is withdrawn**
and is replaced by the `C46` definitional line from `B-02-home.md`.

**Rule that follows:** a package may not describe copy as approved unless it quotes the copy and names the
register ID. "Approved" is not a provenance.

## Open at close

- Founder's eye-check on the PR's band screenshots at 1440.
- If the picture reads as muted, the remaining lever is **art, not CSS**: re-render each band with the
  subject composed right of centre, two candidates per band. The renders carry their subject at 38–49%,
  and no scrim can move it.
- At stacked widths the `.90` zone reaches most of the band height (hero at 1200: `.90` to ~88%), so on
  mobile the picture reads mainly in the lower part of the band. Inherent to full-bleed plus stacked text.
  The lever there is band height, not alpha.

## Next

**B-04 — About.** Vision verbatim centrepiece (`C30`), mission line (`C29`), five values as names only
(`C31`), the method relocated to `#architecture`, founders with the §2.2 portrait exemption. Page plan
first: systems per section, motion per section, components from `§7`, every string with its register ID.
No build until the plan is agreed.
