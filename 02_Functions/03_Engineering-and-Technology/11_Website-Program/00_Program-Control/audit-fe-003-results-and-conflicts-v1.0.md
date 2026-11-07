---
title: "AUDIT-FE-003 Results — Repository Reality and Conflicts"
type: decision-log
status: locked
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, pmopod]
related:
  - "[[AUDIT-FE-003-quintt-repo-state-audit-prompt-v1.0]]"
  - "[[website-decision-register-v1.0]]"
  - "[[BUILD-FE-033-marketing-website-design-system-and-archetypes-v1.0]]"
  - "[[website-technical-seo-and-discovery-requirements-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/audit-fe-003-results-and-conflicts-v1.0.md
tags: [audit, recon, repository, conflicts, infrastructure]
---

# AUDIT-FE-003 Results — Repository Reality and Conflicts

Recorded 7 November 2026 from the read-only audit of `quintt-ai/quintt` (main @ `d447463`, 9 Oct 2026, 79 commits, 286 files / 32 MB).

**Headline: the repo is a usable skeleton wearing the exact aesthetic we rejected — and it deploys somewhere the vault never knew about.**

---

## 1. The stack as it actually is

| | Reality | Vault assumed |
|---|---|---|
| Framework | **Vite 7 + React 18 + TanStack Start / Router**, Nitro `node_server` | Undefined ("Next.js, Astro or Vite") |
| Rendering | **SSR via Node**, `.output/server/index.mjs` | Static export on CloudFront + S3 |
| Hosting | **Fly.io** — app `quintt-official-website`, `primary_region = "sin"` (Singapore) | **AWS `ap-south-1` (Mumbai)** |
| Styling | Tailwind 3.4, HSL custom properties, `darkMode: class` | — |
| TypeScript | `strict: false`, `noImplicitAny: false`, `strictNullChecks: false` | — |
| CI | **None.** No `.github/workflows`, no pre-commit hooks | — |
| Tests | Vitest, 8 files / 18 cases — **never run in this checkout** | — |
| Build | **Unverified.** `node_modules` absent, build was not run under the read-only constraint | — |

The framework is fine. TanStack Start gives us SSR, file-based routes and Nitro's server presets, so the AWS move is a preset change, not a rewrite.

---

## 2. Route delta

**Exists and matches target (12):** `/`, `/academy`, `/about`, `/proof`, `/security`, `/contact`, `/careers`, `/privacy`, `/terms`, `/accessibility`, `404`, `500`.

**Missing, must be built (9):** `/academy/programme`, `/campus`, `/distribution`, `/studio`, `/status`, `/kaniyan`, `/refunds`, `/grievance`, `/cookies`.

**Exists and must die (5):** `/edu-os`, `/distributor-os`, `/mindfleet`, `/mindfleet/edu-os`, `/mindfleet/distributor-os`.

Every one of the five contradicts a locked decision — D-NAME-03, D-NAME-04, D-NAME-06. They are live in production today.

---

## 3. The design collision

The repo's token layer is a **completely different visual system** from the one ratified on 7 November, and it is the aesthetic the Founder rejected as AI slop:

| Repo token | Value | Our register |
|---|---|---|
| `--amethyst` | `271 38% 60%` (violet) | No violet. Single accent only |
| `--topaz` | `39 80% 52%` (amber) | None |
| `--verdant` | `149 28% 51%` | Replaced by governed teal `#0F5F54` |
| `--crimson` | `0 50% 54%` | None |
| `--deep-1…4` | near-black blues | `--inverse #13182A` only |
| `--aurora-overlay-home` | violet radial gradients | **Gradient orbs are banned** |
| `--shadow-glow-*` | four coloured glows | **No shadows, anywhere** |
| `--glass-*` | glassmorphism set | No glass |
| `darkMode: class` | full dark theme | White canvas, dark bands only |

**Nothing in this layer survives.** It is not a modification; it is a replacement of `src/index.css` and `tailwind.config.ts`.

Also present: five font families loaded two different ways — Inter, JetBrains Mono (CSS import), IBM Plex Mono, Manrope, Space Grotesk (`__root.tsx` link). Our system needs two.

---

## 4. Component disposition

62 components exist. Most are bespoke "illustrated diagram" sections built for the rejected aesthetic.

| Disposition | Components | Note |
|---|---|---|
| **Reuse, redesign** | `canonical/Navbar`, `canonical/Footer`, `CTABand`, `FeatureGrid`, `EvidenceBlock`, `SectionShell`, `LegalPageTemplate` | Config-driven and sound; visual layer replaced |
| **Rewrite** | `HeroSection` | Structure usable, must become the six-slot hero |
| **Retire** | ~20 diagram sections — `AboutConstitution`, `MarkMeaningDiagram`, `LayerStack`, `StrategicBridgeDiagram`, `GovernedSubstrateDiagram`, `PersonaBridge`, `DoctrineGridSection`, `FlagshipReveal`, plus `DossierStack`, `ProofGallery`, `MechanismDetailPanel` | These are the AI-slop layer. Deleting them is the work |
| **Delete outright** | `RequestAccessModal`, `Navbar.tsx` (old duplicate), `AuthPageRoute` | See §5 |
| **Build new** | Button · Eyebrow · Display/Dek · Evidence rail · Spec table · Surface frame · Marginalia · Dense table | 8 of our 13 do not exist |

---

## 5. Six conflicts between the repository and the vault

| # | Conflict | Consequence |
|---|---|---|
| **C-1** | **Deployed to Fly.io `sin` (Singapore), not AWS `ap-south-1`** | C20 in the claim register says AWS Mumbai. If the supply chain page or privacy notice asserts India residency today, **it is false**. Blocking |
| **C-2** | **Contact form writes to Supabase `adbmjmkguhzcaxjeldxq`** — a project this programme has never seen. We assumed `zhjwxamqeypgtvbvwcpd` | Lead data is landing in an unexamined project via an RPC (`create_contact_submission`) whose schema is not in the repo. Blocking |
| **C-3** | **`RequestAccessModal` fakes its submit** — a 2.2-second timer, then a local success state, no network call | A form that lies to the user, on a site selling verifiability. It appears unreferenced, but confirm before deleting |
| **C-4** | **GA4 and Meta Pixel adapters exist**, gated on `VITE_GA4_MEASUREMENT_ID` / `VITE_META_PIXEL_ID` | D-SEO-02 rules privacy-first, cookieless Umami. If either ID is set in production, we have a live consent problem. Names only were audited — values unknown |
| **C-5** | **`llms.txt` says "MindFleet Academy is Edu OS's live student-learning persona"** | Contradicts D-NAME-08 and D-NAME-02. Also stale on FDE. Already known, now confirmed in the shipped file |
| **C-6** | **Two canonical mechanisms** — root shell and `SeoHead` both emit canonical URLs | Duplicate tags in the head. Cheap to fix, but it is a defect today |

---

## 6. Risk that must be closed before the first commit

1. **Does it build?** `npm ci && npm run build` has not run. If `main` does not build, that is the first task, not the redesign.
2. **What is actually deployed?** No deployment workflow exists, so the live commit cannot be determined from the repo. Fly.io release history or the deployed build ID (`VITE_BUILD_ID`, `VITE_RELEASE`) will answer it.
3. **Which Supabase project holds live leads?** C-2 above.
4. **Where is the site going to run?** Fly.io Singapore is incompatible with the India-residency claim. Either the app moves to `ap-south-1` and onto AWS as decided, or the claim changes. **This is a founder decision, not an engineering one.**

---

## 7. What the audit changes in the plan

| Was | Now |
|---|---|
| Build a static site on CloudFront + S3 | Amend an SSR Node app; retarget Nitro's preset to `aws-lambda` or containerise on ECS |
| Assume `public/` + `src/` | Measured structure recorded in BUILD-FE-033 §14 |
| Write 13 components from scratch | Reuse 7, rewrite 1, build 8, delete ~25 |
| 21 routes to create | 9 to create, 12 to rework, 5 to retire with 301s |
| "Design system already documented" | The live design system must be **replaced**, not extended |
| Secrets and data understood | One Supabase project (`adbmjmkguhzcaxjeldxq`) is unexamined and holding live enquiries |

---

## 8. Verdict

**Amend in place.** The skeleton is good — routing, SSR, config-driven nav and footer, JSON-LD, content JSON, a legal template, a real Supabase edge function. That is more than a rebuild would start with.

What must not be preserved is the visual layer and the ~25 bespoke diagram components built on it. They are the slop, and they are what is live.
