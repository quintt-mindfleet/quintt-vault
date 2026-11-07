---
title: "AUDIT-FE-003 — quintt-ai/quintt repository state audit prompt"
type: build-packet
doc_kind: audit-prompt
status: active
version: v1.0
date: 2026-11-07
owner: Engineering
agent_scope: internal-exclude
related:
  - "[[BUILD-FE-033-marketing-website-design-system-and-archetypes-v1.0]]"
  - "[[website-site-architecture-and-page-specs-v1.1]]"
  - "[[website-technical-seo-and-discovery-requirements-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-FE-003-quintt-repo-state-audit-prompt-v1.0.md"
tags: [build-packet, audit, recon, repository, website]
---

# AUDIT-FE-003 — Repository state audit prompt

> **A read-only reconnaissance prompt. It produces a report, not a change. Nothing is committed, nothing is pushed, nothing is deleted.**

**Repo:** `https://github.com/quintt-ai/quintt`
**Why:** this repository is live in production. Before a single line of the new website is written, we need to know what already exists, what can be reused, and what will break. Guessing at a live repo's structure is how a rebuild takes a production site down.

---

## 1. Instructions for the Founder

1. Paste **§2** into the other Arena account, in a session with access to `quintt-ai/quintt`.
2. It will run read-only. If it proposes a commit, stop it.
3. Paste its output back here, in full. Do not summarise — the detail is the value.
4. If the repo has a `README`, `CONTRIBUTING`, or `docs/` folder, ask for those verbatim in addition to the report.

---

## 2. The prompt

> You are auditing a **live production website repository** at `quintt-ai/quintt`. This is **read-only reconnaissance**. Do not modify, commit, push, branch, install dependencies, or run migrations. Do not delete anything. If a command would change state, describe it instead of running it.
>
> **Never print secret values.** If you find `.env`, credentials, API keys or tokens, report only the variable *names* and whether each is present. Never the values.
>
> Produce a report in the exact format of §3 below. Where something does not exist, write `ABSENT` — do not infer or assume. Where you are unsure, write `UNCLEAR` and say what you would need to check.
>
> ### A — Repository identity
> 1. Default branch, latest commit hash on it, and its date.
> 2. Is the default branch what is currently deployed to `www.quintt.co.in`? How can you tell? (config, CI, hosting file, or `UNCLEAR`.)
> 3. Total commit count. Date of the first commit.
> 4. All remote branches (names only) and open pull requests.
> 5. Any `README`, `CONTRIBUTING`, `AGENTS.md`, `CLAUDE.md` or `.cursorrules` — quote them in full.
>
> ### B — Stack and toolchain
> 6. Framework and exact version (Next.js / Astro / Vite / CRA / plain HTML…). Read it from `package.json`, not from memory.
> 7. Router model: App Router, Pages Router, file-based, or other. List the route files.
> 8. Language: TypeScript or JavaScript. Is `strict` on in `tsconfig.json`? Quote the tsconfig.
> 9. Package manager and lockfile (npm / pnpm / yarn / bun) and Node version if pinned (`.nvmrc`, `engines`).
> 10. Scripts in `package.json` — verbatim.
> 11. Build command and output directory. Any `output: 'export'` / static export / SSR setting in the framework config — quote it.
>
> ### C — Hosting and deployment
> 12. Where is it deployed? Look for `vercel.json`, `netlify.toml`, `amplify.yml`, `serverless.yml`, `.github/workflows/*`, `Dockerfile`, `buildspec.yml`. Quote each file found.
> 13. DNS/hosting hints in config (custom domains, redirects, headers).
> 14. Environment variable **names** referenced anywhere (`process.env.*`, `import.meta.env.*`, `.env.example`). Names only.
>
> ### D — File tree
> 15. Full tree to **three levels**, excluding `node_modules`, `.git`, `.next`, `dist`, `build`.
> 16. Total file count and total size excluding `node_modules` and `.git`.
> 17. Any directory that looks abandoned, duplicated, or unrelated to the live site.
>
> ### E — Route inventory
> 18. Every route the app currently serves, with the file that produces it.
> 19. For each route: one line on what it currently contains.
> 20. Compare against this target list and mark each `EXISTS` / `ABSENT` / `DIFFERENT`:
> `/` · `/academy` · `/academy/programme` · `/campus` · `/distribution` · `/studio` · `/about` · `/proof` · `/security` · `/status` · `/contact` · `/careers` · `/kaniyan` · `/privacy` · `/terms` · `/refunds` · `/grievance` · `/cookies` · `/accessibility` · `404` · `500`
> 21. Which of these exist today but must **not**: `/edu-os`, `/distributor-os`, `/mindfleet`, or any other legacy product route.
> 22. Any existing redirect configuration — quote it in full.
>
> ### F — Styling and design system
> 23. Styling approach: Tailwind (version?), CSS Modules, styled-components, plain CSS, other.
> 24. Quote `tailwind.config.*` in full if present.
> 25. Quote the global stylesheet(s) in full — especially any `:root` custom properties, colour tokens, or theme layer.
> 26. List every CSS custom property defined anywhere in the repo, with its value.
> 27. Every colour value used in the codebase, with where it appears. Flag any that are hard-coded hex outside a token file.
> 28. Fonts: which families, how loaded (next/font, CDN link, local files). Quote the loading code.
> 29. Any existing dark mode / theme switching.
>
> ### G — Component inventory
> 30. List every component file, with a one-line description of what it renders.
> 31. Which of these exist already, and how close are they: Header · Footer · Button · Eyebrow · Display heading · Dek/lead paragraph · Evidence rail · Spec table · Feature block · Image frame · CTA band · Marginalia · Dense table.
> 32. Any component library or primitives already in use (shadcn, Radix, Headless UI, custom).
> 33. Nav and footer implementation — quote them.
> 34. Which components are shared with anything else, or imported from outside the site.
>
> ### H — Content and data
> 35. How is copy stored: hard-coded in components, MDX, JSON/YAML, a CMS, or a database?
> 36. Any i18n or locale setup.
> 37. Any API routes / server actions / edge functions — list them and what they do.
> 38. Any Supabase or other database client. If Supabase: which project ref (do **not** include keys), which tables are referenced, and where the client is instantiated.
> 39. Every form on the site: where it is, what it submits to, and where the submission lands.
> 40. Analytics: any script present (GA4, Plausible, Umami, Vercel Analytics, other). Quote the integration.
> 41. Any chatbot, widget, or third-party embed.
>
> ### I — Assets
> 42. Everything in `public/` (or equivalent), as a tree.
> 43. Any logo files — format, dimensions, path. **Do not** describe them; list them.
> 44. Favicon set and how it is referenced.
> 45. Any OG/social images.
> 46. Total size of the asset folder.
> 47. Image optimisation setup (`next/image`, `astro:assets`, `sharp`, none).
>
> ### J — SEO and discovery
> 48. Metadata: how are titles and descriptions set? Quote one example.
> 49. `robots.txt` — quote in full.
> 50. `sitemap.xml` — is it static or generated? Quote the generator or the file.
> 51. Does `llms.txt` exist? Quote in full.
> 52. Any structured data / JSON-LD. Quote it.
> 53. Canonical URL handling.
> 54. Any existing 404/500 handling.
>
> ### K — Quality and safety nets
> 55. Linting and formatting config — quote.
> 56. Test setup: framework, how many tests, do they pass?
> 57. Type checking: run it if safe and report the exact error count.
> 58. **Build health:** run the production build and report — does it succeed, how long, output size, and any warnings verbatim. If running a build is unsafe, say so and skip.
> 59. Accessibility tooling present (eslint-plugin-jsx-a11y, axe, pa11y).
> 60. Any pre-commit hooks or CI checks.
>
> ### L — Risk
> 61. What in this repo would break if a new page were added tomorrow?
> 62. What is duplicated, dead, or unreachable?
> 63. What is fragile — the thing most likely to break a production deploy?
> 64. Which files must **not** be touched without the Founder's approval?
> 65. Anything in the repo that contradicts a public claim on the live site today.

---

## 3. Required output format

Return exactly this structure. Tables where asked. No narrative summary at the end.

```
## A — Repository identity
- default branch / head commit / date:
- deployed == default? :
- commits total / first commit date:
- branches:
- open PRs:
- repo instructions found: [quote or ABSENT]

## B — Stack and toolchain
- framework / version:
- router model:
- language / strict:
- package manager / node:
- scripts: [verbatim]
- build command / output dir:
- static export or SSR: [quote or ABSENT]

## C — Hosting
- deployment config: [quote each file or ABSENT]
- env var NAMES only: [...]
- domains / headers / redirects: [...]

## D — File tree
[tree, 3 levels]
- file count / size:

## E — Routes
| route | file | today's content | target match |
|---|---|---|---|
[one row per route]

## F — Styling
- approach / tailwind version:
- tailwind config: [quote]
- global css: [quote]
- custom properties: [list with values]
- hard-coded colours outside tokens: [list]
- fonts: [families + loading code]
- dark mode: [present / ABSENT]

## G — Components
| component | file | what it renders | maps to target # |
|---|---|---|---|
- primitives in use:
- nav: [quote]
- footer: [quote]

## H — Content and data
- copy storage:
- i18n:
- API routes / actions:
- database client: [project ref only if Supabase]
- forms: [where → where it lands]
- analytics: [quote or ABSENT]
- embeds:

## I — Assets
[tree]
- logos: [paths + dimensions]
- favicon / OG:
- optimisation:

## J — SEO
- metadata approach: [one example]
- robots.txt: [quote]
- sitemap: [generator or file]
- llms.txt: [quote or ABSENT]
- JSON-LD: [quote or ABSENT]

## K — Quality
- lint/format: [quote]
- tests:
- type errors: [count]
- build: [result / time / size / warnings]
- a11y tooling:
- CI:

## L — Risk
- breaks on adding a page:
- dead or duplicated:
- fragile:
- do not touch:
- contradicts live claims:
```

---

## 4. What this audit is not

- **Not a plan.** No recommendations, no refactor proposals, no "here's what I'd do". Findings only.
- **Not a change.** Zero commits, zero branches, zero installs.
- **Not a guess.** `ABSENT` and `UNCLEAR` are acceptable answers. Invented file names are not.

---

## 5. What happens with the result

The report decides four things:

| Question | Answered by |
|---|---|
| Amend the existing site, or build alongside and swap? | §A deployed state, §B static export vs SSR, §K build health |
| Which of the 13 components can be reused rather than written? | §G |
| How much of the current token/CSS layer survives? | §F |
| What is the real migration cost for 21 routes and 13 redirects? | §E, §J |

**BUILD-FE-033 is then reissued as v1.1 with the real structure substituted for the assumed one.** It currently specifies `public/` and `src/` as a convention; the audit replaces that with fact.
