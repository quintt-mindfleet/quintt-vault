---
title: "Work Order #0 — Live Repo Audit (read-only)"
type: system-document
status: living
version: v1.0
last_updated: 2026-12-10
owner: "Anand Ganesan (Founder & MD)"
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[website-ia-restructure-and-navigation-spec-v1.0]]"
  - "[[website-narrative-strategy-v0.1]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/05_Build/work-order-00-repo-audit.md"
tags: [website, build, work-order, audit, arena2]
---

# Work Order #0 — Live Repo Audit (read-only)

> **How this works:** this document is self-contained. The Founder pastes it into the coding agent (Arena 2) configured on the `quintt-ai/quintt` repository. Arena 2 produces the report below and returns it as a single markdown reply. No code changes. The reply is relayed back for verification before any work order proceeds.

---

## Context (what Arena 2 needs to know)

- We are **reworking the official Quintuple website (quintt.co.in) in this same repository — not building from scratch.** The current site is live on AWS; deployment infrastructure is deliberately out of scope until development completes.
- Direction is settled: **immersive and interactive** (spring-based motion, full funnel), not a static brochure. Stack decision on record: Next.js + Motion — but the audit must report what is *actually* here, including if it differs.
- Design decisions already made (do not re-open): palette = deep plum `#3D1219` / rice white `#F7E9D7` / matcha green `#95CA41`; typography = Bricolage Grotesque headings + Atkinson Hyperlegible Next for body/UI/numbers.
- Page inventory for the release is fixed (18 published URLs): rebuild `/`, `/about`, `/academy`, `/academy/programme`; carry+restyle `/campus`, `/distribution`, `/studio`, `/careers`; refresh `/security`, `/contact` + 6 legal pages (`/privacy`, `/terms`, `/refunds`, `/cookies`, `/grievance`, `/accessibility`); restore `/proof`; create static `/kaniyan`; **retire `/platform/mindfleet` and `/platform/architecture` → 301 to `/about#architecture`**; `/status` excluded; 404/500 keep a no-dead-end block.
- Your output feeds a design/build pipeline: another agent verifies every later change against this audit. Accuracy and completeness matter more than brevity.

## Task

**Read-only audit. Zero file changes. `main` stays untouched.** Do not install, upgrade, regenerate lockfiles, run formatters, or create branches/commits/PRs. Inspection commands (`cat`, `ls`, `git log`, `npm ls`, reading configs) are expected; anything that writes is not.

Produce ONE markdown report with sections **A–J** exactly as specified:

**A — Repository basics**
Default branch; last 10 commits (hash, date, message); total commit count; primary language; package manager in use (lockfile type); Node version files (`.nvmrc`, `engines`, CI config); full contents of `package.json` scripts block; complete dependency + devDependency list with installed versions.

**B — Framework and routing**
Framework and major version; router type (App Router / Pages Router / other); a table mapping **every route file → URL path** (use the file tree, not guesses); how dynamic routes and catch-alls work; whether any i18n/routing middleware exists.

**C — Live URL behaviour**
For each of these, report the HTTP status and final URL after redirects: the18 sitemap URLs (`/`, `/about`, `/careers`, `/security`, `/contact`, `/academy`, `/academy/programme`, `/campus`, `/distribution`, `/studio`, `/platform/mindfleet`, `/platform/architecture`, `/privacy`, `/terms`, `/refunds`, `/cookies`, `/grievance`, `/accessibility`) plus `/proof`, `/status`, `/kaniyan`, `/sitemap.xml`, `/robots.txt`, a nonsense path (404 behaviour). Use `curl -sIL -o /dev/null -w '%{http_code} %{url_effective}\n'` or equivalent.

**D — Styling and design system**
Styling approach (CSS modules / Tailwind / styled-components / plain CSS…); any existing token/variable system (list the actual colour variables and font stacks found); component library in use; dark/light mode handling; where global styles live.

**E — Components**
Inventory of reusable components (path + one-line purpose each); layout/chrome components (header, footer, nav, CTA band); anything obviously page-specific that is masquerading as shared.

**F — Redirects and hosting**
How redirects are currently implemented (config file excerpts); hosting/deployment configuration present in the repo (AWS config, CI/CD workflows, Dockerfile, `next.config` output mode, etc. — report what exists, do not evaluate); domain/canonical configuration if visible.

**G — Quality tooling**
Linters, formatters, test frameworks and their configs; coverage if reported; accessibility tooling if present; performance budgets if present; CI status of latest commit if visible from configs.

**H — Content wiring**
Where page copy lives (hardcoded in components / MDX / CMS / JSON); whether a sitemap generator exists; how metadata/SEO tags are set per page; where images/assets are stored and how they are referenced.

**I — Debt and risk list**
Facts only: dead code paths, duplicated styles/components, outdated or vulnerable-looking dependencies (name them), TODO/FIXME comments (count + notable examples), any hardcoded URLs or env secrets *patterns* (do not print secret values), anything that would block an immersive redesign (e.g., server-rendering constraints, CSS-in-JS locks, router limitations).

**J — Rework approach facts**
Purely factual notes that constrain the rework: how many pages would change per the inventory above (map your B findings to the inventory), estimated shared-component reuse, and any structural obstacle you observe. **No proposals, no opinions, no design commentary** — the brain on the other side designs; you report.

## Constraints

1. Read-only. No writes, no commits, no dependency changes, no formatting.
2. Facts with file paths and exact versions. If something does not exist, write **"not present"** — never infer.
3. Do not paste secret values (env files: list variable *names* only).
4. Report in one markdown reply, sections A–J in order.
5. If a section genuinely cannot be answered (e.g., no CI exists), say so in that section and move on.

## Acceptance (how this gets verified)

- Sections A–J all present, in order.
- Section B route table matches the actual file tree (spot-checked against 3 routes).
- Section C covers all27 URLs with real status codes.
- Section A dependency versions exact (cross-checked against `package.json` / lockfile).
- Zero changes to the repository (verified by `git status` clean on `main`).
- Section I contains at least the debt items visible from grep (TODO/FIXME counts etc.), not a generic list.

## After this work order

Verified output becomes the basis for: Work Order #1 (design-system scaffolding: tokens + typography + chrome), issued separately. Do not begin WO#1 from this order.

---

*Work Order #0 · issued 2026-12-10 · relay mode (Founder pastes this document into Arena 2; report returns via the Founder) · source authority: [[website-ia-restructure-and-navigation-spec-v1.0]] + [[website-narrative-strategy-v0.1]]*
