---
title: "BUILD-FE-035 — Page Templates and the First Route"
type: build-packet
status: ready-to-relay
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-034-foundation-tokens-and-components-v1.0]]"
  - "[[website-archetype-and-component-specs-v1.0]]"
  - "[[website-site-architecture-and-page-specs-v1.1]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-035-page-templates-and-first-route-v1.0.md
tags: [website-program, build-packet, templates, routes]
---

# BUILD-FE-035 — Page Templates and the First Route

**Paste this whole document into the repo-holding Arena account.**

**Before you begin: commit the BUILD-FE-034 work.** It exists only in your worktree. Everything below builds on it, and none of it survives a lost worktree.

This packet delivers one template that renders all six archetypes, and `/academy/programme` as the first fully-built page. Once this lands, every remaining route is content data — no new components, no new layout decisions.

---

## 0. The idea worth understanding before writing code

**Do not build six page components.** The six archetypes differ in hero treatment, evidence rail presence, and block count — not in structure. One renderer driven by a typed content object enforces consistency for free and makes a fourteenth component impossible.

```
src/content/pages/types.ts        ← the contract
src/components/templates/PageTemplate.tsx  ← the renderer
src/content/pages/academy-programme.ts     ← the content
src/routes/academy.programme.tsx           ← the route
```

A route file becomes eleven lines. Copy changes never touch TSX. That is the whole plan.

---

## 1. The content contract

`src/content/pages/types.ts`:

```ts
export type Surface = "canvas" | "panel" | "inverse";
export type Rhythm = "tall" | "standard" | "line";

export type SpecRow = { key: string; value: string; note?: string };
export type EvidenceFact = { value: string; label: string };
export type CTA = { label: string; href: string };

type BlockBase = {
  eyebrow?: string;
  heading?: string;
  surface?: Surface;
  rhythm?: Rhythm;
};

export type Block =
  | (BlockBase & { kind: "prose"; body: string[] })
  | (BlockBase & { kind: "split"; body: string[]; aside: SpecRow[] })
  | (BlockBase & { kind: "spec"; rows: SpecRow[]; intro?: string })
  | (BlockBase & { kind: "dense"; caption?: string; head: string[]; rows: string[][] })
  | (BlockBase & { kind: "marginalia"; body: string[]; notes: { mark: string; text: string }[] })
  | (BlockBase & { kind: "surface"; src: string; alt: string; caption?: string });

export type Archetype = "A" | "B" | "C" | "D" | "E" | "F";

export type PageContent = {
  archetype: Archetype;
  eyebrow: string;
  headline: string;
  dek: string;
  primaryCta?: CTA;
  secondaryCta?: CTA;
  evidence?: EvidenceFact[];
  blocks: Block[];
  closing: { heading: string; body?: string; action: string; href: string };
};
```

`rhythm` is optional and almost never set. The renderer assigns it by position, which is what guarantees acceptance criterion 9 — no two consecutive blocks of equal weight — without an author having to remember it.

---

## 2. Two rules the renderer enforces mechanically

**Rhythm.** Blocks take `tall → standard → line` by index. Any sequence of three or more therefore never repeats adjacently. An author may override `rhythm` on a block; the renderer still refuses to place it identically to its neighbour.

**Inverse surfaces.** Maximum two per page, never adjacent. `assertComposition` runs in development, logs a named error, and renders anyway — a broken page that says why beats a white screen.

```ts
function assertComposition(content: PageContent) {
  if (import.meta.env.PROD) return;

  const inverses = content.blocks
    .map((b, i) => (b.surface === "inverse" ? i : -1))
    .filter((i) => i >= 0);

  if (inverses.length > 2) {
    console.error(
      `[PageTemplate] ${content.headline}: ${inverses.length} inverse surfaces. Maximum is 2.`
    );
  }

  for (let i = 1; i < inverses.length; i++) {
    if (inverses[i] - inverses[i - 1] === 1) {
      console.error(
        `[PageTemplate] ${content.headline}: adjacent inverse surfaces at blocks ${inverses[i - 1]} and ${inverses[i]}.`
      );
    }
  }
}
```

This is the difference between a design system and a style guide. A rule that is only written down gets broken in month three.

---

## 3.`src/components/templates/PageTemplate.tsx`

```tsx
import { useReveal } from "~/lib/useReveal";
import { Shell } from "~/components/ui/Shell";
import { Eyebrow } from "~/components/ui/Eyebrow";
import { Display } from "~/components/ui/Display";
import { Dek } from "~/components/ui/Dek";
import { Button } from "~/components/ui/Button";
import { EvidenceRail } from "~/components/ui/EvidenceRail";
import { SpecTable } from "~/components/ui/SpecTable";
import { DenseTable } from "~/components/ui/DenseTable";
import { Marginalia } from "~/components/ui/Marginalia";
import { SurfaceFrame } from "~/components/ui/SurfaceFrame";
import { InverseCTA } from "~/components/ui/InverseCTA";
import type { Block, PageContent, Rhythm, Surface } from "~/content/pages/types";

const RHYTHM_CYCLE: Rhythm[] = ["tall", "standard", "line"];

const rhythmClass = (r: Rhythm) =>
  r === "tall" ? "block-tall" : r === "line" ? "block-line" : "block-standard";

const surfaceClass = (s: Surface = "canvas") =>
  s === "inverse" ? "bg-inverse on-inverse text-white" : s === "panel" ? "bg-panel" : "bg-canvas";

function assertComposition(content: PageContent) {
  if (import.meta.env.PROD) return;
  const inverses = content.blocks
    .map((b, i) => (b.surface === "inverse" ? i : -1))
    .filter((i) => i >= 0);
  if (inverses.length > 2) {
    console.error(`[PageTemplate] "${content.headline}" has ${inverses.length} inverse surfaces; max 2.`);
  }
  for (let i = 1; i < inverses.length; i++) {
    if (inverses[i] - inverses[i - 1] === 1) {
      console.error(`[PageTemplate] "${content.headline}" has adjacent inverse blocks.`);
    }
  }
}

/** Resolves the rhythm, refusing to equal the previous block's. */
function resolveRhythms(blocks: Block[]): Rhythm[] {
  const out: Rhythm[] = [];
  let prev: Rhythm | null = null;
  blocks.forEach((block, i) => {
    let r: Rhythm = block.rhythm ?? RHYTHM_CYCLE[i % RHYTHM_CYCLE.length];
    if (r === prev) {
      r = RHYTHM_CYCLE.find((c) => c !== prev) ?? "standard";
    }
    out.push(r);
    prev = r;
  });
  return out;
}

function BlockBody({ block }: { block: Block }) {
  switch (block.kind) {
    case "prose":
      return (
        <div className="measure space-y-6 text-body-l">
          {block.body.map((p, i) => (
            <p key={i}>{p}</p>
          ))}
        </div>
      );

    case "split":
      return (
        <div className="grid gap-10 md:grid-cols-12 md:gap-6">
          <div className="measure space-y-6 text-body-l md:col-span-7">
            {block.body.map((p, i) => (
              <p key={i}>{p}</p>
            ))}
          </div>
          <div className="md:col-span-5">
            <SpecTable rows={block.aside} inverse={block.surface === "inverse"} />
          </div>
        </div>
      );

    case "spec":
      return (
        <div className="grid gap-10 md:grid-cols-12 md:gap-6">
          {block.intro && (
            <div className="measure text-body-l md:col-span-4">
              <p>{block.intro}</p>
            </div>
          )}
          <div className={block.intro ? "md:col-span-8" : "md:col-span-12"}>
            <SpecTable rows={block.rows} inverse={block.surface === "inverse"} />
          </div>
        </div>
      );

    case "dense":
      return (
        <DenseTable caption={block.caption} head={block.head} rows={block.rows} />
      );

    case "marginalia":
      return (
        <Marginalia
          notes={block.notes}
        >
          {block.body.map((p, i) => (
            <p key={i}>{p}</p>
          ))}
        </Marginalia>
      );

    case "surface":
      return (
        <SurfaceFrame
          src={block.src}
          alt={block.alt}
          caption={block.caption}
          inverse={block.surface === "inverse"}
        />
      );
  }
}

function BlockSection({
  block,
  index,
  rhythm,
}: {
  block: Block;
  index: number;
  rhythm: Rhythm;
}) {
  const ref = useReveal<HTMLElement>();
  const inverse = block.surface === "inverse";

  // Marginalia brings its own section and shell.
  if (block.kind === "marginalia") {
    return (
      <div key={index} className={surfaceClass(block.surface)}>
        <BlockBody block={block} />
      </div>
    );
  }

  if (block.kind === "surface") {
    return (
      <section className={surfaceClass(block.surface)}>
        <Shell>
          <div className={`${rhythmClass(rhythm)} reveal`}>
            <BlockBody block={block} />
          </div>
        </Shell>
      </section>
    );
  }

  return (
    <section
      ref={ref}
      className={`${surfaceClass(block.surface)} ${rhythmClass(rhythm)} reveal`}
    >
      <Shell>
        {(block.eyebrow || block.heading) && (
          <header className="mb-10 max-w-measure">
            {block.eyebrow && <Eyebrow inverse={inverse}>{block.eyebrow}</Eyebrow>}
            {block.heading && (
              <Display size="m" className="mt-4">
                {block.heading}
              </Display>
            )}
          </header>
        )}
        <BlockBody block={block} />
      </Shell>
    </section>
  );
}

export function PageTemplate({ content }: { content: PageContent }) {
  assertComposition(content);
  const rhythms = resolveRhythms(content.blocks);

  const heroInverse = content.archetype === "C";
  const showEvidence = content.archetype !== "D" && content.archetype !== "F";
  const showBlocks = content.archetype !== "E";

  const heroRef = useReveal<HTMLElement>();

  return (
    <>
      <section
        ref={heroRef}
        className={`${
          heroInverse ? "bg-inverse on-inverse text-white" : "bg-canvas"
        } block-tall reveal`}
        style={{ paddingTop: "clamp(4rem, 9vw, 7.5rem)" }}
      >
        <Shell>
          <div className="grid gap-12 md:grid-cols-12 md:gap-6">
            <div className="md:col-span-7">
              <Eyebrow inverse={heroInverse}>{content.eyebrow}</Eyebrow>

              <Display
                as="h1"
                size="xl"
                className="mt-6 text-display-m md:text-display-xl"
              >
                {content.headline}
              </Display>

              <Dek inverse={heroInverse} className="mt-6">
                {content.dek}
              </Dek>

              {(content.primaryCta || content.secondaryCta) && (
                <div className="mt-10 flex flex-wrap items-center gap-x-6 gap-y-4">
                  {content.primaryCta && (
                    <Button href={content.primaryCta.href} inverse={heroInverse}>
                      {content.primaryCta.label}
                    </Button>
                  )}
                  {content.secondaryCta && (
                    <Button href={content.secondaryCta.href} variant="outlined" inverse={heroInverse}>
                      {content.secondaryCta.label}
                    </Button>
                  )}
                </div>
              )}
            </div>
          </div>
        </Shell>
      </section>

      {showEvidence && content.evidence && content.evidence.length > 0 && (
        <Shell>
          <div className="pb-4">
            <EvidenceRail facts={content.evidence} />
          </div>
        </Shell>
      )}

      {showBlocks &&
        content.blocks.map((block, i) => (
          <BlockSection key={i} block={block} index={i} rhythm={rhythms[i]} />
        ))}

      <InverseCTA
        heading={content.closing.heading}
        body={content.closing.body}
        action={content.closing.action}
        href={content.closing.href}
      />
    </>
  );
}
```

**`PageTemplate` is not a fourteenth component.** It is a page composition that uses the thirteen. The inventory in `website-archetype-and-component-specs` §7 is unchanged.

---

## 4.`/academy/programme` — the first fully-built route

### 4.1 Content

`src/content/pages/academy-programme.ts`:

```ts
import type { PageContent } from "./types";

export const academyProgramme: PageContent = {
  archetype: "B",
  eyebrow: "Academy · Programme",
  headline: "Learn to govern AI systems, not only to build them.",
  dek: "Twenty-five sessions across two stages. Stage 2 is closed to anyone who has not completed Stage 1, and that is the point of the arrangement.",
  primaryCta: { label: "Enrol", href: "/contact" },
  secondaryCta: { label: "See what is proven", href: "/proof" },
  evidence: [
    { value: "₹10,000", label: "Stage 1" },
    { value: "₹17,500", label: "Both stages" },
    { value: "25", label: "Sessions" },
    { value: "5", label: "FDE modules" },
  ],
  blocks: [
    {
      kind: "prose",
      eyebrow: "The outcome",
      heading: "Two things you can do at the end.",
      body: [
        "You can build an AI system that retrieves from a real corpus, cites what it used, and fails visibly when it should. You can also account for how that system behaves when an auditor, a regulator or a client asks a question you did not prepare for.",
        "The second capability is the harder one. It is also the one almost nobody teaches.",
      ],
    },
    {
      kind: "split",
      eyebrow: "Structure",
      heading: "One programme, two stages.",
      body: [
        "Stage 1 builds the substrate: retrieval, citation, evaluation, audit, and the access control that decides who may see what. Every exercise runs against a live governed instance, not a sandbox with the governance removed.",
        "Stage 2 is the Forward Deployed Engineer track. Five modules on taking a system that already works and putting it inside an institution that already has one.",
      ],
      aside: [
        { key: "Stage 1", value: "25 sessions · governed substrate", note: "₹10,000" },
        { key: "Stage 2", value: "5 modules · forward deployed", note: "₹7,500 incremental" },
        { key: "Format", value: "Cohort, working professionals" },
        { key: "Assessed", value: "Against a governed instance" },
      ],
    },
    {
      kind: "dense",
      eyebrow: "Stage 1",
      heading: "What the first stage actually covers.",
      caption: "Six capabilities, each assessed on a running system",
      head: ["Capability", "What you build", "What is assessed"],
      rows: [
        ["Grounded retrieval", "An index over a corpus you choose", "Precision against a held-out query set"],
        ["Citation", "Every answer traceable to a source", "Uncited claims caught, not tolerated"],
        ["Evaluation", "A harness that scores its own output", "The harness finds a regression you planted"],
        ["Audit", "A record of what the system did and why", "Reconstructing a decision after the fact"],
        ["Access control", "Row-level policy on who sees what", "The policy holds against a crafted request"],
        ["Deployment", "A system running in a real region", "Health, latency and failure behaviour"],
      ],
    },
    {
      kind: "prose",
      eyebrow: "Stage 2",
      heading: "The Forward Deployed Engineer.",
      body: [
        "Five modules. Each one is a deployment rather than a case study, and each is marked on what survived contact with the institution.",
        "The work is unglamorous by design: reading the client's data model, finding the query that breaks the index, arguing about latency budgets with people who own the deadline.",
        "We do not yet publish employment outcomes for this programme. What we can show is what it teaches, how it is assessed, and where its boundaries are — which is more than most programmes will put in writing.",
      ],
    },
    {
      kind: "prose",
      surface: "inverse",
      eyebrow: "The prerequisite",
      heading: "Why Stage 2 requires Stage 1.",
      body: [
        "A forward-deployed engineer who has never personally built a retrieval system with citations, watched it fail against a real query, and then repaired the evaluation harness that should have caught the failure will not be able to diagnose that same failure inside a client's institution, where the corpus is different, the latency budget is tighter, and nobody will accept a confident-sounding answer in place of a correct one.",
        "One requirement.",
        "It is enforced because the alternative is a credential that means nothing in the room where it matters.",
      ],
    },
    {
      kind: "spec",
      eyebrow: "Pricing",
      heading: "Stated plainly.",
      rows: [
        { key: "Stage 1", value: "₹10,000", note: "Twenty-five sessions, assessed" },
        { key: "Stage 2", value: "₹7,500", note: "Five modules, only after Stage 1" },
        { key: "Both stages", value: "₹17,500", note: "Single enrolment" },
        { key: "Institutional", value: "On request", note: "Cohorts and campus deployments are quoted" },
        { key: "Refunds", value: "Per the refund policy", note: "Reviewed case by case" },
      ],
    },
    {
      kind: "prose",
      eyebrow: "Assessment",
      heading: "How you pass, and how you do not.",
      body: [
        "Every module is assessed on a running system. A submission that describes how a governed system would work, without one that does, does not pass — regardless of how well it is written.",
        "Integrity is structural rather than policed. Work is submitted against an instance the assessor can inspect, so the gap between what was claimed and what was built is visible without anyone having to accuse anyone.",
      ],
    },
  ],
  closing: {
    heading: "Stage 1 is open. Stage 2 follows it.",
    body: "Enrolment is a single conversation. If the programme is wrong for you, you will be told so in it.",
    action: "Enrol",
    href: "/contact",
  },
};
```

**Every number here traces to a claim-register row:** ₹10,000 and ₹17,500 are C-series public pricing, 25 sessions and 5 FDE modules are canonical facts. The ₹7,500 is the arithmetic difference and is published as such, not as a separate price.

**The concession in Stage 2 is deliberate and load-bearing.** "We do not yet publish employment outcomes" is true, and it is the sentence that makes the rest of the page credible. Do not soften it, do not remove it, and do not let anyone add an outcome claim it would contradict.

### 4.2 Route

`src/routes/academy.programme.tsx`:

```tsx
import { createFileRoute } from "@tanstack/react-router";
import { PageTemplate } from "~/components/templates/PageTemplate";
import { academyProgramme } from "~/content/pages/academy-programme";

export const Route = createFileRoute("/academy/programme")({
  component: () => <PageTemplate content={academyProgramme} />,
  head: () => ({
    meta: [
      { title: "Academy Programme — Quintuple" },
      {
        name: "description",
        content:
          "Twenty-five sessions across two stages. Stage 2 is closed to anyone who has not completed Stage 1.",
      },
    ],
  }),
});
```

Fifteen lines. Every remaining route is the same shape with a different content object.

**Path alias.** This uses `~/`, which is the TanStack Start default. If the repository's `tsconfig` maps a different alias, use the existing one — do not add a second convention.

---

## 5. Sitemap — the corrected procedure

`public-routes.mjs` only **exports data**. `generate-sitemap.mjs` writes `public/sitemap.xml`, and **the build never calls it** — the file is a checked-in static asset that drifts silently.

Two changes:

1. **Wire generation into the build** so it cannot drift:

```json
"scripts": {
  "build": "npm run sitemap:generate && vite build",
  "sitemap:generate": "node scripts/generate-sitemap.mjs"
}
```

2. **Add the new route to the route list** in `scripts/public-routes.mjs`.

Verify: after `npm run build`, `public/sitemap.xml` contains `/academy/programme` and still contains no `/mindfleet`, `/edu-os` or `/distributor-os` — those five come out in the routing packet.

---

## 6. Definition of done

- `npm run build` passes; `.output/` still generates.
- `/academy/programme` renders, returns 200, and appears in `sitemap.xml`.
- No two consecutive sections share a padding rhythm — confirm by inspection, at mobile and desktop.
- One inverse block on the page; the CTA band is the second inverse surface and they are not adjacent.
- Every sentence survives being read aloud without sounding like a brochure.
- Keyboard traversal reaches every control in order; the focus ring is visible on the inverse block.
- `prefers-reduced-motion` collapses every reveal.
- Baseline type errors: **still 34**, with none in `PageTemplate`, the content file, or the route.

---

## 7. What this packet does not include

- `/` — the narrative spine. It carries the FDE section in slot 2 and needs its own composition; it is next.
- The remaining product, evidence and company routes. All are content objects now.
- `/campus`, `/distribution`, `/studio` — copy not yet written.
- The form, the `enquiries` schema, Umami, release identifier, the 301s.
- The 23 dependency vulnerabilities.

Next: `BUILD-FE-036` — the home page, the four remaining product routes, `/proof` and `/security`, plus the contact fix.
