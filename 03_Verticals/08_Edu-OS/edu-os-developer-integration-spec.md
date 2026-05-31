# Edu OS — Developer Integration Spec
# Drop `edu-os.json` into `src/content/` and make the following additions.
# All file paths relative to `quintt-main/`.

---

## 1. CONTENT FILE
# Place: src/content/edu-os.json
# Source: the edu-os.json file delivered alongside this spec.
# No modifications needed — the PageRenderer will consume it directly.


---

## 2. SEO REGISTRY
# File: src/lib/seo/registry.ts
# Add this entry to the registry object, following the existing pattern:

'/mindfleet/edu-os': {
  title: 'Edu OS | Institutional Intelligence for Indian Higher Education',
  description:
    'MindFleet Edu OS is the governance-first AI operating system for colleges, polyclinics, and coaching institutions. Unify attendance, academics, compliance, and faculty intelligence into one governed layer.',
  openGraph: {
    title: 'Edu OS | MindFleet for Education',
    description:
      'The first AI Operating System built for Indian higher education. Real-time student intelligence, automated NAAC compliance, and institutional decision support — governed by MindFleet.',
    image: defaultSocialImage,   // reuse existing default until a vertical OG image is created
  },
},


---

## 3. ROUTE REGISTRATION
# File: src/routes/marketing-page-routes.tsx
# Add to the existing marketing routes array, following the Distributor OS pattern:

{
  path: '/mindfleet/edu-os',
  lazy: () => import('../renderer/PageRenderer').then((m) => ({
    Component: () => m.default({ contentPath: 'edu-os' }),
  })),
},

# Note: if the project uses a different lazy-load pattern, match the existing
# Distributor OS route registration exactly — only the path and contentPath change.


---

## 4. NAVIGATION ENTRY
# File: src/config/navigation.ts
# Add to the MindFleet dropdown items array, after 'Distributor OS':

{
  label: 'Edu OS',
  href: '/mindfleet/edu-os',
  description: 'Institutional intelligence for colleges and higher education.',
},


---

## 5. HOMEPAGE EXPANSION SECTION UPDATE
# File: src/content/home.json
# The existing "Governed AI across industries" section has placeholder cards.
# Update the Education card item to link to the live page:

# Find: the Education industry card (currently a placeholder)
# Change href from null / '#' to: '/mindfleet/edu-os'
# Update description to:
#   "Institutional intelligence for Indian higher education —
#    attendance, academics, compliance, and faculty in one governed layer."


---

## 6. SECTION RENDERING NOTES FOR THE DEVELOPER

The edu-os.json introduces two sections not present in distributor-os.json:

  A. `projections` — a 5-item metric grid with:
       - metric (string)
       - value (string, formatted)
       - timeframe (string)
       - basis (string, shown as fine print)
     Recommended render: a 2-col or 3-col card grid with the disclaimer
     text rendered above the grid in a muted small font.
     Important: the disclaimer text in `projections.disclaimer` MUST be
     rendered visibly — do not bury it. It is the legal/brand protection.

  B. `academy_bridge` — a standalone section with title, description,
     and a single CTA linking to academy.quintt.co.in.
     Recommended render: a light-toned interstitial band, visually distinct
     from the main content flow. Not a CTA band — a contextual bridge section.

  C. `forcing_function` — a 3-item section (same structure as `failure`).
     Can reuse the same component used for the "Why existing tools fail" section.

  D. `architecture.layers` — a 5-item list (vs the 7-item surfaces in Distributor OS).
     Each item has: layer (label), title, description.
     Recommended: render the layer label as a small monospace tag above the title.

All other sections (hero, problem, failure, narrative, cta_band) follow the
exact same structure as distributor-os.json and should render without new components.


---

## 7. CONTACT FORM — VERTICAL ROUTING
# File: src/pages/Contact.tsx
# The hero CTA links to: /contact?type=product&vertical=edu-os
# Ensure the contact form reads the `vertical` query param and:
#   a) Pre-selects the "Product / Platform Inquiry" radio
#   b) Optionally pre-populates a hidden field with vertical=edu-os
#      so Supabase captures which vertical the lead came from.
# This is a low-priority enhancement — the CTA works without it,
# but the lead intelligence value is significant.


---

## 8. SITEMAP UPDATE
# File: public/sitemap.xml
# Add: <url><loc>https://www.quintt.co.in/mindfleet/edu-os</loc></url>
# Priority: 0.8 (same as distributor-os)
# Changefreq: monthly


---

## 9. VAULT PLACEMENT
# The canonical content document for this page lives at:
#   Quintuple-KB/03_Verticals/08_Edu-OS/edu-os-website-content-spec-v1.0.md
# Git commit message:
#   feat(website): add Edu OS vertical page — content JSON, SEO, route, nav
