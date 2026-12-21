# Quintuple Academy brochure — generation (v2.0, 8 pages)

Four variants, per plan **§3b** (approved 2026-12-14). Generated, not hand-drawn: every
regeneration follows the vault, so the brochure cannot drift from the curriculum.

| File | Audience | Prices shown |
|---|---|---|
| `pdf/quintuple-academy-individual-v2.0.pdf` | individual learners | **yes** — the only variant with prices |
| `pdf/quintuple-academy-college-government-v2.0.pdf` | government colleges | no — quoted per deployment |
| `pdf/quintuple-academy-college-private-v2.0.pdf` | private colleges | no — quoted per deployment |
| `pdf/quintuple-academy-organisation-v2.0.pdf` | organisations | no — quoted per deployment |

## Rebuild

```bash
python3 -m venv .venv && .venv/bin/pip install reportlab
.venv/bin/python build_brochure_v2.py
```

Fonts are vendored in `fonts/` (SIL OFL): Instrument Serif, Inter instanced at 400/500/600,
DejaVu Sans Mono for numerals and the sequence bands. No network needed to rebuild.

## Source discipline

- Facts: `website-content-narrative-plan-v1.0.md` §4a (approved programme copy)
- Tenure matrix + variant rules: same document, §3b
- **AG curriculum (8 modules, 25 lesson titles, hours):**
  `03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/00_Programme-Definition/ag-programme-structure-and-learning-path-v1.0.md`
  §2 sequence table, §3 lesson outline — verbatim, not paraphrased
- **FDE curriculum (5 modules, 12 units, subjects per unit):**
  `12_Programmes/02_Forward-Deployed-Engineer-Programme/00_Programme-Definition/fde-programme-structure-and-learning-path-v0.1.md`
  §1 sequence table, §2 unit table
- Contact address: `info@quintt.co.in`, confirmed by the Founder

**Lesson titles are quoted, never invented.** Both source documents label their titles as
working titles; the brochure says so in the closing note ("current as at Edition 2.0 and may
evolve") rather than implying they are fixed. No title appears here that is not in a vault
document.

**Claim discipline carried from §3b:** schedule yes, outcome no. Prices only on the
Individual variant. `≈2–3 months` describes completion at an intensive pace — never
"employees ready in 2–3 months".

## Edition 2.0 — what changed from 1.1

1.1 was rejected by the Founder on two counts: it never named the lessons, and eleven pages
was more than anyone would read. 2.0 is eight pages, and two of them are the curriculum.

| # | Page | Answers |
|---|---|---|
| 01 | What it is | the programme, the path, who it is for, out of scope, how it runs |
| 02 | Learning path | the whole route on one page — M1–M8 and M1–M5 — plus the four-question method |
| 03 | AI Governance | **eight modules, twenty-five lesson titles, hours per module** |
| 04 | Forward Deployed Engineering | **five modules, twelve units with subjects, lessons per module, the project's five stages** |
| 05 | Market demand | four cited figures, the two roles, and how to read the figures honestly |
| 06 | What you leave with | capabilities, the artefacts handed over, the credential limit |
| 07 | Fees, limits, contact | prices (individual only), what the fee covers, limits, the contact block |

Pages 02–04 answer "what do I actually learn"; 05 answers "is anyone hiring"; 06 answers
"what do I get"; 07 answers "what does it cost and what will you not promise".

v1.1 files are superseded and removed.

## Known conflict to reconcile (not resolved here)

`07_Programme/Academy-Programme-Catalogue-v1.0.md` describes FDE as **"36 modules"**. The FDE
programme definition — and the site copy in §4a — say **5 modules · 12 units · 36 lessons**.
The brochure follows the programme definition, which is the locked curriculum document. The
catalogue line needs correcting in the vault before either number is quoted anywhere else.
