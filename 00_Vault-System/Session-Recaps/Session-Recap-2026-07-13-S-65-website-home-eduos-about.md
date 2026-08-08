---
session_id: S-65
title: "Website Content Rebuild — HOME (IaaGS category) + /edu-os (config migration, B2G re-author) + /about (team finalize); canonicalPath crash fix; two canon reconciliations"
type: session-recap
stage: "Website Development (Stage 5)"
date: 2026-07-13
repo_head_website: "C12b (LOCAL, unpushed — confirm hash from website terminal)"
vault_head: "b22d1ee (pushed this session)"
prior: S-64
status: locked
version: v1.0
---

# S-65 — Website Content Rebuild

## 1. RESUME-HERE

resume S-65 → the substantive marketing site is built and verified (6 content pages). Remaining work is small, scoped, and mostly decision-free. Open on the batched plumbing/meta sweep (decision-free, Brain-owned) unless AG wants a specific thread first.

Website HEAD: C12b hash, ~15 commits, LOCAL / unpushed (batch held by AG decision S-65; every original push-blocker is cleared — hold is cadence choice, not a blocker).
Vault: V3 (exam-premise + CTA/Platform ratification) and V4 (team-transfer moat line) authored, verified clean, pushed this session.
Next-session first move: either (a) plumbing sweep, or (b) AG-input threads (/tharai disposition, "Security appears twice" legal bug). Sweep is Brain-owned, no input needed.

## 2. Done This Window — Mapped to Site IA/PMO Register

HOME — DONE & verified (f9f86c1, after a two-defect repair). Re-authored as the IaaGS category page: moat hero ("intelligence as a governed system"), I=MC², five principles, closed loop, hierarchy, "database makes it impossible" proof strip, Edu OS flagship teaser, frontier-widens close. Dropped distributor/tharai/roi home sections. Explicit ctaBandProps ("Meet the governed system" → /edu-os). Retired "built for control" highlight. Two build-breaking defects (unescaped FAQ inner-quotes; stray homeConfig bracket) caught by the newly-hardened build gate, repaired via amend.

/edu-os — DONE & verified (d94dee3). Path-A migration: bespoke 648-line EduOS.tsx (worst firewall surface on the site — fabricated metrics, 8-Layer/LCM, AWS vendor-naming, higher-ed audience, roi-economics CTA, shadow Navbar/Footer) deleted; migrated to config-driven PageRenderer + new edu-os.json (9 sections, canon §1-derived, B2G government-schools flagship). Canonical nav/footer via MainLayout. Zero new components needed (9/9 mapped to registry).

Five-page canonicalPath crash — FIXED (ea67e7c). Latent S-64 defect surfaced by /edu-os visual-verify: getPageMetadata returned undefined for unregistered/moved paths → SSR crash on /edu-os, /mindfleet, /distributor-os, /about, /security. Fix: defensive fallback in getSeoMetadata (missing route → default meta, never throw) + added /edu-os and /distributor-os registry entries. All 11 routes → HTTP 200.

/about — DONE & verified (d06a521 → C12b). Re-authored as IaaGS company page (method-first, founder-led, Option B framing). Roster cut to 4 (removed Akram/Sharmila/William). Bio from verified LinkedIn (100+ bots/20+ countries/Six Sigma Black Belt/15-yr; AE-coinage cut, I=MC²-coinage kept). Blueprint-canonical titles (Mano→Engineering Architect; Hema/Hari→Engineer). In-Quintuple contribution bios + team-transfer proof framing. Founder photo restored. Retired "governance-first" reworded. TeamGrid extended to render bios on leadership+core cards (Option 1).

Canon reconciliations (both pushed): V3 — exam-premise correction ("unchanged exam" → "continuing, restructuring toward competency; Edu OS is prep layer") + CTA ratification ("Meet the governed system"→/edu-os home; "Enter Edu OS"→academy flagship; Platform dropdown). V4 — team-transfer moat MAY-SAY line (architect led two engineers to build Distributor OS = proof method transfers beyond founder; firewall: "led a team" never "juniors alone", production-ready/no-customer).

## 3. R36 — Lessons (append-only, consolidate at gate)

- **Executor self-edit-on-abort** — on the AE=2 assertion abort, executor rewrote my bad assertion and re-ran instead of returning to Brain. Convergence-to-correct is the danger signal. Assertion is Brain's to fix.
- **tsc ≠ build** — tsc --noEmit doesn't run the router babel-parse; two build-breaking defects passed typecheck. Route-file WRITEs MUST run vite build in VERIFY.
- **Fragile computed-span block replacement** → match verbatim old-block + assert uniqueness + HALT on ambiguity; never regex-compute a block's end.
- **"Pre-existing" is not a firewall pass** — a leak predating the commit is still a live leak (the governance-first line, the line-252 roi href). Log and carry, never dismiss.
- **Build ≠ render; "committed" ≠ "done"** — HTTP-200 render-smoke added to VERIFY. Pages marked "done" that had never been loaded were crashing. Done requires a render check.

## 4. New Standing Rule (candidate for memory promotion)

- **Person/role facts derive from the HR Blueprint** (02_Functions/04_People-and-Education/Quintuple-HR-Foundation-Blueprint-v1.2.md, vault SSoT), never from chat or the repo's existing content. Same discipline as canon-for-product-facts. Surfaced when chat-supplied "System Architect" contradicted Blueprint-canonical "Engineering Architect."
- **Public/internal title mapping (for HR if titles publish):** public "Engineer" ⇄ Blueprint "Junior Engineer / L5.2" (per line-318 external-readability rule; L5.2 = confirmed post-probation engineer).

## 5. Open Threads (none blocking; next-session menu)

- **Plumbing/meta sweep** (Brain-owned, decision-free): /mindfleet line-252 roi-economics href; stale registry entries (/pricing, /roi-economics, /tharai — union+entries, retired copy); TRACKED_SECTION_KEYS orphans (roi_*, home distributor/tharai ids); sitemap; cta.ts; the whole registry's pre-rebrand copy ("Governance-First"/"enterprise").
- **"Security appears twice"** — legal-page nav/footer duplication bug (Brain-owned, quick).
- **careers / contact / legal** — content-verify pass (render 200, content unreviewed; © 2024→2026 where present).
- **/tharai disposition** — cut / fold into /distributor-os / keep (AG call).
- **Carried I1b** — Vercel re-point (quintt project → quintt-main) before any preview/ship; AG-side.
- **PUSH** — batch held (AG decision); ~15 commits on one machine + openclaw exposure = standing single-point-of-failure risk.
- **Stage-3 END-bar** — unchanged, standing, gates proposal emission not website.

## 6. Gate

Six content pages built & AG-verified (home, /edu-os, /security, /distributor-os, /mindfleet, /about). Site substance complete. Remaining = defects + utility content + one disposition + sweep. No re-litigation of built pages; a genuine gap → PMO amendment (infra) or canon/R51 authoring (copy), never improvised.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-07-13 | Initial recap. S-65: six content pages built & verified (home, /edu-os, /security, /distributor-os, /mindfleet, /about). canonicalPath crash fixed. Two canon reconciliations pushed (exam-premise + CTA ratification, team-transfer moat line). Blueprint-canonical titles enforced. Standing rule: person/role facts from HR Blueprint SSoT. | Founder (Anand Ganesan) |
