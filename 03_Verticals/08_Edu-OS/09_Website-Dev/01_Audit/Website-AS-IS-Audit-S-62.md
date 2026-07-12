---
title: "Website AS-IS Audit — quintt-main — S-62"
type: website-audit
status: locked
stage: "Website Development / Stage-1 AUDIT"
session_id: S-62
governing_ruling: "S-62 moat reframe — legacy 'Governed OS for AI' retired; permanent moat = 'Intelligence as a Governed System' (I=MC², Edu OS flagship, custody invariant / ADR-P006)."
authority_note: "This audit is EVIDENCE of the AS-IS, not authority for the TO-BE. Authority for all public claims is R51. Verdicts are diagnostic, not the site plan."
firewall: "Internal-exclude. Records leaks by name. Never a source for public copy."
last_updated: 2026-07-11
owner: Anand Ganesan
---

# Website AS-IS Audit — quintt-main — S-62

## 1. Governing lens
Legacy moat retired per S-62. New permanent spine: Intelligence as a Governed System / I=MC² / Edu OS. Distributor OS demoted from the pitch (product, no live customer). Every verdict below is against the new spine. GATE TO STAGE 2: confirm R51 headline carries "Intelligence as a Governed System"; if not, that is an R51 amendment (Register-B) that MUST precede canonical authoring.

## 2. Structural AS-IS
- Stack: Vite 7 + React 18 + TanStack Start/Router + Nitro SSR + Tailwind + shadcn/Radix; Vitest + Playwright. Chassis is sound — KEEP.
- Content model: structured — src/content/*.json (9) + src/data/commercial/* (14) + src/config/*. Greppable/excisable.
- DEPLOY DIVERGENCE (top infra risk): production serves from remote `vercel-origin` (repo `quintt`), 2 commits ahead of `origin` (`quintt-main`, HEAD f58e060). Fixes to quintt-main do NOT ship until the deploy repo is unified. Live host = Vercel, US edge — contradicts in-India posture; Vercel→Fly pending.

## 3. Per-surface verdict register
[Brain: insert the full table from the S-62 chat — surface | source | AS-IS claim | verdict — verbatim.]

## 4. Firewall leak register (ranked)
1. src/features/roi/** + src/config/roi-assumptions.ts — model + value constants (0.15/0.35/0.60/0.80, 45000, 0.14) ship client-side → CUT feature, not route.
2. /pricing literals (INR 14,999 / 49,999) → CUT.
3. "₹500Cr" scenario string (roi-economics.json) → CUT.
4. Fabricated benchmarks (12,847; +400%; +45–60%; −70%; 100%) across home/mindfleet/distributor/edu → CUT/caveat.
Repo-wide ₹/INR literals exist ONLY in roi-assumptions.ts (Block-5 grep). Leak is contained.

## 5. Cross-cutting defects
© 2024 (EduOS) vs © 2026; Lovable lovable.app OG image as global social card; AG bio unverified claims (MF-2 verify-or-cut); LinkedIn /company/mindfleet brand split; Crunchbase sameAs unverified.

## 6. Infra tail (Stage-3 discipline)
Deploy-repo unification; Vercel→Fly migration; academy/app/try cutover; B2C teardown; Wix "pointing away"; Vercel detach. Reconcile against R33 tail at the site PMO.

## 7. Salvage
Keep: chassis, careers.json. Re-vertical: security.json doctrine (closest asset to new moat). No Edu-OS salvage in snapshot branch (SEO/schema only).

## 8. Reconciliation items → Stage 2 (canonical)
- R51 moat-headline traceability (the Stage-1→2 gate).
- Site-spine question (company-led vs Edu-OS-led) — founder narrative-intent call.
- Edu-OS product-model contradictions: (a) higher-ed vs schools-7-12/B2G; (b) platform-as-issuer vs institution-as-issuer; (c) Bedrock-named vs Sarvam-30B. (a)/(b) = possible intent-drift, founder logic/vision check.
- Disposition of retired vocabulary (Autonomous Enterprise, LCM, 8-Layer, Distributor OS, other verticals) — canonical decision vs R51.

## 9. Not decided here
This audit does not author the new site. It fixes the AS-IS and the excision list. The TO-BE begins at the Canonical-Facts layer, gated on §1 and §8.
