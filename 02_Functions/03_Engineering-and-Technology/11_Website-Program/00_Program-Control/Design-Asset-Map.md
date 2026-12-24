# Design Asset Map — quintt.co.in

> One row per design-handoff asset. Purpose sourced from
> Design-Team-Asset-Brief-v1.0.md and tracker §4j; wired status is a
> fresh grep of `src/routes`, `src/content`, `src/components` as of the
> last verification pass. Source of truth for "is this asset actually
> live or not" — do not assume from intent, check this table (or re-grep).

## Still-image assets

| ID | Filename (as saved) | Purpose (per Design-Team-Asset-Brief) | Intended placement | Wired status |
|---|---|---|---|---|
| A-01 | a-01-mindfleet-academy-hero.png | Academy hero — AI-guided learning session, invisible tutor | Academy bridge page hero | Not wired — page doesn't exist yet (only in HeroSection's dimension map) |
| A-02 | a-02-academy-conversation-loop.png | 5-stage vector diagram: Question→Ground→Check→Decision→Advance/Re-teach | Academy bridge page, mechanism section | Not wired |
| A-03 | a-03-academy-session-excerpt.png | Staged mockup, sample tutoring session excerpt | Proof hub Academy card | Wired (proof.json) |
| A-04 | a-04-academy-certificate.png | Staged mockup, completion certificate | Proof hub Academy card | Wired (proof.json) |
| AB-01 | ab-01-quintuple-mindfleet-ecosystem-hierarchy.png | Hierarchy diagram: Quintuple→MindFleet→3 validation environments | About page, "How It Fits Together" | Wired (diagram-image section) |
| C-01 | c-01-careers-hero.png | Careers hero photography | Careers page hero | Not wired — page still legacy type |
| C-02 | c-02-ai-guided-learning-icon.png | Icon: headphones + conversation + progression | Careers page (Academy-related role/context) | Not wired |
| C-03 | c-03-institutional-digitization-icon.png | Icon: laptop + smartphone + shared visibility | Careers page (Edu-OS-related context) | Not wired |
| C-04 | c-04-dairy-distribution-icon.png | Icon: milk + replenishment + distribution flow | Careers page (Distributor-OS-related context) | Not wired |
| C-05 | NOT IN REPO | Icon: connected functions + continuous ops + org intelligence | Careers page (MindFleet-related context) | Not generated — flag: concept language uses retired "Autonomous Enterprise" framing, needs correction before generation |
| D-01 | d-01-distributor-os-hero.png | Dairy distribution hero photography | Distributor-OS hero | Wired (heroImage) |
| D-02 | d-02-dairy-distribution-operating-flow.png | 3-node vector diagram: Distribution Ops→Field Staff→Retail Shop | Distributor-OS page, operating-flow section | Not wired |
| E-01 | e-01-edu-os-hero.png | Edu-OS hero photography | Edu-OS hero | Wired (heroImage) |
| E-02 | e-02-edu-os-digital-intervention-lifecycle.png | 5-stage vector diagram: Ground→Probe→Re-teach→Escalate→Verify | Edu-OS page, mechanism section | Not wired |
| M-01 | m-01-mindfleet-platform-hero.png | MindFleet hero photography — AI-native enterprise, invisible tech | MindFleet hero | Wired (heroImage) |
| S-01 | s-01-tenant-boundary.png | Vector diagram: 3 isolated tenant containers | Security page, auth-isolation lightbox | Wired (lightboxImage) |
| S-02 | s-02-append-only-ledger.png | Vector diagram: immutable append-only record chain | Security page, audit-trails lightbox | Wired (lightboxImage) |
| S-03 | s-03-permission-funnel.png | Vector diagram: Raw Data→Governance Filter→Permission→Authorized Visibility | Security page, access-control lightbox | Wired (lightboxImage) |
| S-04 | s-04-aggregate-cohort-visualization.png | Vector diagram: individual records→aggregated, identity removed | Security page, data-handling lightbox | Wired (lightboxImage) |

## Video assets — planned, not yet produced

| ID | Source image | Duration | Website placement | Status |
|---|---|---|---|---|
| V-01 | A-01 (MindFleet Academy hero) | 8s loop | Academy bridge page hero | NOT PRODUCED — no video files exist in design-handoff/ (confirmed Step 1) |
| V-02 | E-01 (Edu OS hero) | 8s loop | Edu-OS page hero | NOT PRODUCED |
| V-03 | D-01 (Distributor OS hero) | 8s loop | Distributor-OS page hero | NOT PRODUCED |
| V-04 | M-01 (MindFleet hero) | 8s loop | MindFleet page hero | NOT PRODUCED |

Per the source brief (pasted directly into a Brain/AG chat session, not
currently filed in vault or repo — flagging that this brief itself should
be saved somewhere durable, see open item below): all four videos are
image-to-video (Runway), muted, autoplay, looped, no controls,
desktop-only — explicit recommendation against mobile video due to
bandwidth cost vs. narrative gain. Static hero image remains the mobile
fallback and the initial-load poster on desktop before the loop fades
in. Until produced, all four pages use the static hero image only
(already wired) — no code change needed when video does land, only an
added `<video>` layer per HeroSection's existing heroImage/heroVisual
slot.

## Naming discrepancy — unresolved

The video brief's source-image references (A-01C, D-01B) imply lettered
variant selection (multiple hero image options generated, one chosen)
that doesn't match the plain filenames actually saved (a-01, d-01).
Either the saved file already IS the selected variant under a
simplified name, or variant tracking was lost between generation and
hand-off. Confirm with design team before assuming which.

## Notes

- **Wired statuses verified 2026-08-14** via `grep -rn "<asset>" src/routes src/content src/components`. Ten still-image assets wired (A-03, A-04, AB-01, D-01, E-01, M-01, S-01–S-04); eight not wired (A-01, A-02, C-01–C-04, D-02, E-02); C-05 not in repo.
- **A-01 caveat:** referenced only in `HeroSection.tsx`'s `HERO_IMAGE_DIMENSIONS` map — dimension-ready, but no route passes it as `heroImage` (Academy bridge page doesn't exist yet). Counted Not wired.
- **Careers (C-01–C-04, C-05):** page is still a `legacy`-type full-page component; the icon assets exist (C-01–C-04) but nothing references them until Careers migrates onto the config-driven renderer.
- **C-05 flag:** the icon concept's framing language ("connected functions, continuous ops, org intelligence") traces to the retired **Autonomous Enterprise** vocabulary excised in canon v1.3 (`77f026f`). The asset was never generated — if/when briefed, it must be re-worded in current IaaGS/substrate language, not the old AE framing.
- **Doctrine constraint (Design-and-Motion-Doctrine §1/§6):** A-03/A-04 are approved staged mockups with a hard real-swap trigger (first real cohort/certificate); no fabricated statistics belong in any diagram asset.

## Open item

The Design-Team-Asset-Brief content (hero image concepts, vector asset
prompts, and the Runway video matrix) currently exists only as a pasted
chat reference, not as a filed document in vault or repo. Recommend
saving it properly (e.g. as a versioned addendum to
Design-Team-Asset-Brief-v1.0.md) so it's discoverable without
re-pasting.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-14 | Initial asset map — wired status verified by fresh grep across src/routes, src/content, src/components; purposes sourced from Design-Team-Asset-Brief v1.0 and tracker §4j; planned video assets (V-01–V-04) documented as not-yet-produced. | Chief Product Architect (AI) |
