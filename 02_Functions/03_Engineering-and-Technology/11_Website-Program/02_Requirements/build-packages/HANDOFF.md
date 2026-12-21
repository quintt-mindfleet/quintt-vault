# Handoff rules — how a package reaches Arena 2

**Arena 2 cannot read this vault and cannot pull from it.**

| | this account | Arena 2 |
|---|---|---|
| repo | `quintt-mindfleet/quintt-vault` (private, internal) | `quintt-ai/quintt` (**private** — corrected by Founder 2026-12-21; this row previously said "public site code", which was wrong and caused a false alarm about the brochure PDFs) |
| sees | `02_Requirements/`, `build-packages/`, `DESIGN.md` | only its own repo |
| does not see | — | this vault, `wireframes/`, the Drive folder |

`wireframes/*.html` lives under a `*.html` ignore rule in `.gitignore`, so **no study, plate or lab is ever pullable by anyone.** They exist as previews only, served from the viewer on port 8080, and are meant to be *looked at*, not fetched.

## Therefore

1. **Every build package embeds `DESIGN.md` verbatim**, in the message that carries the work order. Never write "pull DESIGN.md first" — Arena 2 has nowhere to pull it from.
2. **Never cite a wireframe as a deliverable.** Cite it as a reference the Founder looked at, and inline the values that matter (CSS blocks, measurements, markup patterns) in the package text.
3. When `DESIGN.md` changes, the **next package carries the changed sections in full**, not a diff, unless the diff is stated as a copy-paste patch with before/after blocks.
4. If a package must be wrong about something, be wrong in the text the Founder can copy — not in a file only this account can open.

## Standing instruction sent to Arena 2 (2026-12-16)

> `DESIGN.md` is not distributed by git. It arrives inside the build package. Commit the text you are given at repo root, and treat it as normative from then on.

## Copy rule — the register wins over every plate

A plate is a layout study. Its words are **illustrative placeholders**, not copy. If a plate
contains a sentence the register does not have, the register wins and the plate is wrong.

- Never accept a title, number or denominator that came from a plate but is absent from
  `website-content-and-claim-register-v1.0.md` or the approved narrative.
- Never introduce a second denominator for the same fact. `two of six institutional
  functions` is approved (H-8, C16). `two of four products` is not, and creates a claim
  conflict an auditor would find in thirty seconds.
- When a package needs a title the register does not have, the answer is **no title**, not
  a new string. Hierarchy comes from the label that already exists.
- Arena 2 must ask this question every time, and did. That is the correct behaviour: stop
  and ask rather than invent.
