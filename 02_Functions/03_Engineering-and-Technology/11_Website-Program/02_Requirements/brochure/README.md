# Quintuple Academy brochure — generation

Four variants, per plan **§3b** (approved 2026-12-14). Generated, not hand-drawn: every
regeneration follows the vault, so the brochure cannot drift from the curriculum.

| File | Audience | Prices shown |
|---|---|---|
| `out/quintuple-academy-individual-v1.0.pdf` | individual learners | **yes** — the only variant with prices |
| `out/quintuple-academy-college-government-v1.0.pdf` | government colleges | no — quoted per deployment |
| `out/quintuple-academy-college-private-v1.0.pdf` | private colleges | no — quoted per deployment |
| `out/quintuple-academy-organisation-v1.0.pdf` | organisations | no — quoted per deployment |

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
