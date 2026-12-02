---
title: "Quintuple — Company-Wide Brand Identity Work Area"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# Company-wide visual identity — work area

This area will hold Founder-reviewed visual identity work for Quintuple and its products, with Academy as the first application. It is located under Academy for the current vault redesign, not because the identity applies to Academy alone. Start with the [[quintuple-company-vision-mission-and-values-v0.1|company foundation]], [[quintuple-brand-hierarchy-and-product-relationships-v0.1|brand hierarchy]] and the [[quintuple-origin-and-logo-concept-v0.1|Founder’s five-loop concept]].

The Founder has described a premium, rich experience with inspiration from Apple's clarity and craft, adapted to Quintuple's own identity. The Founder identified the supplied Apple-inspired skill as a major reference alongside other [[academy-frontend-design-craft-discussion-guidance-v0.1|frontend craft research]], principles and design laws; apply them where appropriate, not as universal mandates. This is guidance, not a fixed design system or a change to binding requirements. The existing [[Brand-Color-System-v2.0|company colour-system source]] is historical/current-source evidence to review: its metadata and text have different review-status wording, and it is **not automatically the new palette**. A final replacement or amendment requires an explicit controlled decision.

**Founder-selected colour options:** cutting-mat green / cream / vermilion is primary, and deep plum / rice white / matcha is secondary, as detailed below. Other palette studies remain concepts. **Not selected:** final logo or loop rendering, fonts, brand lockups, dark/light mode rules, design tokens, screen layouts, accessibility standard, technology or implementation. After recommendations are discussed, prepare **two or three separate sample UI layouts** for Founder choice. Originality, legibility, licensing, accessibility and trademark review remain relevant; no production claim or public asset follows from a sample.

The existing website is a later application of the new identity, after Academy development and production go-live as the Founder directed. No website changes are made here.

## Brand personality and experience — active discussion

The Founder considers brand scope and hierarchy complete as the first discussion stage and wants to discuss the brand personality and experience next. This milestone does not independently approve unresolved technical architecture, visual design, trademarks or development. Existing [[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|D-554]] names QUINT as the technology layer intended to power MindFleet and distinguishes it from the personas; the Founder subsequently described QUINT as a central governance layer. The detailed technical relationship still needs controlled reconciliation, without presuming a deployed system.

The Founder wants an AI-native experience centred on identifiable AI personas, not a conventional chatbot attached to an ordinary interface. They are exploring 3D characters and realistic conversation, with early models that can be improved rather than delaying progress for visual perfection. How to visualise QUINT and how to visualise each persona are separate choices. D-556 already records the AI-native direction and the 3D concept as exploratory: [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|pre-product experience direction]].

### Working recommendations — concept approval is recorded below

- **Personality:** capable, clear, thoughtful and accountable; warm without pretending to be human; calm and respectful without being passive. The identity should explain uncertainty and limitations and let the user direct, question and choose.
- **QUINT:** the Founder has approved the selected abstract design concept and primary/secondary palette options described below; exact five-loop geometry, final material treatment, animation and any final logo remain open. QUINT should not be confused with Nex or represented as an extra human approver. Any visual status must be backed by actual evidence; animation or a symbol does not prove a control has run.
- **Personas:** explore a family of identifiable characters with a common visual grammar but distinct roles. A refined, stylised human-like 3D identity is one promising direction to compare with realistic digital-human and non-human options. Human-like conversation means clarity, timing and responsiveness, not a claim that the persona is human. The Founder has not selected gender, likeness, appearance, voice, animation, avatar type or realism level.
- **Interaction:** conversation and structured content should work together. Make the persona's role visible, distinguish a suggestion from an action and its actual state, enable user control and show useful evidence where authorised. Do not imply a handoff or action occurred if it did not. Important states must not depend only on colour, sound or motion.
- **Inclusive fallbacks:** equivalent core tasks via text and accessible semantic controls, keyboard/screen-reader support, captions or transcripts for any voice, reduced-motion/static option, and graceful no-3D/low-bandwidth fallback. A static representation is not an inferior experience or a different permission model. Voice input/output, privacy, processing locations and consent remain separate decisions.
- **Iterate:** consider one representative persona with simple, replaceable assets and a small set of truthful presentation states before detailed visual refinement. Preserve a path for an artist to improve the character without changing its governed identity or permissions. A concept exercise is not approval to build Academy.

### Tool research — shortlist, not a selection

| Tool | Best candidate role | Qualification |
|---|---|---|
| PlayCanvas | Candidate real-time web 3D engine for code-controlled characters and environment. Its [engine documentation](https://developer.playcanvas.com/user-manual/engine/) describes WebGL 2 / WebGPU, animation, glTF and MIT-licensed core. | Visual quality depends on assets and lighting, not the engine alone; verify device performance and product/editor/hosting terms. |
| Needle Engine | Candidate when artists need a Blender/Unity-to-web pipeline; its [documentation](https://engine.needle.tools/docs/why.html) describes a three.js and glTF-based workflow. | [Commercial licensing](https://engine.needle.tools/docs/reference/faq.html) and hosting/export terms need review. |
| Spline | Candidate for quick visual 3D scene exploration and embedded interactive accents; [code export](https://docs.spline.design/exporting-your-scene/web/exporting-as-code) supports React and other formats. | [Self-hosted export](https://docs.spline.design/exporting-your-scene/web/exporting-as-self-hosted-project) is listed as Enterprise; check dependencies, licensing, security, ownership and portability before adoption. Not assumed to solve realistic character rigging or lip sync. |
| Three.js / React Three Fiber | Additional candidate for code-led web 3D and, if React is chosen, a React scene layer; see [React Three Fiber documentation](https://r3f.docs.pmnd.rs/getting-started/your-first-scene). | Requires more assembly; React itself is not yet selected for this work. |
| Remotion | Candidate for code-driven **video** explainers, not the primary live avatar engine; [official site](https://www.remotion.dev/) and [licensing](https://www.remotion.dev/pricing). | Verify commercial licence and rendering/data handling; a pre-rendered video is not the same as an interactive avatar. |
| Manim | Candidate for scripted mathematical and technical explainer animations; its [quickstart](https://docs.manim.community/en/stable/tutorials/quickstart.html) renders video. | Not the primary live interactive persona engine. |

None of these tools alone supplies a finished high-quality character, animation rig, voice, reliable lip sync, governance or accessible UI. Gaussian splatting is worth evaluating for scanned scenes if needed, but should not be assumed to be the right representation for an expressive, deforming speaking character. Evaluate actual asset quality, commercial rights, authoring and runtime costs, offline/self-hosting options, device performance, privacy and supplier dependencies before choosing. No library or provider has been approved.

### Founder clarification — text interaction and QUINT exploration

- The Founder confirmed QUINT as **an abstract, recognisable governing presence**. Explore the historical five Möbius-inspired loop concept, including whether a shared visual form might serve both the mark and the animated QUINT presence. A shared mark is an option, not a final logo or visual identity decision.
- The Founder wants an initial **3D persona-style element that adapts to different screen sizes**. The current release's interactive AI conversation is **text-based**; facial expressions, lip sync and conversational voice are not needed for this release. Conversational voice and greater avatar realism can be explored in phase two, without treating that phase or its implementation as approved.
- This conversational-voice direction does not by itself remove the separate first-release direction for **prepared English lesson audio** in [[academy-product-scope-and-first-release-boundary-v0.8|Academy scope]] §§2 and 5. Prepared lesson audio is not a live voice conversation. Any change to that separate scope needs explicit review.
- The Founder **approved the selected AI-generated [[quint-governance-presence-exploration.png|QUINT presence image]] as a design concept**. It is a **2D still**, not an editable 3D model or animated asset, and it is not proven to contain five mathematically valid Möbius strips. Approval is at concept level: it does not select a final logo or asset, establish trademark clearance, or authorise implementation. A shared form for the company mark and QUINT presence remains a possibility to be reviewed, not a separately approved logo decision. The visual itself must not be treated as proof that a governance control has been verified.
- **Colour direction from Founder:** the eventual QUINT element should use colour that reflects the brand voice, not simply one plain colour. The silver/charcoal appearance in the original concept is illustrative, not the selected palette. The Founder subsequently selected primary and secondary palette options below; final gradients, exact QUINT material treatment and production assets remain for review.
- Illustrative responsive placement, non-visual/text access, a still or reduced-motion alternative, and real state-driven communication remain to be designed and tested. Never use the visual alone to communicate permissions or falsely imply a completed check.

### Persona visual samples — Founder review

At the Founder’s request, four AI-generated visual samples explore one consistent human-like 3D-rendered family. The Founder clarified that these are **references only** and that the eventual persona designs should be **Indian-based**; develop and review those designs during the later implementation stage. Do not treat the current samples as selected final appearances, or infer a particular region, skin tone, ethnicity, gender, attire, accent or stereotype from that direction. India includes diverse appearances; specific representations remain for Founder review.

These samples are **2D still images**, not rigged 3D models, animated characters or approved persona appearances. Likeness, perceived gender, clothing, colour and assignment to a role are illustrative, not decisions. They are intentionally realistic-looking, so an eventual interface must identify the personas as AI, not imply they are real people. How the selected palette options apply to the personas remains for review. Accessibility, image and likeness rights, technical feasibility and the non-visual experience remain open. The Founder’s reference to a later implementation stage does not itself authorise development.

- [[persona-nex-concept.png|Nexor / Nex — coordination concept]]
- [[persona-lumi-concept.png|Lumitor / Lumi — learning concept]]
- [[persona-orbi-concept.png|Orbitor / Orbi — support concept]]
- [[persona-pris-concept.png|Prismor / Pris — ethics advisory concept]]

The samples can be discussed as an overall family and individually; the Founder can approve, reject or request revisions. None grants persona authority or changes existing scope, privacy, access, assessment or release rules.

### Approved persona-charter baseline

The Founder correctly identified that the individual Academy persona charters already define purpose, users, behaviour and governance boundaries. These are the starting point, not blank-slate personality exercises:

- [[academy-nex-persona-charter-v1.0|Nex §1]] — coordinate governed handoffs and prepare actual denied requests for Founder review with minimum relevant context.
- [[academy-lumi-persona-charter-v1.0|Lumi §1]] — explain approved teaching, adapt explanations, identify as AI and communicate uncertainty.
- [[academy-orbi-persona-charter-v1.0|Orbi §1]] — explain approved information and known status, disclose AI and handoffs, and provide the appropriate human-support route.
- [[academy-pris-persona-charter-v1.0|Pris §1]] — advise on authorised governance questions, flag uncertainty and prepare concerns for an authorised human; independent controls enforce access.

These are approved initial Academy charters at their stated scope, not evidence of deployed personas or a fully specified company-wide copy and visual style guide. Do not infer that a persona is available to every user or that another persona's rights transfer to it.

### Founder’s broader persona-led experience vision

The Founder’s examples describe the **brand experience as a whole**, not a decision on the onboarding screen or any other individual screen. They envisage identifiable Indian-based personas as responsive 3D elements with basic animation, communicating through text. QUINT is presented as the recognisable governing presence; personas are distinct AI identities that can work together around the user’s needs rather than appearing as an ordinary chatbot.

A welcome that introduces QUINT and the personas and an onboarding agent that learns user needs and recommends an appropriate journey illustrate the desired sense of guided introduction. The Founder envisages Nex introducing this experience, without giving all users ongoing Nex access. Another illustration is Orbi visibly joining a learner’s interaction with Lumi to help with a support request, then leaving so Lumi can continue. These examples convey coordination, clarity and continuity; they do not select screens, detailed flows, copy, fields, recommendation rules, a new agent identity or implementation. Individual screens and journeys will be discussed during their respective design phases.

Build on the approved persona charters for roles, behaviours and audiences; the Founder suggested that each persona’s writing style could also belong in its charter. Any substantive charter change needs controlled review and explicit approval. Nex’s current Academy charter restricts its audience, so a general user-facing Nex welcome would need reconciliation before being treated as authorised; that decision can be considered in the relevant design phase. Similarly, persona coordination must preserve existing account, permission and privacy boundaries, share only authorised minimum context, and describe a support request as created only when creation is confirmed. These illustrations do not change the approved release scope or establish deployed capabilities.

### Remaining brand personality and experience discussions

1. **Personality and tone:** begin with the Founder-approved Academy persona charters, not a fresh generic choice. The charters define roles, audiences, permitted behaviour and important communication boundaries; compare their wording with the desired company-wide voice and discuss only gaps such as shared writing style, warmth and application in specific interactions. Do not represent this comparison as a new approval or alter the charters without a controlled decision.
2. **Human direction and initiative:** build on the existing charters' approved boundaries; discuss only unresolved interaction details such as how a suggestion or authorised action is presented to the user. Do not reopen or relax existing permissions or required approvals.
3. **Persona roles and coordination:** use the approved roles and handoff safeguards as the baseline; discuss their visible presentation, not automatic changes to privacy, access or denial-routing rules.
4. **QUINT’s experience:** when and how the approved abstract concept appears alongside the personas and how users inspect actual states or evidence; no visual by itself proves a control.
5. **Responsive and inclusive presentation:** 3D placement, animation states, optional or static/nonvisual alternatives, accessible text, keyboard and assistive-tech operation, performance and small-screen behaviour.
6. **Illustrative scenarios:** discuss representative interactions and their success, pending, failure, unclear and boundary states before screen-by-screen layouts. Voice and more realistic expression are later exploration; prepared lesson audio remains separately scoped.

Specific persona appearance, typography, final logo, tool selection and the two or three sample layouts for one representative screen remain separate reviews. These questions are a discussion plan, not new approved product features or permissions.

## Colour palette — exploration and Founder-selected options

The Founder asked for possible Quintuple colour patterns using four principles: proportional restraint, contrast and chroma separation, hue harmony, and separation of the action accent from functional status colours. The company-wide identity is considered first, with Academy as its first application. These three candidate **starting points** are not approved brand colours or a design system.

**Application:** use 60/30/10 as a flexible visual-composition heuristic, not a measured rule or an accessibility standard: predominantly calm surfaces, supporting surfaces and text, with a limited accent for links, primary actions, focus/selection and restrained focal highlights. A dense learning page and a 3D brand moment can need different proportions. Distinguish decorative colour from actual state: a QUINT highlight must not imply a check has occurred. Keep essential controls and status legible, including in no-3D and reduced-motion views. Dark and light versions use related, separately tuned accent shades; hue alone does not establish sufficient contrast.

| Candidate / character | Light page · surface · text · accent | Dark page · surface · text · accent | Harmony and trade-off |
|---|---|---|---|
| **A — Signal Blue:** precise, clear, composed | `#F7F9FC` · `#FFFFFF` · `#142235` · `#175CD3` | `#0D1522` · `#192638` · `#EAF1FA` · `#8FBFFF` | Analogous blue against blue-tinted neutrals; familiar and versatile, but needs distinctive QUINT material and form to avoid a generic technology look. |
| **B — Intelligent Amethyst:** thoughtful, distinctive, human | `#FAF8FC` · `#FFFFFF` · `#261B32` · `#6D3FC0` | `#17121E` · `#272032` · `#F3EDF9` · `#C4A4FF` | Violet with subtly related plum neutrals; echoes the earlier amethyst family without assuming the existing colour system is unchanged. Potentially richer for the persona-led experience; excessive purple glow could feel theatrical. |
| **C — Deep Teal:** calm, grounded, collaborative | `#F5FAF9` · `#FFFFFF` · `#102D31` · `#006B78` | `#0D1B1E` · `#1C3033` · `#E8F4F2` · `#64CCD0` | Analogous blue-green with cool neutrals; approachable, but its proximity to success green makes clear labels, icons and distinct status treatment particularly important. |

Suggested **functional text/icon colours**, initially common to the directions: success light `#167044`, dark `#6DDC9A`; warning light `#8A4B00`, dark `#F6C768`; error light `#B42318`, dark `#FF9D96`. These are for contrast exploration on the stated surfaces, not blanket approval for backgrounds, text over badges, gradients or all contexts. Accompany every meaningful state with a text label or other visible cue and accessible semantics; a colour alone cannot communicate a live, success, warning or error state.

**How to use a candidate:** in light mode use the listed light accent for links and primary-button fill with white button text; in dark mode use the listed dark accent for links and button fill with the candidate's dark page colour as button text. Underline inline links; retain a visible, adequately contrasting keyboard focus indicator. Secondary controls should use neutral treatments, not a competing high-chroma colour. For QUINT, explore a restrained family of related hues and materials rather than one flat colour; these are illustrative visual treatments, not evidence of governance or a final logo. Do not place readable text on a gradient, image or 3D element without testing the actual rendered combination.

**Contrast spot checks:** calculated using the WCAG sRGB relative-luminance formula for the exact solid hexadecimal pairs above. Light accent text against its page and white primary-button text against the light accent respectively: A **5.68:1 / 5.99:1**, B **6.37:1 / 6.73:1**, C **5.90:1 / 6.22:1**. Dark accent text against its page and dark-page-coloured button text against the dark accent respectively: A **9.64:1 / 9.64:1**, B **8.85:1 / 8.85:1**, C **9.30:1 / 9.30:1**. The same accent also exceeds 4.5:1 against the stated card surface in each mode; proposed status colours exceed 4.5:1 against each stated page and card surface. Rounded values are descriptive; actual compliance decisions use unrounded values. These are pair checks only, not proof of page- or product-level conformance. Check every actual combination, focus/selected states, graphics, opacity, gradients and adjacent surfaces, then test rendered designs and assistive use.

As a proposed minimum design target, WCAG 2.2 AA specifies [4.5:1 for normal text and 3:1 for large text](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), with [3:1 for applicable meaningful UI and graphics against adjacent colours](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html); [colour cannot be the sole visual means of conveying information](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html). The exact standard for the product remains to be agreed; this exploration does not claim compliance.

**Earlier working recommendation:** B was recommended among the single-accent starting points above. The Founder has since clarified that the desired direction is a multi-colour accent relationship; see the new studies below rather than treating that earlier recommendation as the current preference. The existing [[Brand-Color-System-v2.0|colour-system source]] has locked frontmatter, an approved metadata entry and a migrated-review-pending note, and claims broad authority. Its existing amethyst and other colours are relevant context, but these candidates do not amend or supersede that source; any adopted replacement requires explicit controlled reconciliation. The existing website remains deferred. Typography, font licensing and script coverage follow as a separate discussion; screen layouts follow later.

### Visual colour studies — Founder review

At the Founder’s request, three straight-on visual studies use the **same composition** to make the accent and its light/dark surroundings directly comparable:

- [[colour-study-a-signal-blue.png|A — Signal Blue]]
- [[colour-study-b-intelligent-amethyst.png|B — Intelligent Amethyst]]
- [[colour-study-c-deep-teal.png|C — Deep Teal]]

Each study applies the candidate’s listed solid colour values to backgrounds, surfaces, type, buttons and swatches; functional-state colours are shown with labels. The selected QUINT concept still is reused with a slight illustrative colour tint, not re-created as an approved coloured logo or 3D asset. Image tint, placeholder copy, typeface and the sample composition are solely for comparing colour, not proposed approvals of a screen, tagline, typography or QUINT material. Display settings can affect perceived colour. Contrast calculations above cover specified solid pairs, not the rendered image, artwork or all interface states. These earlier single-accent palettes remain concepts; the Founder’s selections are recorded below.

### Multi-colour accents — updated Founder direction

The Founder clarified that the intended identity uses **multiple colours in relationship**, not merely an isolated single-colour accent: a restrained base can become lively when a contrasting hue is introduced. The examples were night black `#010A12`, moon white written as `1f1f7fb`, and bioluminescent blue `#1AACEA`; and a complementary relationship of dusky rose, oxblood and lively leaf green. The written moon-white value has seven hexadecimal digits; `#F1F7FB` is a **temporary interpretation** for those studies, not a confirmed correction or approved colour. The Founder wanted the palette decided before regenerating the approved QUINT element; the subsequent palette selection and element colour studies are recorded below.

The following straight-on studies use an identical, abstract **colour-only** composition in both appearances; the strokes are not a new logo and the sample typography, copy and controls are illustrative. Their exact solid fills and text colours are shown in each study:

| Candidate | Light page / surface / action / supporting accent | Dark page / surface / action / supporting accent | Character |
|---|---|---|---|
| [[colour-study-multicolour-night-signal.png|01 — Night Signal]] | `#F1F7FB` / `#FFFFFF` / `#006A9B` / `#6B36B1` | `#010A12` / `#122533` / `#1AACEA` / `#C5A1FF` | Blue brings energy to night and moon neutrals; violet adds a second accent. |
| [[colour-study-multicolour-rose-grove.png|02 — Rose & Grove]] | `#F8F1F3` / `#FFFFFF` / `#772B48` / `#396A1F` | `#3A1722` / `#552A36` / `#F3B6CB` / `#8EDB58` | Oxblood and rose meet leaf green for warmer, organic contrast. |
| [[colour-study-multicolour-prismatic.png|03 — Prismatic Current]] | `#F5F4FA` / `#FFFFFF` / `#5B41B6` / `#00727C` | `#11152D` / `#20274B` / `#BAA6FF` / `#71E3E1` | Violet and cyan produce a cooler, layered intelligence. |

These are palettes for discussion, not approved tokens. One accent can carry primary interaction while the other adds selective visual character; apply 60/30/10 as a flexible guide, not a strict quota. In Rose & Grove the leaf green is illustrative decoration, not an automatic success state; both green and oxblood/rose require care to avoid confusion with success and errors. Semantic colours, textual labels, non-colour cues, and component rules need separate design and testing in any chosen palette. No 3D highlight or visual implies a control has run.

Solid-pair WCAG luminance spot checks: light action text against its page / white text against its action fill, respectively, are Night Signal **5.50:1 / 5.94:1**, Rose & Grove **8.49:1 / 9.44:1**, Prismatic Current **6.68:1 / 7.30:1**. Dark action against its page / dark-page-coloured text on action fill are Night Signal **7.72:1 / 7.72:1**, Rose & Grove **9.33:1 / 9.33:1**, Prismatic Current **8.54:1 / 8.54:1**. The supporting accent text against its page also exceeds 4.5:1 in each study; rounded numbers are descriptive. This is not a conformance audit: rendered controls, adjacent backgrounds, focus, illustrations and status treatments all require further checking.

### Founder-supplied three-colour studies

The Founder requested that the accent be the brightest, most attention-grabbing colour and supplied three exact combinations. The original straight-on studies used the same composition for a like-for-like comparison. The primary and secondary studies were mistakenly replaced with dashboard concepts. At the Founder’s request the exact original study PNGs have now been restored from Git commit [`deb70add70ec3bb9490174f25745dd1234e3a307`](https://github.com/quintt-mindfleet/quintt-vault/tree/deb70add70ec3bb9490174f25745dd1234e3a307/03_Verticals/02_Academy/02_Product-and-Experience/01_Company-Wide-Brand-Identity/Concepts) into `Approved/`, while the dashboard previews have separate names and paths. The unselected Whitewash / Olive / Pink image remains an original concept.

| Study | Light base | Dark base | Pop accent |
|---|---|---|---|
| [[colour-founder-whitewash-olive-pink.png|Whitewash / Olive / Pink]] | `#EBE7E2` | `#313607` | `#D9399C` |
| [[colour-founder-plum-rice-matcha.png|Plum / Rice / Matcha]] | `#F7E9D7` | `#3D1219` | `#95CA41` |
| [[colour-founder-green-cream-vermilion.png|Green / Cream / Vermilion]] | `#F6E4CD` | `#243518` | `#EB4418` |

**Interpretation:** make the accent the most vivid, chromatic focal colour and keep other colourful elements restrained. Literally highest luminance across an entire light appearance cannot be achieved with these exact values: each white/cream base is lighter than its accent. A different interpretation of “brightest” or different base values would need Founder discussion; do not silently change the supplied hex values.

**Contrast and semantics:** a WCAG sRGB solid-pair calculation gives accent against light base **3.40:1**, **1.63:1** and **3.15:1**, respectively; none meets the 4.5:1 normal-text target. Accent against dark base is **3.02:1**, **8.32:1** and **3.36:1**, respectively. Black text on the three accent fills is **5.02:1**, **10.80:1** and **5.37:1**. These rounded figures cover only the named pairs, not every component or accessibility requirement. Use the dark base for readable text on light surfaces, or independently verify another appropriate treatment; never assume the accent itself is suitable for small text against the light base. If a rendered control uses an accent fill, test its actual label, outline, surrounding surfaces, focus and states. Green and vermilion also risk confusion with success and error: functional states remain distinct in role and require labels and other non-colour cues. Neither the images nor these spot checks constitute accessibility conformance.

These were originally Founder-proposed explorations; the Founder subsequently selected Green / Cream / Vermilion as primary and Plum / Rice / Matcha as secondary. Whitewash / Olive / Pink and the other unselected palette studies remain concepts. Typography, screen design and production assets remain separate decisions.

### Last comparison study — Night / Moon / Blue

At the Founder’s request, [[colour-founder-night-moon-blue.png|a fourth visual study]] repeats the same composition as the three studies above using night black `#010A12`, bioluminescent blue `#1AACEA`, and **provisional** moon white `#F1F7FB`. The moon-white spelling supplied, `1f1f7fb`, has seven hexadecimal digits; confirmation is still needed. This study intentionally uses no violet or other competing accent; it is separate from the earlier Night Signal proposal. The display frame and sample text on blue use black; the illustration does not regenerate QUINT.

Solid-pair contrast spot checks: blue against the provisional moon white is **2.39:1**, so it is not suitable for normal text there; blue against night black is **7.72:1**, and black text on blue is **8.13:1**. These pair calculations do not establish accessibility conformance for a page or control. This is a comparison sample, not palette approval or a decision to regenerate the logo.

### Founder-selected palette options and QUINT element studies

The Founder selected **Green / Cream / Vermilion as the primary option** and **Plum / Rice / Matcha as the secondary option**. The other colour studies remain concepts, not selected palettes. The selected option colours are:

| Priority | Deep colour | Light colour | Vivid accent | Source study |
|---|---|---|---|---|
| Primary | Cutting-mat green `#243518` | Cream `#F6E4CD` | Vermilion `#EB4418` | [[colour-founder-green-cream-vermilion.png|Colour study]] |
| Secondary | Deep plum `#3D1219` | Rice white `#F7E9D7` | Matcha green `#95CA41` | [[colour-founder-plum-rice-matcha.png|Colour study]] |

**Colour application guidance:** use the light and deep values as calm page, surface or text foundations as appropriate to the appearance; let the accent be the most vivid coloured focal point, applied sparingly for the most important action or highlight. The 60–30–10 proportion is a flexible composition guide, not a quota. Do not use the accent alone for small text on its listed light base: the preceding contrast spot checks show both combinations below 4.5:1. Black text on each accent fill was checked above, but other text shades, button boundaries, focus and all actual adjacent surfaces still need testing. Vermilion and matcha must not be confused with error or success: use distinct functional treatments plus clear labels and non-colour cues. These are usage directions and tested pairs, not final tokens, a complete functional palette, an accessibility standard or a conformance claim.

The Founder corrected the initial interpretation: **apply the colours to the QUINT element itself, not just to its background**. Using the Founder-supplied image from a free 2D-to-3D conversion as a visual reference alongside the previously approved [[quint-governance-presence-exploration.png|QUINT concept]], the following AI-generated images explore colour in the interwoven form on a neutral background. The Founder selected one comparison candidate for each:

- [[quint-element-primary-green-cream-vermilion.png|Primary — green, cream and vermilion element study]]
- [[quint-element-secondary-plum-rice-matcha.png|Secondary — plum, rice white and matcha element study]]

These are **illustrative 2D renders**, not editable 3D models, exact recolourings, production-ready logos or proof of mathematically exact Möbius geometry. AI generation, illumination and transparency can shift colours and change the reference's geometry; the named hex values above, not rendered pixels, are the selected palette references. Choosing a candidate for viewing does not itself approve a final logo, exact geometry, material, motion or typography. The possible shared visual language between company logo and QUINT presence remains open. Trademark, accessible use, actual component states and colour accuracy still need review. The existing [[Brand-Color-System-v2.0|colour-system source]] requires controlled reconciliation before any final company-wide replacement; this selection does not silently amend it or authorise implementation.

### Approved palette studies and dashboard preview concepts

The Founder directed that both selected palette studies and the two previewed dashboard concepts be organised in the new `Approved/` folder. The restored studies show the exact supplied swatches; the separately named dashboard images are AI-generated **visual reference concepts**, not the palette specifications or final screen designs. The Founder approved their organisation as preview references; fictional copy, accidental UI content and incorrect persona imagery are not thereby approved as product requirements. Folder location does not imply build, deployment, accessibility certification or screen-specific approval.

**Exact original colour studies:**

- [[colour-founder-green-cream-vermilion.png|Primary — green / cream / vermilion colour study]]
- [[colour-founder-plum-rice-matcha.png|Secondary — plum / rice / matcha colour study]]

**Separate dashboard concepts:**

- [[dashboard-concept-green-cream-vermilion.png|Primary — green / cream / vermilion dashboard preview]]
- [[dashboard-concept-plum-rice-matcha.png|Secondary — plum / rice / matcha dashboard preview]]

These stills explore hierarchy, spacing, restrained accent, soft depth and legibility in the spirit of the supplied guidance, adapted to Quintuple; they are not copies of Apple assets. They are **not interactive prototypes** and cannot demonstrate pointer feedback, spring behaviour, interruptibility, reduced-motion alternatives or performance. Such interaction principles need implementation and accessibility testing at a separately authorised design/prototyping phase.

Both are AI-generated visual impressions, not pixel-exact palette specifications or final screen layouts. They use different arrangements and therefore are not a controlled comparison of layout. The primary image contains garbled placeholder text and an incorrect brand spelling; the secondary includes fictional learner, course and schedule details and uses a QUINT-like graphic in the Lumi panel. These are generation artefacts, **not approved copy, persona representation, features, data, access or curriculum**. Lumi and QUINT remain distinct identities. The text, visual contrast, semantic status colours, responsive and accessible presentation all need actual design and testing. The original selected palette hex values and persona charters, not pixels or fictitious UI content, remain the reference.

## Typography — font specimens for Founder discussion

The Founder requested visual font recommendations for headings, reading, interface text and numbers, using a learning experience because it shows more text than a dashboard. **No fonts have been approved yet.** The three specimens below use the same illustrative English lesson, interface, numbers, primary palette and small secondary-palette dashboard detail, with the actual named font files rendered into the image. They are *type comparisons*, not approval of the screen, curriculum, data, access or implementation; no approved dashboard or colour-study file has been overwritten. The examples include a lighter illustrative reading surface beyond the selected three colour values; it is not a selected token. The approved primary and secondary colour swatches are also shown.

| Option | Headings | Reading | Interface and numbers | Consideration |
|---|---|---|---|---|
| [[typography-study-a-composed.png|A — Composed clarity]] | Inter | Source Serif 4 | Inter | A clear interface with a sturdy, editorial reading voice. A strong balanced starting point. |
| [[typography-study-b-editorial.png|B — Warm intelligence]] | Manrope | Newsreader | Manrope | Softer contemporary headings and a more literary reading texture; test Newsreader at small sizes and Manrope’s lack of a dedicated italic if an italic is needed. |
| [[typography-study-c-readable.png|C — Editorial utility]] | Source Serif 4 | Source Sans 3 | Source Sans 3 | More distinctive serif headings with straightforward sans-serif reading; assess whether the heading feels too traditional. |

**Working recommendation:** begin discussion with A for balance between a text-rich learning experience and a clear interface, with B as the warmer alternative and C as the sans-reading alternative. This is a recommendation, not a selection. Assess actual reading comfort with real lesson text, long and short headings, dense tables, small screens, text resizing, different scripts, low-bandwidth loading and users’ devices before deciding. Static English images do not prove readability or accessibility; the previously supplied Apple-inspired guidance is a flexible design reference, not a mandatory font or component system.

**Figures:** the downloaded Inter and Manrope font files advertise an OpenType `tnum` feature; a later real interface can test tabular numerals for aligned prices, dates, timers and tables while keeping proportional figures for prose. The checked Source Sans 3 default digit advances were equal in the downloaded font, but actual weights, shaping, scripts and browser rendering must be verified. These static specimens show sample figures, not a validated tabular-numeral implementation. Rupee examples are fictional typographic samples, not programme pricing.

**Licensing and language:** the downloaded [Inter](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/inter/OFL.txt), [Manrope](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/manrope/OFL.txt), [Newsreader](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/newsreader/OFL.txt), [Source Sans 3](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/sourcesans3/OFL.txt) and [Source Serif 4](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/sourceserif4/OFL.txt) files each include SIL Open Font License 1.1 terms, allowing commercial use and embedding subject to the licence; review the full notice and conditions before distribution, including reserved-name restrictions on modified fonts. The specimens are rendered images; no font files or application code are included in the vault.

The downloaded specimen files cover the English characters and rupee sign used here. A basic character-map check found neither the tested Tamil character `க` nor the Devanagari character `क` in any of these five files; do not assume they support Indian scripts. If those languages are later in scope, evaluate appropriate script-specific fonts such as [Noto Tamil](https://github.com/notofonts/tamil) and [Noto Devanagari](https://github.com/notofonts/devanagari), including shaping, fallback, mixed-script alignment and review by competent readers. These are candidates, not a decision to launch translations or change first-release language scope. Full glyph coverage, browser behaviour and font licensing of the eventual exact files remain to be checked.

**Reproducibility:** the rendered English specimens used the Google Fonts repository at commit `3be84ecb1cb6f259e6766badc72d86fcb28f5232`: `ofl/inter/Inter[opsz,wght].ttf`, `ofl/manrope/Manrope[wght].ttf`, `ofl/newsreader/Newsreader[opsz,wght].ttf`, `ofl/sourcesans3/SourceSans3[wght].ttf` and `ofl/sourceserif4/SourceSerif4[opsz,wght].ttf`. Source font and licence files were used locally to create the images and are not bundled as deliverables. Actual choice of hosting, self-hosting, subsetting and fallbacks remains open.

### Additional crisp sans-serif alternatives

The Founder asked for more unique, crisp options rather than relying on common serif treatments. These three candidates use **actual sans-serif font files**, the same illustrative learning text and composition, selected colour references, dashboard detail and numeric examples. They are typographic comparison studies, not a selection, product screen or evidence of implemented behaviour. The prior serif options remain available; this request is not a decision to prohibit serif elsewhere.

| Option | Headings | Reading, interface and numbers | Character / trade-off |
|---|---|---|---|
| [[typography-study-d-sans.png|D — Distinctive precision]] | Plus Jakarta Sans | IBM Plex Sans | Contemporary heading shapes with a structured, precise body; IBM Plex is also an established corporate typeface, so assess distinctiveness in Quintuple's own context. |
| [[typography-study-e-sans.png|E — Expressive clarity]] | Bricolage Grotesque | Atkinson Hyperlegible Next | More personality in headings and distinct letterforms for reading; test the expressiveness and low-vision readability with real learners rather than presuming accessibility. |
| [[typography-study-f-sans.png|F — Quiet modern]] | Outfit | Public Sans | Clean geometric headings and restrained reading text; the checked Outfit file lacks the rupee symbol, so any monetary heading needs an appropriate fallback. |

**Working recommendation:** E is the most distinctive of these sans-serif alternatives while providing a purpose-designed legibility-oriented body font; D is a crisp, more restrained alternative. This is a proposal, not approval. Test actual size, weights, tracking, user scaling, devices, reading passages and multi-script rendering before selecting. A static sample is not an accessibility or usability test.

**Sources and numbers:** the six downloaded Google Fonts files were sourced at repository commit `3be84ecb1cb6f259e6766badc72d86fcb28f5232`, with the following SIL OFL 1.1 notices: [Plus Jakarta Sans](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/plusjakartasans/OFL.txt), [IBM Plex Sans](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/ibmplexsans/OFL.txt), [Bricolage Grotesque](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/bricolagegrotesque/OFL.txt), [Atkinson Hyperlegible Next](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/atkinsonhyperlegiblenext/OFL.txt), [Outfit](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/outfit/OFL.txt) and [Public Sans](https://github.com/google/fonts/blob/3be84ecb1cb6f259e6766badc72d86fcb28f5232/ofl/publicsans/OFL.txt). OFL allows commercial use and embedding subject to its terms; review notices and reserved-name conditions before distributing font software. The downloaded Atkinson Hyperlegible Next and Public Sans files advertise OpenType `tnum`; in the downloaded IBM Plex Sans file default digit widths are equal. The image examples don't verify tabular shaping or real browser support. The checked five fonts other than Outfit include `₹`; the three reading/UI candidates used for the numeric example include it. Basic cmap inspection found neither Tamil `க` nor Devanagari `क` in any of the six sampled files. Separate script-appropriate fonts and shaping/reader validation remain open if those languages are later needed. The images contain rendered text only, not bundled font software.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Created company-wide identity work area and recorded Founder design inputs. | Discussion draft; no visual design or technology selected. |
| Discussion update | Recorded stage-one milestone, Founder’s 3D/persona exploration, candidate interaction principles and tool research in this same document. | Founder requested discussion; all personality, visual and technology recommendations remain open. |
| Concept exploration | Recorded abstract QUINT direction, text-only AI conversation for this release, a responsive persona element and the selected still for discussion. | At this stage the selection was a visual preference, not approval of a logo, palette, finished model, conversational voice, change to prepared lesson audio or development. |
| Concept approval | Founder approved the selected QUINT image as a design concept and requested brand-voice-led colour rather than a single plain colour, to be explored in the colour-palette discussion. | Concept approved; final logo, specific colours, 3D model, motion, implementation and release remain open. |
| Persona visual exploration | Generated one still-image sample each for Nex, Lumi, Orbi and Pris at the Founder’s request, linked in this document. | Draft concepts for review; no persona appearance, palette, 3D model, animation or product implementation approved. |
| Indian-based persona direction | Founder clarified the four images are references only; eventual persona designs should be Indian-based and can be developed during implementation. | Direction recorded; specific representation, design and implementation remain for review. Reinstated the prior QUINT concept-approval and colour-direction detail in the discussion section to match the existing approval record. |
| Persona charter baseline | Linked the four Founder-approved Academy persona charters and adjusted the discussion plan to build on their approved roles and behavioural boundaries. | Documentation clarification only; does not approve new personality traits, visual treatment, permissions or implementation. |
| Broader persona-led experience | Captured the Founder’s examples as brand-level illustrations and clarified that onboarding and other individual screens will be discussed in their own design phases. | Discussion input; no screen, charter amendment, access change, new agent or implementation approved. |
| Colour-pattern exploration | Applied the Founder’s accent principles to three light/dark palette candidates with status colours, use guidance and contrast spot checks. | Recommendations only; no colour, accessibility standard, existing-system amendment, screen or implementation approved. Typography remains a separate discussion. |
| Visual colour studies | Added three comparable straight-on light/dark visual studies at the Founder’s request, using the existing QUINT concept as an illustrative reference. | Review aids only; no palette, screen, typography, slogan or new QUINT asset approved. |
| Multi-colour accent direction | Recorded the Founder’s clarification, example colour relationships and palette-first sequence; added three comparable multi-colour studies. | Discussion candidates only. Moon-white hex needs confirmation; no palette chosen or logo regenerated. |
| Founder-supplied colour studies | Added side-by-side appearance studies for three exact Founder-supplied palettes and recorded accent-contrast and functional-colour considerations. | Candidates only; no palette, screen, typography or regenerated QUINT asset approved. |
| Night / Moon / Blue comparison | Added the Founder’s last requested blue-accent study in the same composition as the preceding three. | At that stage moon white remained provisional; no palette or regenerated QUINT asset had been approved. |
| Palette options and element colour studies | Recorded the Founder’s primary and secondary palette selections and correction that colour belongs on the QUINT form; added one selected AI-generated study for each option. | Palette priorities selected; remaining palettes are concepts. The generated images are review studies, not final logo, geometry, materials, 3D assets or implementation approval. |
| Refined dashboard colour concepts | Revised the primary and secondary palette PNGs in place into Founder-requested Apple-inspired dashboard visual concepts; preserved earlier studies in Git history and noted generated artefacts. | At that stage, static review aids; no final screen, typography, feature, interaction, accessibility conformance or implementation approved. |
| Restored colour studies and approved references | Restored the original exact-swatch PNGs, separated both dashboard concepts from the studies and placed all four references in `Approved/` at the Founder’s direction; recorded colour-use and Apple-inspired guidance. | Primary and secondary colour choices remain selected; dashboard previews are approved as visual references, not detailed screen, feature, technology, accessibility or build approval. |
| Typography specimens | Added three real-font visual comparisons in a consistent illustrative learning example, showing primary and secondary colour context, dashboard detail and numeric samples; recorded preliminary licence and script checks. | Discussion options only; no font, screen, new language, component, accessibility conformance or implementation approved. |
| Crisp sans-serif alternatives | Added three further real-font pairings and consistent learning specimens at the Founder’s request, with preliminary licence, glyph and numeral notes. | Discussion options only; no typography choice, screen, language or implementation approved. |
