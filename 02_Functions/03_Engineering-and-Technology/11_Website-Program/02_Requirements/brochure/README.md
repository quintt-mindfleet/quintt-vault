# Quintuple Academy brochure — generation (v1.1, 11 pages)

Four variants, per plan **§3b** (approved 2026-12-14). Generated, not hand-drawn: every
regeneration follows the vault, so the brochure cannot drift from the curriculum.

| File | Audience | Prices shown |
|---|---|---|
| `pdf/quintuple-academy-<variant>-v1.1.pdf` | individual learners | **yes** — the only variant with prices |
| `pdf/quintuple-academy-<variant>-v1.1.pdf` | government colleges | no — quoted per deployment |
| `pdf/quintuple-academy-<variant>-v1.1.pdf` | private colleges | no — quoted per deployment |
| `pdf/quintuple-academy-<variant>-v1.1.pdf` | organisations | no — quoted per deployment |

## Rebuild

```bash
python3 -m venv .venv && .venv/bin/pip install reportlab
.venv/bin/python build_brochure.py
```

Fonts are vendored in `fonts/` (SIL OFL): Instrument Serif, Inter instanced at 400/500/600,
DejaVu Sans Mono for numerals. No network needed to rebuild.

## Source discipline

- Facts: `website-content-narrative-plan-v1.0.md` §4a (approved programme copy)
- Tenure matrix + variant rules: same document, §3b
- Contact address: `info@quintt.co.in`, confirmed by the Founder

**Not included, deliberately:** module titles (M1–M8, F1–F5) — they live in `AG structure
v1.0` and `FDE structure v0.1`, which are not in this folder. The brochure states counts only.
Add a modules page once those documents are available; never paraphrase a module title.

**Claim discipline carried from §3b:** schedule yes, outcome no. Prices only on the
Individual variant. `≈2–3 months` describes completion at an intensive pace — never
"employees ready in 2–3 months".

## Edition 1.1 — what changed from 1.0

Expanded from six pages to eleven, organised around the four questions a buyer carries:

| # | Page | Answers |
|---|---|---|
| 01 | What this is | what the programme is, and who it is not for |
| 02 | Where you learn | the platform: AI tutors identified as AI, human assessors, escalation |
| 03 | The programme | AG and FDE structure, hours, access |
| 04 | How it works | the method — purpose · authority · evidence · consequence |
| 05 | Market demand | four cited figures, the two roles, who hires them |
| 06 | What you leave with | capability statements plus the credential limit |
| 07 | Schedule | tenure matrix, validity, schedule-is-not-outcome |
| 08 | Assessment | what an assessor looks for |
| 09 | Fees / Commercial | prices on the individual variant only |
| 10 | Limits | no outcomes, no placements, and the contact route |

v1.0 files are superseded and removed.
