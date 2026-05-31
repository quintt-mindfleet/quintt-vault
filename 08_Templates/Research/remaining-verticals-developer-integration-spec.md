# Developer Integration Spec — Remaining Four Verticals
# Pharma OS · Logistics OS · Collections OS · Clinic OS
# All file paths relative to `quintt-main/`
# Applies the same pattern established for Edu OS.

---

## 1. CONTENT FILES
# Place each file in src/content/:
#
#   src/content/pharma-os.json
#   src/content/logistics-os.json
#   src/content/collections-os.json
#   src/content/clinic-os.json
#
# No modifications needed — the PageRenderer consumes them directly.


---

## 2. SEO REGISTRY
# File: src/lib/seo/registry.ts
# Add all four entries:

'/mindfleet/pharma-os': {
  title: 'Pharma OS | Governance Intelligence for Pharmaceutical Distribution',
  description:
    'MindFleet Pharma OS is the governance-first AI operating system for pharma distributors and stockists. Batch-level expiry intelligence, Schedule H1 compliance, NPPA conformance, and collections — governed.',
  openGraph: {
    title: 'Pharma OS | MindFleet for Pharmaceutical Distribution',
    description:
      'The first AI Operating System built for Indian pharma distribution. Batch expiry prediction, automated Schedule H1 registers, NPPA ceiling conformance, and collection intelligence — all governed.',
    image: defaultSocialImage,
  },
},

'/mindfleet/logistics-os': {
  title: 'Logistics OS | Governance Intelligence for Fleet Operators',
  description:
    'MindFleet Logistics OS is the governance-first AI operating system for fleet owners and regional 3PLs. Trip economics, e-way bill compliance, detention intelligence, and collections — governed.',
  openGraph: {
    title: 'Logistics OS | MindFleet for Fleet Operations',
    description:
      'The first AI Operating System built for Indian fleet operators. Per-trip cost truth, automated e-way bills, detention evidence, and payment cycle intelligence — all governed.',
    image: defaultSocialImage,
  },
},

'/mindfleet/collections-os': {
  title: 'Collections OS | Governance Intelligence for Loan Recovery',
  description:
    'MindFleet Collections OS is the governance-first AI operating system for NBFC recovery teams and collection agencies. Compliant contact management, portfolio intelligence, and RBI audit trails — governed.',
  openGraph: {
    title: 'Collections OS | MindFleet for Loan Recovery',
    description:
      'The first AI Operating System built for Indian loan collections operations. RBI-compliant contact enforcement, recovery-funnel intelligence, and automatic audit trails — all governed.',
    image: defaultSocialImage,
  },
},

'/mindfleet/clinic-os': {
  title: 'Clinic OS | Governance Intelligence for Clinics and Polyclinics',
  description:
    'MindFleet Clinic OS is the governance-first AI operating system for multi-doctor practices. Patient panel management, revenue cycle intelligence, ABDM compliance, and DPDP consent — governed.',
  openGraph: {
    title: 'Clinic OS | MindFleet for Healthcare Practices',
    description:
      'The first AI Operating System built for Indian clinics and polyclinics. ABDM-compliant records, DPDP consent governance, panel recall intelligence, and revenue leakage detection — all governed.',
    image: defaultSocialImage,
  },
},


---

## 3. ROUTE REGISTRATION
# File: src/routes/marketing-page-routes.tsx
# Add all four routes following the Distributor OS / Edu OS pattern:

{
  path: '/mindfleet/pharma-os',
  lazy: () => import('../renderer/PageRenderer').then((m) => ({
    Component: () => m.default({ contentPath: 'pharma-os' }),
  })),
},
{
  path: '/mindfleet/logistics-os',
  lazy: () => import('../renderer/PageRenderer').then((m) => ({
    Component: () => m.default({ contentPath: 'logistics-os' }),
  })),
},
{
  path: '/mindfleet/collections-os',
  lazy: () => import('../renderer/PageRenderer').then((m) => ({
    Component: () => m.default({ contentPath: 'collections-os' }),
  })),
},
{
  path: '/mindfleet/clinic-os',
  lazy: () => import('../renderer/PageRenderer').then((m) => ({
    Component: () => m.default({ contentPath: 'clinic-os' }),
  })),
},


---

## 4. NAVIGATION ENTRIES
# File: src/config/navigation.ts
# Add all four to the MindFleet dropdown, after 'Edu OS':

{
  label: 'Pharma OS',
  href: '/mindfleet/pharma-os',
  description: 'Governance intelligence for pharmaceutical distribution and stockists.',
},
{
  label: 'Logistics OS',
  href: '/mindfleet/logistics-os',
  description: 'Fleet and trip governance for regional transporters and 3PLs.',
},
{
  label: 'Collections OS',
  href: '/mindfleet/collections-os',
  description: 'RBI-compliant recovery intelligence for NBFCs and collection agencies.',
},
{
  label: 'Clinic OS',
  href: '/mindfleet/clinic-os',
  description: 'Patient panel and compliance governance for clinics and polyclinics.',
},

# NOTE ON NAV DEPTH: Five vertical pages plus Distributor OS in one dropdown
# may be too long for comfortable navigation. Consider grouping verticals
# under a "Verticals" sub-heading or creating a dedicated /mindfleet/verticals
# overview page that links to all six. Founder decision required.


---

## 5. HOMEPAGE EXPANSION SECTION UPDATE
# File: src/content/home.json
# The "Governed AI across industries" section currently has placeholder cards.
# Update all four industry cards to link to live vertical pages:
#
#   Distribution → already links to /mindfleet/distributor-os (verify)
#   Education    → /mindfleet/edu-os
#   Pharma       → /mindfleet/pharma-os
#   Financial Services (Collections) → /mindfleet/collections-os
#   Healthcare (Clinic) → /mindfleet/clinic-os
#   Logistics    → /mindfleet/logistics-os
#
# Update each card description to match the vertical's hero subtitle.
# Do not add all six to a four-card layout — either expand to 6 cards
# or consolidate to the most commercially relevant (Founder decision).


---

## 6. NEW SECTION TYPES — RENDERING NOTES

All five vertical pages (including Edu OS) share these section types.
Sections introduced in Edu OS (projections, academy_bridge, forcing_function)
apply here with minor variations:

A. `projections` — same 5-item metric grid structure across all verticals.
   The disclaimer text in `projections.disclaimer` MUST be rendered visibly
   above the grid. This is non-negotiable brand and legal protection.

B. `forcing_function` — 3-item list, same structure as `failure` section.
   Reuse the failure section component.

C. `distributor_bridge` — present in Pharma OS and Logistics OS only.
   Same structure as `academy_bridge` in Edu OS. A contextual interstitial
   section linking to /mindfleet/distributor-os. Not a CTA band.

D. `regulatory_boundary` — present in Collections OS only.
   A 2-column "IS / IS NOT" section. New component required.
   Render as two side-by-side lists with distinct styling (green/positive
   vs neutral/bounded). This section is legally important — do not omit
   or condense it.

E. `data_governance_note` — present in Clinic OS only.
   A standalone explanatory band, similar in layout to the distributor_bridge
   but without a CTA. Dark background recommended to signal gravity.


---

## 7. CONTACT FORM — VERTICAL ROUTING
# File: src/pages/Contact.tsx
# Each vertical CTA links with ?type=product&vertical=[slug]
# Vertical slugs: pharma-os, logistics-os, collections-os, clinic-os
# Ensure the vertical query param is captured in the Supabase submission
# so lead source by vertical is trackable from day one.


---

## 8. SITEMAP UPDATE
# File: public/sitemap.xml
# Add all four new routes at priority 0.8:
#
#   https://www.quintt.co.in/mindfleet/pharma-os
#   https://www.quintt.co.in/mindfleet/logistics-os
#   https://www.quintt.co.in/mindfleet/collections-os
#   https://www.quintt.co.in/mindfleet/clinic-os


---

## 9. CRITICAL NOTE — COLLECTIONS OS REGULATORY BOUNDARY SECTION

The `regulatory_boundary` section in collections-os.json is not optional
and must not be condensed into a tooltip or footnote. It must render as a
visible, readable section on the page. Reason: in India's financial services
regulatory environment, any platform that could be perceived as engaging in
regulated recovery activity without a licence faces RBI enforcement risk.
The boundary section is both a user-facing clarity mechanism and Quintuple's
regulatory protection layer. Treat it with the same visibility discipline
as the projections disclaimer.


---

## 10. VAULT PLACEMENT (all four specs)
#
# Pharma OS content spec:
#   Quintuple-KB/03_Verticals/04_Pharma-OS/pharma-os-website-content-spec-v1.0.md
#
# Logistics OS content spec:
#   Quintuple-KB/03_Verticals/05_Logistics-OS/logistics-os-website-content-spec-v1.0.md
#
# Collections OS content spec:
#   Quintuple-KB/03_Verticals/06_Collections-OS/collections-os-website-content-spec-v1.0.md
#
# Clinic OS content spec:
#   Quintuple-KB/03_Verticals/07_Clinic-OS/clinic-os-website-content-spec-v1.0.md
#
# Git commit message for website repo:
#   feat(website): add four vertical pages — Pharma OS, Logistics OS,
#   Collections OS, Clinic OS — content JSON, SEO, routes, nav entries
