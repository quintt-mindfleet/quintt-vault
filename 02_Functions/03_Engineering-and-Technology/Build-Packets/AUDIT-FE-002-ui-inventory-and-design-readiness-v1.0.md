---
title: "AUDIT-FE-002 — UI inventory and design-system readiness"
type: build-packet
doc_kind: audit
status: active
version: v1.1
date: 2026-11-05
owner: Engineering
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-FE-002-ui-inventory-and-design-readiness-v1.0.md"
tags: [build-packet, audit, read-only, frontend, design-system]
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[AUDIT-FE-001-academy-frontend-v1.0]]"
  - "[[BUILD-PLATFORM-027-closing-the-platform-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# AUDIT-FE-002 — UI inventory and design-system readiness

> **This packet has one question above all others:** **is the frontend's visual language actually a system, or is it a set of page-level decisions that happen to look similar?** **The design workstream cannot start until that is answered with counts, not opinion.**

**Read-only. Nothing in this packet changes the repository.**

---

## RULES — read before running anything

1. **READ-ONLY.** Create, modify, move or delete no file. No commit, push, install, build, deploy or configuration change. If a step appears to need a write, stop and report the step number.
2. **NO SECRETS.** Never print the value of an environment variable, token or key. Names only. Redact anything that looks like a credential.
3. **VERBATIM OUTPUT.** For each step print a heading `=== STEP n ===` then the raw output between `BEGIN` and `END` markers. Do not summarise, reformat or tidy. No commentary inside the markers.
4. **NO FIXES.** If a command fails, paste the error and continue. Do not repair anything, even when the fix is obvious. An audit that fixes what it finds has destroyed the evidence.
5. **RESPECT THE BOUNDS.** Do not remove a `| head -N`.
6. **STAY IN THIS REPOSITORY.** Do not read `~/.ssh`, `~/.aws`, `.env` values, or sibling repositories.

---

## CONTEXT — what this repository is (you have not seen it before)

**`academy-frontend` is the learner-facing web application of MindFleet Academy, a governed-learning platform operated by Quintuple MindFleet.** **It is a TypeScript React application using TanStack Router (`routeTree.gen.ts` is generated — do not edit it), built with Vite and served from a Docker image on an AWS Lightsail instance.**

**Facts that are settled and are not yours to change during this audit:**

- **The API is live and complete.** **Do not propose API changes.** **No endpoint needs adding, altering or removing for the design work.**
- **Prices come from the API.** **There is no price literal anywhere in `src/`, and adding one is a defect.** **The catalogue is `GET /v1/programmes` plus `GET /v1/offers`; the bundle ("Both programmes") is an offer, not a programme.**
- **GST is never shown on a card.** **A ruling removed `+ GST (₹X)` from every surface.**
- **Payment status copy comes from the API** (`status_label`: "Paid", "Not completed"). **The screen renders it; it does not invent its own.**
- **Preference writes return `201`, not `200`.** **A mutation that accepts only `200` is a bug, not a tolerance.**
- **No invoice download exists, because no GSTIN exists.** **Do not add a control that would issue a receipt that cannot lawfully be issued.**
- **This audit is the FIRST step of a design workstream.** **No styling decision is being made in it.** **You are producing an inventory and a readiness verdict.**

**Known live symptom, which Step 3 exists to diagnose:** **on `/dashboard`, scrolling horizontally slides page content underneath the fixed left sidebar, and a large decorative ring graphic sits in the page's right-hand negative space.** **The owner's words: "when I scroll to right the content gets overlapped by the side bar."** **Do not fix it. Find its cause in the layout code.**

---

## Step 1 — Identity

**Expect:** branch, a 40-character SHA, dirty state, recent commits.

```bash
pwd
git rev-parse --show-toplevel
git rev-parse --abbrev-ref HEAD
git rev-parse HEAD
git status --porcelain=v1 | head -40
git log -10 --format='%H|%ad|%an|%s' --date=iso-strict
git remote -v | sed -E 's#//[^@/]*@#//***REDACTED***@#'
```

---

## Step 2 — Toolchain and styling stack

**Expect:** Node and package manager versions; **whether Tailwind is present and at which major version** (Tailwind v4 declares theme values in CSS with `@theme`, v3 uses `tailwind.config.js`); and **the full list of styling dependencies**. **This decides whether a token file written in `@theme` syntax can be adopted directly or must be translated.**

```bash
node -v
npm -v 2>/dev/null || echo "no npm"
ls -1 package-lock.json pnpm-lock.yaml yarn.lock bun.lockb 2>/dev/null || echo "no lockfile"
echo "--- styling / ui deps ---"
grep -nE '"(tailwindcss|@tailwindcss/[a-z]+|postcss|autoprefixer|styled-components|@emotion/react|sass|class-variance-authority|clsx|tailwind-merge|radix-ui|@radix-ui/[a-z-]+|shadcn|framer-motion|motion|lucide-react|@heroicons/[a-z]+)' package.json | head -30
echo "--- tailwind config present? ---"
ls -1 tailwind.config.* postcss.config.* vite.config.* 2>/dev/null
echo "--- tailwind version resolved ---"
grep -E '"version"' node_modules/tailwindcss/package.json 2>/dev/null | head -2
```

---

## Step 3 — **The app shell: where does the overlap come from?** (the decisive structural check)

**Expect:** a single shell component, a layout that declares how the sidebar and the main column relate, and **one of two causes** for the horizontal-scroll symptom — either the main column is not offset by the sidebar's width, or nothing constrains `overflow-x` and an oversized decorative element widens the document.

**Print the shell and the global stylesheet in full if they are short.** **These are the files whose exact class strings decide the fix.**

```bash
echo "--- shell / layout candidates ---"
find . -path ./node_modules -prune -o -path ./dist -prune -o -type f \( -name '*.tsx' \) -print 2>/dev/null \
  | grep -iE 'shell|layout|sidebar|nav|frame|chrome|app' | head -20

echo "--- AppShell.tsx (first 250 lines) ---"
sed -n '1,250p' src/components/AppShell.tsx 2>/dev/null || echo "NOT FOUND at src/components/AppShell.tsx"

echo "--- global stylesheet candidates ---"
find . -path ./node_modules -prune -o -type f -name '*.css' -print 2>/dev/null | head -20

echo "--- global stylesheet contents (bounded) ---"
for f in $(find . -path ./node_modules -prune -o -type f -name '*.css' -print 2>/dev/null | head -3); do
  echo "### FILE: $f"
  sed -n '1,160p' "$f"
done

echo "--- sidebar geometry: every fixed/sticky/absolute/offset utility in the shell ---"
grep -nE '\b(fixed|sticky|absolute|inset-|left-|right-|ml-|pl-|w-\[|w-64|w-72|w-80|translate-x)' src/components/AppShell.tsx 2>/dev/null | head -60

echo "--- overflow declarations anywhere in src ---"
grep -rnE 'overflow(-x|-y)?-' src --include='*.tsx' --include='*.css' 2>/dev/null | head -40

echo "--- anything wider than the viewport: large fixed widths and full-bleed negatives ---"
grep -rnE 'w-screen|-mx-|min-w-\[?[0-9]{3,}|max-w-none|100vw' src --include='*.tsx' --include='*.css' 2>/dev/null | head -40

echo "--- the decorative ring graphic: where does it come from? ---"
grep -rniE 'ring|orb|halo|blur-|bg-gradient|opacity-[0-9]|pointer-events-none' src --include='*.tsx' 2>/dev/null | head -40
find . -path ./node_modules -prune -o -type f \( -name '*.svg' -o -name '*.png' -o -name '*.webp' \) -print 2>/dev/null | grep -v dist | head -20
```

**Report, in one sentence each, without proposing a fix:** where the sidebar is positioned, how the main column is offset from it, and what could make the document wider than the viewport.

---

## Step 4 — Route and screen inventory

**Expect:** a file per route under `src/routes`, and a total. **This is the surface list the design workstream will be scheduled against.**

```bash
echo "--- route files ---"
find src/routes -type f \( -name '*.tsx' -o -name '*.ts' \) 2>/dev/null | grep -v routeTree | sort | head -80
echo "--- count ---"
find src/routes -type f \( -name '*.tsx' -o -name '*.ts' \) 2>/dev/null | grep -v routeTree | wc -l
echo "--- generated route tree: is it committed? ---"
ls -la src/routeTree.gen.ts 2>/dev/null
echo "--- route paths declared in the tree (read-only) ---"
grep -oE "path: '[^']*'" src/routeTree.gen.ts 2>/dev/null | head -60
```

---

## Step 5 — Component inventory, and the duplication census

**Expect:** a `components/` tree with subfolders by domain, and **a number that matters: how many route files build UI out of raw markup instead of shared primitives.** **The owner's observation is "the components are manually included page wise, but we need to have global styles and components" — this step tests whether that is true.**

```bash
echo "--- component tree ---"
find src/components -type f -name '*.tsx' 2>/dev/null | sort | head -80
echo "--- components per folder ---"
find src/components -type f -name '*.tsx' 2>/dev/null | sed -E 's#(src/components/[^/]+)/.*#\1#' | sort | uniq -c | sort -rn
echo "--- total component files ---"
find src/components -type f -name '*.tsx' 2>/dev/null | wc -l

echo "--- is there a primitive layer? ---"
ls -1 src/components/ui 2>/dev/null || echo "NO src/components/ui DIRECTORY"

echo "--- page-level raw markup census (the duplication number) ---"
for f in $(find src/routes -type f -name '*.tsx' 2>/dev/null | grep -v routeTree); do
  d=$(grep -c '<div' "$f" 2>/dev/null | tr -d ' ')
  echo "$d  $f"
done | sort -rn | head -25

echo "--- how many route files import from components/ at all ---"
grep -rlE "from '(@/components|\.\./components|~/components)" src/routes --include='*.tsx' 2>/dev/null | wc -l

echo "--- most-imported components (the real primitive set, by usage) ---"
grep -rhoE "from '[^']*components/[^']+'" src --include='*.tsx' 2>/dev/null | sed -E "s#from '##;s#'##" | sort | uniq -c | sort -rn | head -30
```

---

## Step 6 — Token census: does a design system exist in code?

**Expect:** either a small set of declared CSS custom properties used consistently, or the absence of one. **Report counts as printed. Do not interpret.**

```bash
echo "--- every CSS custom property defined ---"
grep -rhoE -- '--[a-z0-9-]{2,}:' src/styles src/*.css 2>/dev/null | sort | uniq -c | sort -rn | head -60
echo "--- count of DISTINCT custom properties defined ---"
grep -rhoE -- '--[a-z0-9-]{2,}:' src/styles src/*.css 2>/dev/null | sort -u | wc -l
echo "--- are they used? occurrences per property, in src ---"
grep -rhoE -- 'var\(--[a-z0-9-]+\)' src --include='*.tsx' --include='*.css' 2>/dev/null | sort | uniq -c | sort -rn | head -40
echo "--- tailwind @theme block, if any ---"
grep -rn '@theme' src 2>/dev/null | head -10
echo "--- arbitrary-value tailwind utilities (a system that is bypassed) ---"
grep -rhoE '\[(#[0-9a-fA-F]{3,8}|[0-9]+px)\]' src --include='*.tsx' 2>/dev/null | sort | uniq -c | sort -rn | head -30
echo "--- total arbitrary-value utility occurrences ---"
grep -rhoE '\[(#[0-9a-fA-F]{3,8}|[0-9]+px)\]' src --include='*.tsx' 2>/dev/null | wc -l
```

---

## Step 7 — Colour and typography census

**Expect:** the real palette as it exists in code — **not the palette anyone intended** — plus which fonts are actually loaded. **The owner's brief is "white and gold is not giving the WOW factor"; this step says exactly how much gold there is and where it lives.**

```bash
echo "--- raw hex literals, by frequency ---"
grep -rhoE '#[0-9a-fA-F]{3,8}\b' src --include='*.tsx' --include='*.css' 2>/dev/null | tr 'A-F' 'a-f' | sort | uniq -c | sort -rn | head -40
echo "--- count of distinct hex literals ---"
grep -rhoE '#[0-9a-fA-F]{3,8}\b' src --include='*.tsx' --include='*.css' 2>/dev/null | tr 'A-F' 'a-f' | sort -u | wc -l
echo "--- where gold/amber-ish values appear ---"
grep -rniE '#(f[0-9a-f]{2}[0-9a-f]{2}[0-9a-f]{2})|amber|gold|yellow|accent' src --include='*.tsx' --include='*.css' 2>/dev/null | head -30
echo "--- fonts declared or loaded ---"
grep -rniE "font-family|@font-face|fonts.googleapis|@fontsource|woff" src index.html 2>/dev/null | head -30
echo "--- tailwind font utilities in use, by frequency ---"
grep -rhoE '\bfont-(sans|serif|mono|[a-z-]+)\b' src --include='*.tsx' 2>/dev/null | sort | uniq -c | sort -rn | head -20
```

---

## Step 8 — State and interaction coverage

**Expect:** a count per state. **A design system that has colours but no defined focus, hover, disabled, error, empty and loading states is a palette, not a system.**

```bash
for s in 'hover:' 'focus:' 'focus-visible:' 'disabled:' 'aria-' 'placeholder:' 'sr-only' 'animate-' 'skeleton' 'spinner' 'role="alert"' 'aria-live'; do
  n=$(grep -rhoF "$s" src --include='*.tsx' 2>/dev/null | wc -l | tr -d ' ')
  echo "$s : $n"
done
echo "--- error / empty / loading copy, to see whether these are designed or improvised ---"
grep -rniE '"(something went wrong|no results|nothing here|loading|try again|unavailable)[^"]*"' src --include='*.tsx' 2>/dev/null | head -25
```

---

## Step 9 — Responsive and overflow behaviour

**Expect:** the breakpoints in use, and **whether the sidebar collapses at all**. **The overlap symptom is usually a desktop-only artefact that hides a missing responsive rule.**

```bash
echo "--- breakpoint utilities in use, by frequency ---"
grep -rhoE '\b(sm|md|lg|xl|2xl):' src --include='*.tsx' 2>/dev/null | sort | uniq -c | sort -rn
echo "--- mobile nav / drawer / hamburger ---"
grep -rniE 'hamburger|drawer|sheet|mobile|isOpen|toggle' src/components/AppShell.tsx src/components/*.tsx 2>/dev/null | head -25
echo "--- viewport meta ---"
grep -n 'viewport' index.html 2>/dev/null
```

---

## Step 10 — Accessibility and semantics baseline

**Expect:** counts only. **This audit does not judge quality; it establishes the floor the design workstream must not fall below.**

```bash
for s in '<button' '<a ' '<input' '<label' 'htmlFor' 'aria-label' 'aria-describedby' '<h1' '<h2' '<h3' 'tabIndex' 'onClick={'; do
  n=$(grep -rhoF "$s" src --include='*.tsx' 2>/dev/null | wc -l | tr -d ' ')
  echo "$s : $n"
done
echo "--- div-with-onClick (a button that is not a button) ---"
grep -rnE '<div[^>]*onClick' src --include='*.tsx' 2>/dev/null | wc -l
echo "--- images without alt ---"
grep -rnE '<img(?![^>]*alt=)' src --include='*.tsx' 2>/dev/null | head -10
```

---

## Step 11 — Negative evidence

**Three searches whose correct result is nothing. A search that has never returned empty may be broken.**

```bash
echo "--- (a) price literals in src: EXPECT NOTHING ---"
grep -rnE '(₹[0-9]|Rs ?[0-9]|1500000|1000000|15000\b|10000\b)' src --include='*.tsx' --include='*.ts' 2>/dev/null | head -20

echo "--- (b) tax wording on a card, case-sensitive: EXPECT NOTHING ---"
grep -rn 'GST' src --include='*.tsx' 2>/dev/null | head -20

echo "--- (c) any second price formatter: EXPECT at most one definition ---"
grep -rnE 'function .*(formatPrice|formatCurrency|toLocaleString)' src --include='*.ts' --include='*.tsx' 2>/dev/null | head -10
```

**Report each as EMPTY or NOT EMPTY, verbatim.**

---

## Step 12 — Boundaries of this audit

**What this packet does not examine, and why:**

- **It does not run the application, take screenshots, or judge any screen visually.** **Visual judgement is the next packet's job, after the shell is fixed.**
- **It does not run `npm run build`, `typecheck` or tests.** **A build is a write (it produces `dist/`).** **Build state is known good at the audited commit.**
- **It does not read `dist/`, `node_modules/`, `test-results/` or `e2e/` output.**
- **It does not evaluate any external style reference.** **None is present in this repository.**
- **It does not propose or apply any styling change.**

---

## Step 13 — Evidence bundle

**Thirteen parts. Parts 1–10 are canonical and must all appear. Fill from output already printed, never from memory.**

```
=== BUNDLE AUDIT-FE-002 ===

1. ENVIRONMENT
   date_utc:
   operator:
   working_directory:

2. BASE
   branch:
   head_sha:
   dirty_files:            (count, and the paths)
   remote:                 (redacted)

3. TOOLCHAIN
   node:
   package_manager:
   lockfile:
   tailwind_present:       (yes/no)
   tailwind_version:
   tailwind_config_style:  (v4 @theme in CSS / v3 config file / none)
   styling_dependencies:   (list)

4. INVENTORY
   route_files:            (count)
   component_files:        (count)
   components_per_folder:  (the uniq -c table)
   primitive_layer:        (does src/components/ui exist, and is it used)
   route_files_importing_components:  (count)
   most_imported_components:          (top 10 with counts)

5. APP SHELL — THE OVERLAP
   shell_file:             (path)
   sidebar_positioning:    (one sentence, quoting the utility classes)
   main_column_offset:     (one sentence, quoting the utility classes)
   overflow_declarations:  (what exists, where)
   widest_element:         (what could exceed the viewport)
   decorative_graphic:     (path or class, if found)
   cause_sentence:         (one sentence; no fix)

6. DESIGN SYSTEM READINESS
   custom_properties_defined:    (count)
   custom_properties_used:       (count of distinct var() references)
   arbitrary_value_utilities:    (count)
   distinct_hex_literals:        (count)
   top_hex_values:               (top 10 with counts)
   fonts_loaded:                 (list)
   state_coverage:               (the Step 8 table)

7. GAPS
   (anything this packet asked for that the repository does not contain)

8. DEVIATIONS
   (anything found that this packet did not ask for)

9. NEGATIVE EVIDENCE
   price_literals:   EMPTY / NOT EMPTY
   GST_on_cards:     EMPTY / NOT EMPTY
   second_formatter: (result)

10. NOT EXAMINED
   (the Step 12 list, as executed)

11. RESPONSIVE FLOOR
   breakpoints_in_use:  (the table)
   sidebar_collapses:   (yes/no/unknown, and where)

12. ACCESSIBILITY FLOOR
   (the Step 10 counts, verbatim)

13. CONTRADICTIONS
   (where the repository disagrees with this packet's CONTEXT block or with
    anything it states as settled — name both sides)

=== END BUNDLE AUDIT-FE-002 ===
```

---

## The three questions the vault will answer from this bundle

1. **Is there a design system in code, or a palette at the top of a stylesheet plus page-level decisions?** — answered by Step 6's counts and Step 5's duplication census.
2. **What exactly makes the content slide under the sidebar, and is the fix a layout container, an offset, or an overflow rule?** — answered by Step 3's quoted class strings.
3. **How far can a new visual language travel before it stops being a restyle and becomes a rewrite?** — answered by comparing Step 5's component count against Step 4's route count, and Step 6's arbitrary-value count against its token count.

**Nothing in this packet decides a colour, a radius, a typeface or a spacing scale.** **It establishes what exists, so that the decision is made against the repository rather than against a memory of it.**

---

---

## RESULT — 5 NOV 2026, AT `1e5c1d1`

**Run on `arena/8b6481ca-academy-frontend` at `1e5c1d1901c1dddd747853c832ca8883c3154d81`, clean tree, zero files modified.** **Bundle returned in full and is the record.**

### R.1 — The arithmetic checks

**`components_per_folder` sums to 39 — 15 + 13 + 5 + 2 + 2 + 1 + 1 — and matches `component_files: 39`.** **`route_files: 45`, of which `35` import from `components/`.** **Both hold.** **The two counts that do not reconcile are matters of interpretation, not arithmetic, and are dealt with in `R.3`.**

### R.2 — The verdict, corrected

**The returned verdict was "a palette with page-level decisions (173 arbitrary values vs 12 used tokens)".** **The first half of that is wrong and the second half is right, and the difference changes the plan.**

**Colour is disciplined. `16` distinct hex literals across `39` components and `45` routes is a small number, and the top two are duplicates of existing tokens (`#e6a520` = accent, `#c1c4c8` = line).** **A repository that bypassed its palette would show dozens.**

**Geometry is not. `173` arbitrary-value utilities, mostly pixel widths — `[1440px]`, `[920px]`, `[560px]`, `[500px]`.** **And only `12` of the `31` declared custom properties are ever read.**

**So the defect is not a missing palette. It is an under-populated scale: there is no spacing, width or layout vocabulary, so each page invents its own numbers.** **That is a different job, and a cheaper one.**

**The primitive layer also exists and is used — `src/components/ui` holds `15` files, and the top four primitives appear `20`, `14`, `12` and `11` times.** **This is not a rebuild. It is a systemisation of an existing layer plus a geometry scale.**

### R.3 — Two returned numbers that are artefacts of their own commands

**`skeleton: 0` and `spinner: 0` contradict `14` imports of `@/components/ui/Skeleton`.** **The grep was case-sensitive and the component is capitalised.** **The repository has skeletons; the check was looking for the wrong string.** **Eleventh instance in this arc of a check measuring something adjacent to what it names.**

**`GST_on_cards: NOT EMPTY` is a false positive on `GSTIN`** — **and it is the `gstatic` error exactly.** **The string is `"Invoice download is unavailable because GSTIN is not part of the billing response."`** **Case-sensitive `GST` matches the inside of `GSTIN`; there is no card wording anywhere.** **`D.3`'s rule holds.**

**But the false positive surfaced a real design finding and it should not be lost with the false positive:** **the sentence tells a learner that something "is not part of the billing response."** **That is an engineer explaining an API to a customer.** **The correct copy states the rule, not the implementation.** **First copy finding of the design workstream, and it is on the billing screen.**

**The corrected absence check for future packets:** **`grep -rnE '\+ ?GST|GST ?\(|GST ?$' src` — the card wording pattern, not the substring.**

### R.4 — The shell cause, and the mechanism the bundle stopped one step short of

**Returned:** **sidebar `fixed inset-y-0 left-0 z-50 w-[17rem]`; main column `min-h-screen min-w-0 w-full overflow-x-hidden` with `lg:ml-[17rem]`; decorative rings `absolute` at `-left-32`, `right-[-8rem]`, `right-[-5rem]` with `h-96 w-96` and `h-[32rem] w-72`.**

**The rings are a symptom. The mechanism is arithmetic:**

> **`w-full` sets the main column to 100% of the viewport. `lg:ml-[17rem]` then shifts it right by 17rem without reducing its width. Its right edge therefore lands 17rem past the viewport, and the document is exactly 17rem scrollable.**

**`overflow-x-hidden` on that same element clips its children, not itself.** **So it cannot hide an overflow it is the author of.** **That is why the content appears to slide under the sidebar: the whole page is shifted right and the fixed sidebar sits on top of the shifted content.**

**One fix, and it is a layout container rather than a margin:** **a flex row at the shell root — a `shrink-0` sidebar, a `flex-1 min-w-0` main column — removes the offset entirely, because flex distributes the remaining width instead of adding to it.** **The rings then need `pointer-events-none` and a clipping ancestor, or removing.**

**Not yet applied: this is a mechanism read from the quoted class strings, and a build packet must confirm it by measurement before and after.**

### R.5 — What this changes about adoption

**The repository is Tailwind v3 with a `tokens.css` of 31 custom properties already consumed through the config.** **Both references ship `@theme` blocks, which are v4 syntax.**

**So the token files cannot be pasted in.** **But the useful half is that the receiving pattern already exists:** **`tokens.css` + `tailwind.config.js` mapping is the same shape as `@theme`, one indirection older.** **Adopting either reference is a translation of ~40 values into an existing file, not an architectural change.**

**That is the single most encouraging number in the bundle.** **The design work does not need permission from the build system; the build system is already shaped for it.**

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-05 | **Result recorded at `1e5c1d1`.** Verdict corrected from "a palette with page-level decisions" to **a disciplined palette over an absent geometry scale** — 16 hex literals is discipline, 173 arbitrary widths is not. Two returned numbers are artefacts of their own commands: `skeleton: 0` is case-sensitivity against 14 real `Skeleton` imports, and `GST NOT EMPTY` is `GSTIN` matching inside a legitimate sentence. **The shell mechanism is stated as arithmetic: `w-full` plus `lg:ml-[17rem]` makes the document exactly 17rem scrollable, and `overflow-x-hidden` on the same element clips its children rather than itself.** Also records that Tailwind v3 plus an existing `tokens.css` makes either reference a ~40-value translation rather than an architectural change. | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-05 | Initial packet. Thirteen steps: identity, styling toolchain, app-shell diagnosis of the horizontal-overlap symptom, route inventory, component and duplication census, token census, colour and type census, state coverage, responsive floor, accessibility floor, three absence checks, boundaries, and a thirteen-part bundle. Written to open the design workstream against evidence rather than impression. | masterpod (Strategy & Capital) |
