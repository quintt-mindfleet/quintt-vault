# AP-S10 — Session Recap (Close)

**Session ID:** AP-S10 · Date: 2026-08-16 → 2026-08-17 · Role: Engineering/ctopod

---

## HEADLINE FINDING — read this first

**All 25 seeded lessons contain raw trainer-facilitation-guide markdown as student-facing content, not extracted student narrative.** Confirmed via direct DB inspection and seeding-script audit:

- `scripts/seed-ws-t1-s02.ts:74` — `const content = fs.readFileSync(contentPath, 'utf-8')` piped directly into `INSERT INTO lessons.content` with **zero extraction or transformation**.
- Verified on `lessons.id = 5b887861-...` (WS-T1-S01): 19,990 bytes of trainer prep notes, session objectives written in second-person-to-trainer voice, block-by-block timing tables, "Trainer says:" scripts — all rendered directly to the student.
- Content-length range across all 25 lessons: 10KB–48KB, ~700KB total, same pattern confirmed at both ends of the range (WS-T1-S10 at 10.8KB, WS-T2-S14 at 48.4KB).
- This was masked earlier in the session by the ContentSegment component having **no markdown renderer at all** (raw `#`/`**`/`|` symbols on screen) — once that was fixed tonight, the underlying content-selection problem became visible.
- **Secondary effect:** the pacing engine's word-count/reading-time estimate is computed against this same inflated, non-student content — soft-minimum engagement thresholds are wrong for every lesson until this is fixed.

**This is not fixable by mechanical extraction alone.** Trainer narration and genuine student-facing teaching content are interleaved per-guide in ways that vary guide to guide; separating them correctly requires real editorial judgment, not a strip-the-metadata script. Deliberately NOT attempted tonight — flagged as the top-priority item for the next content-focused session, not rushed at the tail of a long one.

---

## What was accomplished, in order

### Part 1 — Production verification & migration integrity
- Resolved a stale/incorrect AP-S9 recap presented at session open (claimed Tier 2 seeding blocked; vault ground truth showed all 25 sessions already closed) — vault confirmed authoritative via direct git log.
- Found and fixed: migration `0036_lessons_frontmatter.sql` was applied via raw SQL in DEV, never registered in `supabase_migrations.schema_migrations` in either DEV or PROD. Repaired DEV tracking (`supabase migration repair`), applied cleanly to PROD (`supabase db push`) — additive nullable column, zero data risk (PROD `lessons` was empty at the time).
- Exported DEV's 25-lesson curriculum (2 modules + 25 lessons) as a reviewed SQL migration (`0037_production_curriculum_seed.sql`), following byte-range extraction (not content-pattern grep, which corrupted multi-line INSERTs on a first attempt) to avoid `pg_dump`'s `\restrict`/`\unrestrict` meta-commands breaking `supabase db push`. Applied cleanly. **Production curriculum-empty blocker — standing since AP-S7 — closed.**

### Part 2 — Tutor governance UI + citation chain
- Built full `/tutor` live wiring: real session management, `POST /v1/tutor/relay` integration, citation/abstention rendering using already-built governance components (`CitationChip`, `AbstentionBlock`, `GovernanceMicroline`).
- Found and fixed a real backend gap: `chapter_id` was never threaded through the retrieval pipeline (dropped at the SQL query level in both `vector.service.ts` and `keyword.service.ts`, despite the `chunks` table having the column) — fixed across 7 files (both retrieval services, dedupe, RRF fusion, controller, grounding service, `Citation` contract type).
- Found and fixed a JWT signing/verification mismatch: `academy-api` was using an ephemeral, regenerating-on-restart RSA keypair; `academy-tutor` expected a static `G1_JWT_PUBLIC_KEY`. Neither had ever successfully talked to the other in this environment. Fixed via a shared static DEV keypair in both `.env` files.
- Found and fixed an audit-write FK violation (23503) — `generate-token.ts`'s synthetic mock `sub` had no corresponding row anywhere; fixed by minting tokens against a real GoTrue user.
- **Real end-to-end tutor turn proven working**: substantive question → real `decision: "answer"` with populated citations; out-of-scope question → correct `decision: "abstain"`, `abstention_reason_code: "scope_out"`.

### Part 3 — Tutor RAG index (blocked, not closed)
- Discovered `chunks` table was **completely empty** for the launch tenant (only throwaway seed-tenant rows existed) — the tutor has never had real content to ground answers in for this tenant, independent of everything else fixed tonight.
- Ran the real canon ingest pipeline (`pipeline/parser.ts` + `pipeline/upsert.ts`) against the vault's Layer A/B/C canon — 1151 chunks, real Nomic embeddings, built into a verified shadow table (`chunks_shadow_ap_s10`) via the documented blue-green `ingest/swap.sh` procedure.
- **Swap to live is NOT complete.** `swap.sh`'s Founder-confirmation prompt (`read -r -p`) could not receive piped/redirected stdin in this session's execution harness — confirmed via isolated repro that piped `read` works in general, but fails specifically after this script's earlier large-stdout MANIFEST dump. Root cause not fully diagnosed; live `chunks` remains empty, shadow table (1151 rows, fully verified) sits ready for promotion. **Requires a genuine interactive terminal session to complete** — flagged for next session, not a code problem.

### Part 4 — Payment enforcement (the other major finding tonight)
- **Confirmed and closed a real, serious pre-launch gap:** `GET /v1/lessons/:id` had no payment/enrollment check at all — any authenticated tenant member could read full lesson content regardless of payment status. Added `EnrollmentRepository.hasActiveEnrollment()` + a `402 PAYMENT_REQUIRED` gate on the lesson route. Verified via direct curl with a `pending_payment` token (confirmed 402) and via browser (confirmed graceful "Payment required → Go to Billing" UI state, replacing a misleading generic "couldn't reach the platform" error).
- Rebuilt `Billing` page from scratch: previously rendered **three fully fabricated purchase rows** (fake dates, fake amounts) — a real governance/honesty violation matching the same discipline documented everywhere else in this project. Replaced with a new `GET /v1/enrollments` list endpoint (didn't exist before) and real data, with a working "Complete payment" link back into the actual payment screen for any `pending_payment` enrollment — closing a dead-end where a student who didn't finish checkout had no way back to it once on `/dashboard`.
- Wired real Razorpay Checkout into `/payment/$enrollmentId` (was previously a hardcoded "online payments are not available yet" placeholder, despite the backend payment loop having been fully proven end-to-end via API in AP-S9). Added `createPaymentOrder`/`verifyPayment` to the API client, real Checkout modal invocation, signature verification, honest error states (including a note that a dropped verify call after a real charge is backstopped by the existing webhook, not silently lost).
- **Full browser verification of the Razorpay Checkout SDK itself is NOT complete** — Razorpay's dashboard shows the test key's approved domain as `quintt.co.in` only; no self-serve way to add `localhost`. Parked for post-deployment verification per Founder decision — backend proven independently via API tonight and in AP-S9; only the browser-SDK handshake on an approved domain is unverified.
- Corrected pricing end-to-end: retired the stale three-tier Foundations/Practitioner/Builder structure (mismatched prices, wrong hierarchy — Builder was cheaper than Foundations, a real bug) in favor of a single "AI Governance Programme" offer, ₹2,500 intro price (real value ₹10,000, struck through), covering both Tier 1 and Tier 2. No GST charged — Founder/auditor-confirmed acceptable pending GST registration completion, low initial enrollment volume (5–10 students). Internal `program` DB value deliberately left as `'foundations'` (unchanged) since it's a real branching key in `CertificateRepository`/`CertificateService`/`certificates.ts` — renaming was assessed as unnecessary risk for a display-only change.
- Fixed the root route (`/`): previously an unconditional, unguarded redirect to `/dashboard` for any visitor — explicitly flagged in its own code comment as a temporary AP-S6 scaffold, never fixed. Now correctly checks `hasSession` via the existing `__root.tsx` context and routes to `/auth` or `/dashboard` accordingly.

### Part 5 — Content/UX pass (walkthrough-driven)
- Ran a full manual student walkthrough (signup → onboarding → pricing → payment → dashboard → lessons) for the first time this project — surfaced most of Part 4's findings, plus:
- Dashboard and module-list screens were showing raw internal jargon module descriptions ("Seeded by the AP-S9-P12 single-session pilot") instead of any public-facing copy — updated `modules.description` for both Tier 1 and Tier 2 with real public copy, grounded in the approved `MindFleet-Academy-Narrative-Doctrine-v1.0.md` (not invented ad hoc), cross-referenced against a legacy MAP website draft the Founder supplied — legacy per-session hooks were found to describe a **different, earlier curriculum structure** (mismatched session counts/topics vs. the real seeded 25 lessons) and deliberately NOT used at the session level, only at the safe tier-level (hours/session-count/outcomes, which match regardless of internal structure).
- Fixed three separate screens that read `modules.description`/`ModuleRow.description` but never rendered it (Dashboard cards, module-overview page, course/module list page) — all three now show real content from the single DB update, no content duplicated three times.
- Added a programme-level hero (name + one-line description) to the Dashboard, previously entirely absent.
- Fixed a hardcoded "Ananya" fake username and hardcoded "student" role label in `AppShell` — real profile-name fetch already existed and worked correctly (likely a stale-bundle display issue at first sighting); role label now correctly reflects `isFaculty`.
- Fixed `ContentSegment.tsx` rendering raw markdown syntax directly to students (no parser at all) — added `react-markdown` + a scoped `.prose-content` typography stylesheet using existing design tokens (deliberately not `@tailwindcss/typography`, to avoid fighting the existing token system). This fix is what made the headline finding (raw trainer-guide content) visible/legible rather than being additionally obscured by broken markdown symbols.

---

## Standing items carried forward, unchanged or newly added

| Item | Status |
|---|---|
| **Lesson content is raw trainer-facilitation material across all 25 lessons, not student-facing narrative** | **NEW — top priority for next session** |
| Tutor RAG index — shadow built (1151 chunks verified), swap blocked on interactive-terminal limitation | Carried forward |
| Tier 1 assessment — real content exists in vault (`WS-T1-S10_Integration-Assessment.md`) but authored for in-person/proctored delivery (printed papers, phone collection, human marking) — not online-appropriate; needs redesign, not seeding | Carried forward, deferred by Founder decision |
| Certificate issuance — confirmed inert prior session, not touched tonight | Carried forward |
| AG-Persona-Prompt-v2.md canon PROPOSAL — overdue since AP-S9-P11 | Carried forward, still not drafted |
| `V3.2.1-Delivery:178` reconciliation | Carried forward, still open |
| Full clean end-to-end runtime walkthrough with a genuinely fresh test account | Not completed — every fix tonight was spot-verified individually, not chained in one continuous fresh-account run |
| Corporate site (`quintt.co.in`) — no MindFleet Academy page/nav entry | Unchanged, not touched tonight |

## Closed this session

- Production curriculum-empty blocker (standing since AP-S7)
- Migration tracking gap (0036/0037, both environments)
- Razorpay — confirmed already closed prior session (Founder correction; initial re-scrutiny tonight was unwarranted friction, noted for process)
- Lesson-content payment gate (402) — was completely open before tonight
- Billing page fabricated-data violation
- Root-route unconditional redirect (no auth guard)
- Pricing tier structure (wrong hierarchy, wrong story — now single accurate offer)
- ContentSegment raw-markdown rendering (masked the headline finding until fixed)
- Three screens silently not rendering already-available module descriptions
- Hardcoded fake username/role label

## Founder decisions this session, for the record

- Locked launch scope to 8 items early in session; Faculty/Utility screens explicitly deprioritized.
- Confirmed GST-free pricing acceptable pending registration, per auditor guidance.
- Confirmed single combined ₹2,500 intro offer (Tier 1 + Tier 2 together, real value ₹10,000).
- Named the unified programme "AI Governance Programme."
- Deferred Tier 1 assessment redesign to post-launch.
- Approved manual DB flip of one test enrollment to `active` for verification purposes only (not a payment-flow bypass; local DEV data only).

---

**Vault state at session close:** pending commit — this file plus register/tracker cross-post to follow.
