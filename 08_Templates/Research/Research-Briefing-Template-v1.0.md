---
title: Research Briefing Template v1.0
type: template
status: locked
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-05-27
owner: researchpod (Founder-held until Edu OS Researcher in seat)
classification: Open IP
access: full-read-all-team
priority: P0
persona_routing:
  - researchpod
  - masterpod
parent_document:
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
related:
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
  - "[[Research-Cadence-and-Outputs-v1.0]]"
  - "[[Standing-Index-Registry-v1.0]]"
vault_path: Quintuple-KB/08_Templates/Research-Briefing-Template-v1.0.md
tags: [template, research-briefing, researchpod, p0]
---
# Research Briefing Template v1.0
> The standard format every researchpod Cadence Briefing and event-triggered briefing follows. Copy the scaffold below into `06_Research/_Briefings/`, fill it, and satisfy the quality gate. One template, four briefing types.
## §1 — How to Use
1. Copy everything in the scaffold block below into a new file in `06_Research/_Briefings/`.
2. Name it per [[Vault-Master-Architecture-v1.2]] conventions: `research-briefing-[type]-[YYYY-MM-DD].md` (e.g., `research-briefing-weekly-2026-06-01.md`).
3. Fill every placeholder. Set the `briefing_cadence` and emphasis per §2.
4. Satisfy the quality gate before routing: facts/hypotheses labelled, sources cited and dated, confidence declared, recommendation explicit where warranted (per [[Research-Cadence-and-Outputs-v1.0]] §5).
5. Route per the cadence calendar; a briefing not committed to the vault does not count as delivered.
## §2 — Per-Type Emphasis
| Type | Emphasis | Route |
|---|---|---|
| **Weekly** | Signals scan across domains; Standing Index maintenance status (current / overdue per [[Standing-Index-Registry-v1.0]] §4.3) | [[masterpod]] |
| **Monthly** | Cross-domain synthesis — what changed across all seven domains; flag-level Academic & Technical summary | [[masterpod]] |
| **Quarterly** | Strategic review — trend lines, pattern shifts, domain health, capital context | [[masterpod]] + [[cfopod]] |
| **Event-triggered** | Abbreviated — the signal, why material, why it can't wait, recommended action, sources (per [[Research-Cadence-and-Outputs-v1.0]] §4.3) | Founder + affected consumer |
For event-triggered briefings, the Domain Status section may be omitted; all other sections remain.
---
━━━━━━━━━ COPY EVERYTHING IN THE BLOCK BELOW FOR A NEW BRIEFING ━━━━━━━━━
```markdown
---
title: Research Briefing — [Weekly | Monthly | Quarterly | Event-Triggered] — [YYYY-MM-DD]
type: research-briefing
briefing_cadence: [weekly | monthly | quarterly | event-triggered]
date: YYYY-MM-DD
period_covered: [date range, or "point-in-time" for event-triggered]
status: draft
classification: Hybrid IP
owner: researchpod
persona_routing:
  - masterpod
  - [other consumers as relevant]
related:
  - "[[Standing-Index-Registry-v1.0]]"
tags: [research-briefing, weekly]
---
# Research Briefing — [Type] — [Date]
## Executive Summary
[3–5 sentences: what changed, what matters most, what to do. A reader who stops here should have the decision-relevant gist.]
## Key Findings
| # | Finding | Type | Confidence | Source | Date |
|---|---|---|---|---|---|
| 1 | [the finding] | Fact / Hypothesis | High / Med / Low | [source] | YYYY-MM-DD |
| 2 | | | | | |
## Domain Status
[Weekly/monthly only. One line per relevant domain. Include Standing Index maintenance status: which indexes are current, which are overdue.]
- Domain 1 — Market: [status / signal]
- Domain 2 — Regulatory: [status / signal]
- Domain 4 — Customer: [status / signal]
- [other domains as relevant]
- Standing Index status: [current / overdue list per Standing-Index-Registry §4.3]
## Implications for Quintuple
[How does this affect strategy, GTM, capital posture, compliance, or architecture? Tie findings to decisions.]
## Recommended Actions
[Explicit and time-bound. Where a recommendation is warranted, state it AND the alternative considered. If no action is warranted, say so explicitly.]
## Sources
[Every source cited above, dated and linked. No finding may cite a source absent here.]
```
━━━━━━━━━ END OF COPYABLE SCAFFOLD ━━━━━━━━━
---
## §3 — Version Control
Amendment authority: Founder only, per [[Research-and-Intelligence-Blueprint-v1.0]] §7. Minor (v1.x): scaffold field/section refinement. Major (v2.0+): a structural change to the briefing format or to the quality-gate fields enforced by the scaffold. The scaffold's required sections (Executive Summary, Key Findings with Type+Confidence+Source, Implications, Recommended Actions, Sources) are the structural enforcement of [[Research-Cadence-and-Outputs-v1.0]] §5 and must not be removed without a Major increment.
---
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; locked-file patch). | Founder |
| v1.0 | 2026-05-26 | Initial authoring. Fifth and final P0 child of the Research & Intelligence Blueprint. Establishes the standard briefing scaffold (Executive Summary / Key Findings / Domain Status / Implications / Recommended Actions / Sources) serving all four briefing types via a type field and per-type emphasis (§2); structurally enforces the [[Research-Cadence-and-Outputs-v1.0]] §5 quality gate through mandatory Type, Confidence, and Source columns in Key Findings and a mandatory Sources section; sets naming, routing, and commit discipline (§1). Built on the skeleton in [[Vault-Master-Architecture-v1.2]] Appendix D.3, hardened to the Research function's §5.4 standards. status: draft pending Founder review. | Founder (Anand Ganesan) — co-authored with the AI Chief Architect |
---
*The format that makes every researchpod briefing consistent, sourced, and decision-ready. When this conflicts with [[Research-Cadence-and-Outputs-v1.0]] or the Blueprint, they win.*
