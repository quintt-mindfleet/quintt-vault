---
title: "Academy Tech PMO — QUINT / logo 3D mark brief (T10 and T11 part 1)"
type: vertical-kb
status: active
version: v0.1
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, 3d, quint, logo, brief, arena-2]
---

# QUINT / logo 3D mark brief (v0.1)

Date: 2026-12-03. Owner: Arena 1. Replaces the T10 inspection of the raw OBJ. Implementing agent: Arena 2 (Platform).

## 1. Founder decisions (2026-12-03, all approved)

| # | Decision |
|---|---|
| D-A | One 3D asset serves as both the logo and QUINT. |
| D-B | Approved install: `three` at exact version `0.187.0` (MIT, no runtime dependencies), in the Platform frontend only. No other 3D or motion package is approved. |
| D-C | Arena 2 designs the geometry in code, from parametric curves. The raw OBJ is not used and is not sent to the repository. |
| D-D | The Founder reviews rendered images before any use. Approval of the render is not approval of the mark for public use. |
| D-E | Founder-supplied reference screenshots of the old OBJ, as PNG, go to the Google Drive folder used for V-01. Arena 1 retrieves them and records their checksums in the vault. Arena 2 uses them as visual reference only. |
| D-F | Web budget for the GLB asset: 1 MB or less (proposed by Arena 1, approved). |

Not approved by this brief: any persona 3D model, any animation library, React Three Fiber, `@react-three/drei`, a React upgrade, SSR, or any public use of the mark.

## 2. Status of the mark

- No approved final logo file exists. The concept is the Founder's five-loop, Möbius-inspired design, summarised in `01_Vision-and-Scope/01_Quintuple-Company-Foundation/quintuple-origin-and-logo-concept-v0.1.md`.
- The 3D render is the first definition of the mark for development. Before any public use, a trademark, legibility, reproducibility and distinctiveness review is required (the origin note, section on review). That review is outside this brief.
- Persona 3D masters (four personas) remain open. Their order and E1 acceptance are not decided (plan, Founder decision 3).

## 3. Scope for Arena 2

Repository: `quint-academy-platform`, branch `arena/4250bc0b-quint-academy-platform`, base `226af76` (Mac-verified at M1). Platform commits stay on this branch until the Gate 1 merge.

Work items, in order:

1. **Install.** Add `three@0.187.0` exact (no caret, no tilde) to the frontend package only. Run `pnpm install` with that single addition. Report the lockfile diff statistics. Confirm the licence is MIT and that `three` has no runtime dependencies. Do not add `@types/three` unless the Founder approves it separately; if TypeScript needs types, report the need and stop.
2. **Geometry module.** Create a small module in the existing frontend source tree (report the exact path; do not invent a new top-level folder). It generates the mark from parametric equations:
   - five interwoven Möbius-inspired loops, one per foundation of the concept;
   - deterministic output: identical parameters always give identical vertex data; no randomness;
   - a documented segment count and a vertex/triangle count within a stated bound;
   - no imports of any package other than `three`.
3. **Web asset.** Produce a GLB, 1 MB or less. Report the method and the exact file size. If the GLB is committed, it must be reproducible from the module. If it can't be made reproducible without a new package, stop and report.
4. **Static fallback.** Produce one still image of the same geometry, PNG, for the reduced-motion and low-performance paths. Do not add a headless-browser package to make it; if one seems necessary, stop and report.
5. **Rendering component.** A small React component that owns a `<canvas>` created inside `useEffect`, disposes geometry, materials and renderer on unmount, and falls back to the still image when WebGL is unavailable.
6. **Motion.** A slow rotation is allowed only when `prefers-reduced-motion` is not set. When it is set, the mark is static. No animation library.
7. **Accessibility.** The mark has an accessible name (for example, "QUINT") when it is informational. A decorative use is marked `aria-hidden`. The canvas does not carry the only copy of any information.
8. **Review renders.** Save two or three PNG renders (front, three-quarter, small size) under `docs/evidence/quint-mark-3d/` for the Founder's review. Keep them small.
9. **Tests (Vitest, existing setup).**
   - deterministic geometry: two runs produce identical data;
   - vertex and triangle counts within the bound;
   - GLB size 1 MB or less, if committed;
   - reduced-motion path renders the still, with no animation loop started;
   - WebGL-unavailable path renders the still;
   - an import check allowing only `three` as the new third-party dependency;
   - unmount disposes the renderer (use a mock; no real GPU required).

## 4. Out of scope (must not be done)

- React Three Fiber, `@react-three/drei`, any React version change, SSR, any motion or animation library.
- Any persona model, rig, or animation.
- Any use of the raw OBJ, its screenshots from Drive beyond visual reference, or any file from the Mac.
- Any change to API, auth, database, migrations, infrastructure, `main`, or deployment.
- Any change to `quint-academy-infra`.
- Any secret value in chat, the repository, or a report.

## 5. Acceptance

Arena 1 accepts T11 part 1 when Arena 2's report contains:

- commit hash(es) and changed-file list;
- `pnpm install` output for the single `three` addition, and the lockfile diff statistics;
- the geometry module path, the vertex and triangle counts, and the GLB size and method;
- the still image path and the review render paths;
- the Vitest file and test counts, and the typecheck exit code;
- confirmation that no package other than `three` was added, and that the OBJ was not used or committed;
- any deviation from this brief, stated.

The Founder then reviews the renders. Acceptance of the technical build does not approve the mark.

## 6. Mac dependency

None. T10 and T11 part 1 do not need the Mac. M3 (OBJ inspection) and M4 (T11 masters on the Mac) are closed as superseded by this brief.

## 7. Change record

| Revision | Change |
|---|---|
| v0.1 (2026-12-03) | Created from Founder decisions D-A to D-F. T10 changed from OBJ inspection to this written brief. M3 and M4 closed. |
