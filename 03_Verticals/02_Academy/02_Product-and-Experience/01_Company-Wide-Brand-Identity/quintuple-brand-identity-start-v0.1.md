---
title: "Quintuple — Company-Wide Brand Identity Work Area"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# Company-wide visual identity — work area

This area will hold Founder-reviewed visual identity work for Quintuple and its products, with Academy as the first application. It is located under Academy for the current vault redesign, not because the identity applies to Academy alone. Start with the [[quintuple-company-vision-mission-and-values-v0.1|company foundation]], [[quintuple-brand-hierarchy-and-product-relationships-v0.1|brand hierarchy]] and the [[quintuple-origin-and-logo-concept-v0.1|Founder’s five-loop concept]].

The Founder has described a premium, rich experience with inspiration from Apple's clarity and craft, adapted to Quintuple's own identity. The [[academy-frontend-design-craft-discussion-guidance-v0.1|frontend craft research]] is a discussion input, not a fixed design system. The existing [[Brand-Color-System-v2.0|company colour-system source]] is historical/current-source evidence to review: its metadata and text have different review-status wording, and it is **not automatically the new palette**. A final replacement or amendment requires an explicit controlled decision.

**Not selected:** final logo or loop rendering, colours, fonts, brand lockups, dark/light modes, design tokens, screen layouts, accessibility standard, technology or implementation. After the foundation is reviewed, prepare recommendations and later **two or three separate sample UI layouts** for Founder choice. Originality, legibility, licensing, accessibility and trademark review remain relevant; no production claim or public asset follows from a sample.

The existing website is a later application of the new identity, after Academy development and production go-live as the Founder directed. No website changes are made here.

## Brand personality and experience — active discussion

The Founder considers brand scope and hierarchy complete as the first discussion stage and wants to discuss the brand personality and experience next. This milestone does not independently approve unresolved technical architecture, visual design, trademarks or development. Existing [[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|D-554]] names QUINT as the technology layer intended to power MindFleet and distinguishes it from the personas; the Founder subsequently described QUINT as a central governance layer. The detailed technical relationship still needs controlled reconciliation, without presuming a deployed system.

The Founder wants an AI-native experience centred on identifiable AI personas, not a conventional chatbot attached to an ordinary interface. They are exploring 3D characters and realistic conversation, with early models that can be improved rather than delaying progress for visual perfection. How to visualise QUINT and how to visualise each persona are separate choices. D-556 already records the AI-native direction and the 3D concept as exploratory: [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|pre-product experience direction]].

### Working recommendations — concept approval is recorded below

- **Personality:** capable, clear, thoughtful and accountable; warm without pretending to be human; calm and respectful without being passive. The identity should explain uncertainty and limitations and let the user direct, question and choose.
- **QUINT:** the Founder has approved the selected abstract design concept described below; the exact five-loop geometry, colours, animation and any final logo remain open. QUINT should not be confused with Nex or represented as an extra human approver. Any visual status must be backed by actual evidence; animation or a symbol does not prove a control has run.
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
- An AI-generated [[quint-governance-presence-exploration.png|QUINT presence concept]] was offered as two visual options and the Founder selected one for exploration. It is a **2D still**, not a 3D model or animated asset. It is not proven to contain five mathematically valid Möbius strips; the rendering and its colours are not a final logo, approved palette, trademark clearance, or approval of an implementation. Use it to discuss form, material and mood, not to claim that a governance control has been verified.
- Illustrative responsive placement, non-visual/text access, a still or reduced-motion alternative, and real state-driven communication remain to be designed and tested. Never use the visual alone to communicate permissions or falsely imply a completed check.

### Persona visual samples — Founder review

At the Founder’s request, four AI-generated visual samples explore one consistent human-like 3D-rendered family. They are **2D still images**, not rigged 3D models, animated characters or approved personas; likeness, perceived gender, clothing, colour and assignment to a role are illustrative, not decisions. These are intentionally realistic-looking, so an eventual interface must identify the personas as AI, not imply they are real people. The palette remains for separate review. Accessibility, image and likeness rights, technical feasibility and the non-visual experience remain open.

- [[persona-nex-concept.png|Nexor / Nex — coordination concept]]
- [[persona-lumi-concept.png|Lumitor / Lumi — learning concept]]
- [[persona-orbi-concept.png|Orbitor / Orbi — support concept]]
- [[persona-pris-concept.png|Prismor / Pris — ethics advisory concept]]

The samples can be discussed as an overall family and individually; the Founder can approve, reject or request revisions. None grants persona authority or changes existing scope, privacy, access, assessment or release rules.

### Founder discussion questions

1. What should the QUINT concept communicate most strongly: continuity and connection, or the five foundations as individually recognisable elements? Can one mark also be its animated presence?
2. Which persona and first-use scenario should we explore once QUINT's direction is clearer? Specific persona form, motion, colours and toolchain remain open.
3. Does the Founder intend any change to **prepared lesson audio**, or is only interactive conversational voice deferred? Existing lesson-audio scope remains unchanged unless separately revised.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Created company-wide identity work area and recorded Founder design inputs. | Discussion draft; no visual design or technology selected. |
| Discussion update | Recorded stage-one milestone, Founder’s 3D/persona exploration, candidate interaction principles and tool research in this same document. | Founder requested discussion; all personality, visual and technology recommendations remain open. |
| Concept exploration | Recorded abstract QUINT direction, text-only AI conversation for this release, a responsive persona element and the selected still for discussion. | At this stage the selection was a visual preference, not approval of a logo, palette, finished model, conversational voice, change to prepared lesson audio or development. |
| Concept approval | Founder approved the selected QUINT image as a design concept and requested brand-voice-led colour rather than a single plain colour, to be explored in the colour-palette discussion. | Concept approved; final logo, specific colours, 3D model, motion, implementation and release remain open. |
| Persona visual exploration | Generated one still-image sample each for Nex, Lumi, Orbi and Pris at the Founder’s request, linked in this document. | Draft concepts for review; no persona appearance, palette, 3D model, animation or product implementation approved. |
