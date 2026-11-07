---
title: "BUILD-FE-034 — Foundation: Token Layer, Type System, Component Library"
type: build-packet
status: ready-to-relay
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-033-marketing-website-design-system-and-archetypes-v1.0]]"
  - "[[website-archetype-and-component-specs-v1.0]]"
  - "[[visual-identity-and-art-direction-v0.1]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-034-foundation-tokens-and-components-v1.0.md
tags: [website-program, build-packet, foundation]
---

# BUILD-FE-034 — Foundation

**Paste this whole document into the repo-holding Arena account.**

This packet builds the foundation of the new site: tokens, type, and the 13 components. It replaces the current visual layer entirely and touches no page content. At the end of it, the repository has a working design system and one page rendered in it.

Code here is **complete and pasteable**. It is not a sketch. Where a decision was made, the reason is stated — so it is understood rather than guessed at when it is reviewed.

---

## 0. Rules for this packet

1. **Replace, do not merge.** `src/index.css` and `tailwind.config.ts` are overwritten wholesale. Do not preserve any existing token, utility, or theme entry.
2. **The 13 components are the complete inventory.** If a page seems to need a fourteenth, stop and report. Do not invent one.
3. **No component defines its own animation.** Motion comes from one hook and one class.
4. **No shadow, no gradient, no blur except the header rule stated in §4.** If a value is not in §1, it does not exist.
5. **No hard-coded hex anywhere outside `src/index.css`.** Existing hard-coded colours in `Contact.tsx`, `RequestAccessModal.tsx` and `error-page.ts` are deleted with the files.
6. Radii are `2px`, `3px`, `0`. Nothing else. There is no `rounded-md`, `rounded-lg`, or `rounded-full` in this codebase.

---

## 1. The token layer

### 1.1 `src/index.css` — replace in full

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    /* surfaces */
    --canvas: #ffffff;
    --panel: #f5f5f4;

    /* text */
    --ink: #292827;
    --ink-muted: #6b6a67;   /* 5.35:1 on canvas — AA for body */

    /* structure */
    --hairline: #e7e5e4;

    /* accent — the only colour in the system */
    --accent: #0f5f54;      /* 7.5:1 on canvas; white on accent = 7.5:1 */
    --accent-hover: #0c4d44;

    /* inverse surface */
    --inverse: #13182a;
    --on-inverse: #ffffff;
    --on-inverse-muted: #a8acbd;  /* 7.8:1 on inverse */
    --hairline-inverse: #2a3044;

    /* block rhythm — a defect is two consecutive equal values */
    --block-tall: 6.5rem;      /* 104px */
    --block-standard: 5.5rem;  /* 88px */
    --block-line: 3.5rem;      /* 56px */

    /* measure */
    --measure: 64ch;
    --measure-tight: 55ch;
  }

  * {
    @apply border-hairline;
  }

  html {
    -webkit-text-size-adjust: 100%;
    scroll-behavior: smooth;
  }

  @media (prefers-reduced-motion: reduce) {
    html {
      scroll-behavior: auto;
    }
  }

  body {
    @apply bg-canvas text-ink font-sans antialiased;
    font-size: 17px;
    line-height: 1.65;
    font-feature-settings: "kern" 1;
    text-rendering: optimizeLegibility;
  }

  ::selection {
    background: var(--accent);
    color: #ffffff;
  }

  /* Focus — visible, never removed. WCAG 2.2 AA, 2.4.11 and 2.4.13 */
  :focus-visible {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
    border-radius: 2px;
  }

  .on-inverse :focus-visible {
    outline-color: #ffffff;
  }

  /* Headings inherit weight from the Display component; never bold. */
  h1, h2, h3, h4, h5, h6 {
    font-weight: 300;
    letter-spacing: -0.02em;
    text-wrap: balance;
  }

  p {
    text-wrap: pretty;
  }

  /* Long-form links inside body copy */
  .prose-link {
    @apply text-ink underline decoration-hairline underline-offset-4;
    text-decoration-thickness: 1px;
    transition: text-decoration-color 120ms linear;
  }

  .prose-link:hover {
    text-decoration-color: var(--accent);
  }
}

@layer components {
  /* ---- Block rhythm: the anti-symmetry primitive ---- */
  .block-tall     { padding-block: var(--block-tall); }
  .block-standard { padding-block: var(--block-standard); }
  .block-line     { padding-block: var(--block-line); }

  @media (max-width: 768px) {
    .block-tall     { padding-block: calc(var(--block-tall) * 0.7); }
    .block-standard { padding-block: calc(var(--block-standard) * 0.7); }
    .block-line     { padding-block: calc(var(--block-line) * 0.9); }
  }

  /* ---- Measure ---- */
  .measure       { max-width: var(--measure); }
  .measure-tight { max-width: var(--measure-tight); }

  /* ---- Motion: one mechanism, plays once, collapses ---- */
  .reveal {
    opacity: 0;
    transform: translateY(12px);
    transition:
      opacity 520ms cubic-bezier(0.22, 0.61, 0.36, 1),
      transform 520ms cubic-bezier(0.22, 0.61, 0.36, 1);
    will-change: opacity, transform;
  }

  .reveal.is-visible {
    opacity: 1;
    transform: none;
    will-change: auto;
  }

  @media (prefers-reduced-motion: reduce) {
    .reveal {
      opacity: 1;
      transform: none;
      transition: none;
    }
  }

  /* ---- Eyebrow rule: the 24px line before a mono label ---- */
  .eyebrow-rule::before {
    content: "";
    display: inline-block;
    width: 24px;
    height: 1px;
    margin-right: 12px;
    vertical-align: middle;
    background: currentColor;
    opacity: 0.45;
  }
}
```

**Why `--ink-muted` is `#6B6A67` and not lighter:** it measures 5.35:1 on white. A lighter grey would look more refined and fail AA for body text. The design uses this token for deks and captions, not just meta text, so it has to clear 4.5:1.

**Why the accent is `#0F5F54` and not the amethyst:** white text on this accent is 7.5:1, which means a filled button needs no adjustment at any size, and the same value works as a link colour on white without a second token.

### 1.2 `tailwind.config.ts` — replace in full

```ts
import type { Config } from "tailwindcss";

export default {
  content: ["./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        canvas: "var(--canvas)",
        panel: "var(--panel)",
        ink: "var(--ink)",
        muted: "var(--ink-muted)",
        hairline: "var(--hairline)",
        accent: {
          DEFAULT: "var(--accent)",
          hover: "var(--accent-hover)",
        },
        inverse: {
          DEFAULT: "var(--inverse)",
          muted: "var(--on-inverse-muted)",
          hairline: "var(--hairline-inverse)",
        },
      },
      fontFamily: {
        sans: ['"Hanken Grotesk"', "system-ui", "-apple-system", "sans-serif"],
        mono: ['"IBM Plex Mono"', "ui-monospace", "SFMono-Regular", "monospace"],
      },
      fontSize: {
        "display-xl": ["4.5rem", { lineHeight: "1.02", letterSpacing: "-0.032em", fontWeight: "300" }],
        "display-l": ["3.5rem", { lineHeight: "1.04", letterSpacing: "-0.03em", fontWeight: "300" }],
        "display-m": ["2.5rem", { lineHeight: "1.08", letterSpacing: "-0.026em", fontWeight: "300" }],
        "display-s": ["2rem", { lineHeight: "1.12", letterSpacing: "-0.022em", fontWeight: "300" }],
        "body-l": ["1.1875rem", { lineHeight: "1.6" }],
        body: ["1.0625rem", { lineHeight: "1.65" }],
        "body-s": ["0.9375rem", { lineHeight: "1.6" }],
        mono: ["0.75rem", { lineHeight: "1.45", letterSpacing: "0.06em" }],
        "mono-l": ["0.875rem", { lineHeight: "1.45", letterSpacing: "0.02em" }],
      },
      borderRadius: {
        none: "0",
        sm: "2px",
        DEFAULT: "2px",
        md: "3px",
      },
      spacing: {
        gutter: "1.5rem",
        margin: "5rem",
      },
      maxWidth: {
        site: "75rem",   /* 1200px */
        measure: "64ch",
      },
      boxShadow: {
        // Deliberately empty. There are no shadows in this system.
        none: "none",
      },
      transitionTimingFunction: {
        reveal: "cubic-bezier(0.22, 0.61, 0.36, 1)",
      },
    },
  },
  plugins: [],
} satisfies Config;
```

**`darkMode` is removed deliberately.** There is no dark mode. The inverse surface (`bg-inverse`) is a compositional choice per block, not a user preference. Two palettes is what D-VIS-04 ratified — the light surface and the inverse surface — not light and dark themes.

### 1.3 Fonts

Remove the Google Fonts `@import` from `index.css` and the link tags from `__root.tsx`. Install two packages:

```bash
npm install @fontsource/hanken-grotesk @fontsource/ibm-plex-mono
```

Then import only the weights used, in `src/main.tsx` (or `__root.tsx`, whichever loads first):

```ts
import "@fontsource/hanken-grotesk/300.css";
import "@fontsource/hanken-grotesk/400.css";
import "@fontsource/hanken-grotesk/500.css";
import "@fontsource/ibm-plex-mono/400.css";
import "@fontsource/ibm-plex-mono/500.css";
```

**Only 300, 400 and 500.** There is no 600, no 700, no italic. If a design calls for bold, it is wrong — the system carries emphasis through size, space and colour, not weight.

**Self-hosted, not CDN.** A font request to `fonts.googleapis.com` is a third-party request that contradicts the privacy-first analytics position and materially hurts India-mobile LCP. These imports bundle into `assets/` at build time.

---

## 2. Motion — one hook, one class

`src/lib/useReveal.ts`:

```ts
import { useEffect, useRef } from "react";

/**
 * Reveal-on-enter. Plays once. Collapses entirely under reduced motion.
 * One IntersectionObserver per element is acceptable at this page count;
 * if the observer count ever becomes a cost, batch it here — not per component.
 */
export function useReveal<T extends HTMLElement = HTMLDivElement>() {
  const ref = useRef<T | null>(null);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;

    const prefersReduced = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;

    if (prefersReduced || !("IntersectionObserver" in window)) {
      el.classList.add("is-visible");
      return;
    }

    const io = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        }
      },
      { rootMargin: "0px 0px -12% 0px", threshold: 0.1 }
    );

    io.observe(el);
    return () => io.disconnect();
  }, []);

  return ref;
}
```

Usage is always `<section ref={useReveal()} className="reveal block-tall">`. Nothing else animates. No parallax, no counters, no typewriter, no scroll-jacking. The budget is roughly 1 KB and it will stay there.

---

## 3. Layout primitives

`src/components/ui/Shell.tsx`:

```tsx
import type { ReactNode } from "react";

export function Shell({
  children,
  className = "",
}: {
  children: ReactNode;
  className?: string;
}) {
  return (
    <div className={`mx-auto w-full max-w-site px-6 md:px-10 lg:px-20 ${className}`}>
      {children}
    </div>
  );
}
```

`px-6` on mobile is 24px; `lg:px-20` is 80px, matching the 12-column spec. Container is 1200px.

---

## 4. The 13 components

All under `src/components/ui/`. Each is a single named export, typed, no default exports.

### 4.1 `Eyebrow.tsx`

```tsx
export function Eyebrow({
  children,
  inverse = false,
}: {
  children: React.ReactNode;
  inverse?: boolean;
}) {
  return (
    <p
      className={`eyebrow-rule font-mono text-mono uppercase ${
        inverse ? "text-inverse-muted" : "text-muted"
      }`}
    >
      {children}
    </p>
  );
}
```

### 4.2 `Display.tsx`

```tsx
import type { ReactNode } from "react";

const sizeMap = {
  xl: "text-display-xl",
  l: "text-display-l",
  m: "text-display-m",
  s: "text-display-s",
} as const;

export function Display({
  as: Tag = "h2",
  size = "l",
  children,
  className = "",
}: {
  as?: "h1" | "h2" | "h3" | "p";
  size?: keyof typeof sizeMap;
  children: ReactNode;
  className?: string;
}) {
  return (
    <Tag className={`${sizeMap[size]} ${className}`}>
      {children}
    </Tag>
  );
}
```

Mobile scale is handled by the `text-display-*` tokens being clamped at the call site where needed:

```tsx
<Display as="h1" size="xl" className="text-display-m md:text-display-xl">
```

That is the one allowed override. Do not add responsive font sizes to the config.

### 4.3 `Dek.tsx`

```tsx
export function Dek({
  children,
  inverse = false,
  className = "",
}: {
  children: React.ReactNode;
  inverse?: boolean;
  className?: string;
}) {
  return (
    <p
      className={`measure-tight text-body-l ${
        inverse ? "text-inverse-muted" : "text-muted"
      } ${className}`}
    >
      {children}
    </p>
  );
}
```

### 4.4 `Button.tsx`

Three variants, no more. Renders `<a>` when `href` is present, `<button>` otherwise.

```tsx
import type { ReactNode } from "react";

type Variant = "filled" | "outlined" | "ghost";

const base =
  "inline-flex items-center justify-center rounded-sm px-6 py-3 text-body-s font-medium " +
  "transition-colors duration-150 ease-linear " +
  "focus-visible:outline-2 focus-visible:outline-offset-2";

const variants: Record<Variant, string> = {
  filled: "bg-accent text-white hover:bg-accent-hover",
  outlined: "border border-ink text-ink hover:bg-ink hover:text-white",
  ghost: "text-ink underline underline-offset-4 decoration-hairline hover:decoration-accent",
};

const inverseVariants: Record<Variant, string> = {
  filled: "bg-white text-inverse hover:bg-inverse-muted",
  outlined: "border border-white text-white hover:bg-white hover:text-inverse",
  ghost: "text-white underline underline-offset-4 decoration-inverse-hairline hover:decoration-white",
};

export function Button({
  href,
  variant = "filled",
  inverse = false,
  children,
  onClick,
  type = "button",
  className = "",
}: {
  href?: string;
  variant?: Variant;
  inverse?: boolean;
  children: ReactNode;
  onClick?: () => void;
  type?: "button" | "submit";
  className?: string;
}) {
  const cls = `${
    inverse ? inverseVariants[variant] : variants[variant]
  } ${base} ${className}`;

  if (href) {
    return (
      <a href={href} className={cls}>
        {children}
      </a>
    );
  }

  return (
    <button type={type} onClick={onClick} className={cls}>
      {children}
    </button>
  );
}
```

### 4.5 `EvidenceRail.tsx`

The replacement for a logo strip. Hairline-divided cells, mono value above sans description.

```tsx
export type EvidenceFact = {
  value: string;
  label: string;
};

export function EvidenceRail({
  facts,
  inverse = false,
}: {
  facts: EvidenceFact[];
  inverse?: boolean;
}) {
  return (
    <dl
      className={`grid grid-cols-2 gap-px md:grid-cols-4 ${
        inverse ? "bg-inverse-hairline" : "bg-hairline"
      }`}
    >
      {facts.map((fact) => (
        <div
          key={fact.value + fact.label}
          className={`px-5 py-6 ${inverse ? "bg-inverse" : "bg-canvas"}`}
        >
          <dt
            className={`font-mono text-mono-l ${
              inverse ? "text-white" : "text-ink"
            }`}
          >
            {fact.value}
          </dt>
          <dd
            className={`mt-1.5 text-body-s ${
              inverse ? "text-inverse-muted" : "text-muted"
            }`}
          >
            {fact.label}
          </dd>
        </div>
      ))}
    </dl>
  );
}
```

The `gap-px` over a background colour is the hairline grid — it produces exactly 1px rules without borders collapsing. Maximum four facts. Every value must trace to a claim-register row.

### 4.6 `SpecTable.tsx`

```tsx
export type SpecRow = {
  key: string;
  value: string;
  note?: string;
};

export function SpecTable({
  rows,
  inverse = false,
}: {
  rows: SpecRow[];
  inverse?: boolean;
}) {
  return (
    <table className="w-full border-collapse text-left">
      <tbody>
        {rows.map((row) => (
          <tr
            key={row.key}
            className={`border-t ${inverse ? "border-inverse-hairline" : "border-hairline"}`}
          >
            <th
              scope="row"
              className={`w-[34%] py-4 pr-6 align-top font-mono text-mono uppercase ${
                inverse ? "text-inverse-muted" : "text-muted"
              }`}
            >
              {row.key}
            </th>
            <td
              className={`py-4 align-top text-body ${
                inverse ? "text-white" : "text-ink"
              }`}
            >
              {row.value}
              {row.note && (
                <span
                  className={`mt-1 block text-body-s ${
                    inverse ? "text-inverse-muted" : "text-muted"
                  }`}
                >
                  {row.note}
                </span>
              )}
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
```

A real `<table>` with `<th scope="row">`. It is a table of key-value pairs and assistive technology should read it as one.

### 4.7 `FeatureBlock.tsx`

Two shapes only — text-plus-panel, and full-width-plus-table. The `layout` prop selects; nothing else is configurable.

```tsx
import type { ReactNode } from "react";
import { Shell } from "./Shell";

export function FeatureBlock({
  layout = "split",
  children,
  aside,
  inverse = false,
  rhythm = "standard",
}: {
  layout?: "split" | "full";
  children: ReactNode;
  aside?: ReactNode;
  inverse?: boolean;
  rhythm?: "tall" | "standard" | "line";
}) {
  const pad =
    rhythm === "tall" ? "block-tall" : rhythm === "line" ? "block-line" : "block-standard";

  return (
    <section
      className={`${pad} ${inverse ? "bg-inverse on-inverse text-white" : "bg-canvas"}`}
    >
      <Shell>
        {layout === "split" ? (
          <div className="grid gap-10 md:grid-cols-12 md:gap-6">
            <div className="md:col-span-7">{children}</div>
            {aside && <div className="md:col-span-5">{aside}</div>}
          </div>
        ) : (
          <div className="max-w-none">
            {children}
            {aside && <div className="mt-12">{aside}</div>}
          </div>
        )}
      </Shell>
    </section>
  );
}
```

### 4.8 `SurfaceFrame.tsx`

Screenshot container. If the asset is missing, the component returns `null` and the block disappears — there is never a placeholder box.

```tsx
export function SurfaceFrame({
  src,
  alt,
  caption,
  aspect = "16 / 10",
  inverse = false,
}: {
  src: string;
  alt: string;
  caption?: string;
  aspect?: string;
  inverse?: boolean;
}) {
  if (!src) return null;

  return (
    <figure>
      <div
        className={`overflow-hidden rounded-md border ${
          inverse ? "border-inverse-hairline" : "border-hairline"
        }`}
        style={{ aspectRatio: aspect }}
      >
        <img
          src={src}
          alt={alt}
          loading="lazy"
          decoding="async"
          className="h-full w-full object-cover object-top"
        />
      </div>
      {caption && (
        <figcaption
          className={`mt-3 font-mono text-mono uppercase ${
            inverse ? "text-inverse-muted" : "text-muted"
          }`}
        >
          {caption}
        </figcaption>
      )}
    </figure>
  );
}
```

Images are 16:10, ≤180 KB, and must be PII-cleared before they land in `public/media/screenshots/`. `alt` is mandatory and describes what the screen shows, not "screenshot".

### 4.9 `InverseCTA.tsx`

```tsx
import { Shell } from "./Shell";
import { Display } from "./Display";
import { Button } from "./Button";

export function InverseCTA({
  heading,
  body,
  action,
  href,
}: {
  heading: string;
  body?: string;
  action: string;
  href: string;
}) {
  return (
    <section className="block-standard bg-inverse on-inverse text-white">
      <Shell>
        <div className="grid gap-8 md:grid-cols-12 md:items-end">
          <div className="md:col-span-8">
            <Display size="m">{heading}</Display>
            {body && <p className="mt-4 measure text-body-l text-inverse-muted">{body}</p>}
          </div>
          <div className="md:col-span-4 md:justify-self-end">
            <Button href={href} variant="filled" inverse>
              {action}
            </Button>
          </div>
        </div>
      </Shell>
    </section>
  );
}
```

**One action. Never two.** A CTA band offering a choice is where a funnel leaks.

### 4.10 `Marginalia.tsx`

Body text with mono notes in a narrow margin, for evidence-bearing long form. This is the R6 structural-asymmetry component — without it the template can only produce equal-weight sections.

```tsx
import type { ReactNode } from "react";
import { Shell } from "./Shell";

export function Marginalia({
  children,
  notes,
}: {
  children: ReactNode;
  notes: { mark: string; text: string }[];
}) {
  return (
    <section className="block-tall">
      <Shell>
        <div className="grid gap-10 md:grid-cols-12 md:gap-6">
          <div className="md:col-span-7 md:col-start-1">
            <div className="measure text-body-l space-y-6">{children}</div>
          </div>
          <aside className="md:col-span-4 md:col-start-9 md:border-l md:border-hairline md:pl-6">
            <ul className="space-y-6">
              {notes.map((note) => (
                <li key={note.mark}>
                  <span className="block font-mono text-mono text-muted">{note.mark}</span>
                  <span className="mt-1 block text-body-s text-ink">{note.text}</span>
                </li>
              ))}
            </ul>
          </aside>
        </div>
      </Shell>
    </section>
  );
}
```

### 4.11 `DenseTable.tsx`

Terms, coverage, schedules. Deliberately dense: smaller type, tighter rows, no visual rest.

```tsx
export function DenseTable({
  caption,
  head,
  rows,
}: {
  caption?: string;
  head: string[];
  rows: string[][];
}) {
  return (
    <div className="overflow-x-auto">
      <table className="w-full border-collapse text-left text-body-s">
        {caption && <caption className="pb-4 text-left font-mono text-mono uppercase text-muted">{caption}</caption>}
        <thead>
          <tr className="border-b border-ink">
            {head.map((h) => (
              <th key={h} scope="col" className="py-3 pr-6 font-mono text-mono uppercase text-muted">
                {h}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, i) => (
            <tr key={i} className="border-b border-hairline align-top">
              {row.map((cell, j) => (
                <td key={j} className="py-2.5 pr-6 text-ink">
                  {cell}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
```

### 4.12 `Header.tsx`

Sticky, transparent, hairline fades in on scroll. Replaces `canonical/Navbar` visually but keeps its route data.

```tsx
import { useEffect, useState } from "react";
import { Shell } from "./Shell";
import { Button } from "./Button";

export type NavItem = { label: string; href: string };

export function Header({ nav }: { nav: NavItem[] }) {
  const [scrolled, setScrolled] = useState(false);
  const [open, setOpen] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 8);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <header
      className={`sticky top-0 z-50 bg-canvas/95 backdrop-blur-sm transition-colors duration-200 ${
        scrolled ? "border-b border-hairline" : "border-b border-transparent"
      }`}
    >
      <Shell>
        <div className="flex h-16 items-center justify-between md:h-20">
          <a href="/" className="font-sans text-body font-medium tracking-tight text-ink">
            Quintuple
          </a>

          <nav aria-label="Primary" className="hidden md:flex md:items-center md:gap-8">
            {nav.map((item) => (
              <a
                key={item.href}
                href={item.href}
                className="text-body-s text-ink transition-colors hover:text-accent"
              >
                {item.label}
              </a>
            ))}
            <Button href="/academy/programme" variant="filled">
              Enrol
            </Button>
          </nav>

          <button
            type="button"
            aria-expanded={open}
            aria-controls="mobile-nav"
            aria-label={open ? "Close menu" : "Open menu"}
            onClick={() => setOpen((v) => !v)}
            className="flex h-11 w-11 items-center justify-center rounded-sm md:hidden"
          >
            <span className="relative block h-3 w-5">
              <span className={`absolute left-0 h-px w-5 bg-ink transition-transform ${open ? "top-1.5 rotate-45" : "top-0"}`} />
              <span className={`absolute bottom-0 left-0 h-px w-5 bg-ink transition-transform ${open ? "bottom-1.5 -rotate-45" : ""}`} />
            </span>
          </button>
        </div>
      </Shell>

      {open && (
        <div id="mobile-nav" className="border-t border-hairline bg-canvas md:hidden">
          <Shell>
            <nav aria-label="Primary mobile" className="flex flex-col py-4">
              {nav.map((item) => (
                <a
                  key={item.href}
                  href={item.href}
                  className="border-b border-hairline py-4 text-body text-ink last:border-b-0"
                >
                  {item.label}
                </a>
              ))}
              <div className="pt-4">
                <Button href="/academy/programme" variant="filled" className="w-full">
                  Enrol
                </Button>
              </div>
            </nav>
          </Shell>
        </div>
      )}
    </header>
  );
}
```

The single `backdrop-blur-sm` on the header is the one blur permitted in the system, and only because a sticky header over body text needs it. Nothing else blurs.

The primary CTA is **Enrol → `/academy/programme`**, per the page-architecture ruling. It is not "Contact", not "Request access", not "Get started".

### 4.13 `Footer.tsx`

```tsx
import { Shell } from "./Shell";

const columns = [
  {
    title: "Programmes",
    links: [
      { label: "Academy", href: "/academy" },
      { label: "Academy programme", href: "/academy/programme" },
      { label: "Campus", href: "/campus" },
      { label: "Distribution", href: "/distribution" },
    ],
  },
  {
    title: "Company",
    links: [
      { label: "About", href: "/about" },
      { label: "Proof", href: "/proof" },
      { label: "Security", href: "/security" },
      { label: "Careers", href: "/careers" },
      { label: "Contact", href: "/contact" },
    ],
  },
  {
    title: "Legal",
    links: [
      { label: "Privacy", href: "/privacy" },
      { label: "Terms", href: "/terms" },
      { label: "Refunds", href: "/refunds" },
      { label: "Cookies", href: "/cookies" },
      { label: "Accessibility", href: "/accessibility" },
      { label: "Grievance", href: "/grievance" },
    ],
  },
];

export function Footer() {
  return (
    <footer className="border-t border-hairline bg-canvas">
      <Shell>
        <div className="py-16">
          <div className="grid gap-10 md:grid-cols-12">
            <div className="md:col-span-4">
              <p className="text-body font-medium text-ink">Quintuple Technology</p>
              <p className="mt-3 measure-tight text-body-s text-muted">
                Governed AI infrastructure for institutions that have to be able to
                show their working.
              </p>
              <address className="mt-6 not-italic text-body-s text-muted">
                <span className="block">Registered office, Chennai, Tamil Nadu</span>
                <a href="mailto:legal@quintt.co.in" className="prose-link mt-1 inline-block">
                  legal@quintt.co.in
                </a>
              </address>
            </div>

            {columns.map((col) => (
              <div key={col.title} className="md:col-span-2">
                <p className="font-mono text-mono uppercase text-muted">{col.title}</p>
                <ul className="mt-4 space-y-2.5">
                  {col.links.map((link) => (
                    <li key={link.href}>
                      <a href={link.href} className="text-body-s text-ink hover:text-accent">
                        {link.label}
                      </a>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>

          <div className="mt-16 flex flex-col gap-2 border-t border-hairline pt-6 text-body-s text-muted md:flex-row md:items-center md:justify-between">
            <p>© {new Date().getFullYear()} Quintuple Technology Private Limited</p>
            <p className="font-mono text-mono uppercase">
              Site content dated 7 November 2026
            </p>
          </div>
        </div>
      </Shell>
    </footer>
  );
}
```

**The dated line is an accountability device, not decoration.** Every claim on the site has a date; the footer states when the site was last reviewed against its claims. Update it when content changes, not when code changes.

**MindFleet does not appear in the footer.** It is architecture, not a product, and `/mindfleet` does not exist.

---

## 5. Wiring

### 5.1 Keep, don't rebuild

- Route data from `canonical/Navbar` — port the array, replace the component.
- `MainLayout.tsx` — swap the header/footer imports, keep the shell.
- `LegalPageTemplate` — restyle against these tokens rather than rewriting; it already does long-form correctly.
- `src/content/*.json` — untouched by this packet.

### 5.2 Delete in this packet

```
src/components/RequestAccessModal.tsx
src/components/Navbar.tsx
```

`RequestAccessModal` fakes its own submit with a 2.2-second timer. It is not repaired; it is removed, and the real form is built in a later packet against the real endpoint.

### 5.3 Order of work

1. Install fonts, replace `index.css`.
2. Replace `tailwind.config.ts`.
3. Add `useReveal`, `Shell`.
4. Add components 4.1–4.11.
5. Replace Header and Footer; wire into `MainLayout`.
6. Run the build.

### 5.4 Definition of done

- `npm run build` passes.
- No hex value in any `.tsx` file.
- No `shadow-`, no `gradient`, no `blur` outside the header, no `rounded-md`/`lg`/`full`.
- Fonts resolve from `assets/`, not a CDN — confirm no request to `fonts.googleapis.com` in the built output.
- Reduced-motion collapses every reveal to visible with no transition.
- Keyboard focus ring visible on every interactive element, including on inverse surfaces.
- Header shows a hairline after scrolling 8px and not before.

---

## 6. Deployment readiness — what this packet establishes

The container contract does not change with the AWS move. The app listens on `$PORT`, serves SSR, and the Dockerfile already exists. This packet adds three things deployment depends on:

| Item | Status after this packet |
|---|---|
| Design tokens | Complete. No build-time dependency on any external CDN |
| Fonts | Self-hosted, bundled. Zero third-party requests at runtime |
| Health check | `/` returns 200 with SSR content, not a JS shell — valid target for an ALB or App Runner health check |

**Environment contract.** Only these variables are needed by the front end, and none of them have defaults that would silently fake a successful submission:

| Variable | Purpose | Failure mode if unset |
|---|---|---|
| `VITE_SUPABASE_URL` | Website database | Form renders, submit shows a real error |
| `VITE_SUPABASE_ANON_KEY` | Public read/write key | Same |
| `VITE_UMAMI_SCRIPT_URL` | Self-hosted analytics | No analytics recorded; site unaffected |
| `VITE_UMAMI_WEBSITE_ID` | Analytics site id | Same |

**There is no analytics fallback.** If the Umami variables are absent, nothing is sent anywhere. There must be no code path in which a missing configuration silently substitutes a third-party tag.

---

## 7. What this packet does not include

Stated plainly so it is not mistaken for the whole build:

- **Page content.** Seven routes have ratified copy out of twenty-one. The remaining copy is the next packet, and it must be written to the HV-1 standard — not generated as filler.
- **The form and its database.** `enquiries` schema, RLS, and the submit path.
- **SEO plumbing.** Sitemap regeneration, `llms.txt` rewrite, JSON-LD consolidation, the 301 table.
- **The five retired routes.** They die in the routing packet, not this one.

Next packet: `BUILD-FE-035` — page templates A–F and the routes with ratified copy.
