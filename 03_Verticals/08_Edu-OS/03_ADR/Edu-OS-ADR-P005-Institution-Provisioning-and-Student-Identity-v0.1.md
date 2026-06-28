---
title: "Edu OS — ADR-P005 — Institution Provisioning & Student Identity"
type: vertical-adr
id: ADR-P005
status: locked
version: v0.1
last_updated: 2026-06-28
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG)"
locked_date: 2026-06-28
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod]
related:
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P004-B2C-Surface-Excision-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/03_ADR/Edu-OS-ADR-P005-Institution-Provisioning-and-Student-Identity-v0.1.md
tags: [edu-os, adr, provisioning, rostering, institution-admin, student-identity, definer-chokepoint, stage-3, frontend-enablement]
---

# Edu OS — ADR-P005 — Institution Provisioning & Student Identity

## 1. Status & Scope

Locked (v0.1, ratified 2026-06-28). Authored Stage-3, Phase-6 pre-build. Closes the institution-provisioning design gap that **ADR-P004 §8 (R37) deferred by name** ("the institution-provisioning/onboarding flow is deferred — too early; no flow built — flagged for a later window"). This is that window.

**In scope:** how an institution (the tenant) provisions identities for its members — students and staff — including the controlled write path, the authentication-identifier scheme for email-less students, and the conforming schema amendments. **Out of scope:** the rostering *UI* (a Phase-6 build task, R33 T-6.6), B2C self-onboarding (remains VOID per ADR-P004 D2/D6), and lesson/multimodal surfaces (R34/R35).

Naming note: "ADR-P004" in this document means the **Edu-OS** ADR-P004 (R37, B2C-Surface Excision), not the Academy-Platform ADR-P004 (Repo Topology), which is a reference-only absorbed-vertical artifact.

## 2. Context

ADR-P002 (D1) establishes the institution as the primary subject and the Data-Fiduciary boundary; the student exists only as a tenant-scoped membership, never as a B2C self-service identity. ADR-P004 excised the self-onboarding surface but explicitly deferred the *replacement* — the mechanism by which the institution rosters its members. SPEC-P003 §2 names the lifecycle (`rostered → enrolled → active → completed`) but specifies no rostering mechanism.

Execution (Stage-3 Phase-6 pre-build discovery) confirmed the gap in code:
- `provision_profile()` (platform 0025) is a **self-only** DEFINER seam — it re-imposes `p_user_id = current_user_id() AND p_tenant_id = current_tenant_id()`. An institution-admin cannot use it to provision another person.
- `memberships` (platform 0019) has **no client-facing write path** — only service-role backfill functions write it. No `has_role('institution-admin')`-gated membership-write exists.
- `auth.users` is created **only** via frontend `supabase.auth.signUp()` (self, email-confirmation-required). No admin-create, no pre-confirmed path, no roster route.
- `public.users.role` was dropped (platform 0023); the role moved to `memberships.role`, widened to the full D1 vocabulary (0021). The user-mirror is identity-only (`id`, `tenant_id`).
- Government-school students frequently have **no email address**; institutions identify every student by a unique roll number.

The institution-provisioning model is therefore **unbuilt and under-specified**. Per amendment discipline, the design is authored here before the build (R33 T-6.6) executes.

## 3. Decision — Institution Provisioning & Student Identity

### D1 — The institution provisions all member roles
The tenant (institution) is the provisioning authority for **every** sub-tenant identity: students, faculty, and the deferred staff roles (registrar, HOD, counsellor, guardian). Provisioning is performed by a principal holding `institution-admin` in that tenant. No member self-provisions; no member self-asserts a role (the role is set by the institution, per ADR-P002 D1).

### D2 — Provisioning flows through a controlled, admin-scoped DEFINER chokepoint
The rostering write is mediated by a **single SECURITY DEFINER function** (working name `provision_membership()`), mirroring the chokepoint pattern of `append_audit_log` (0013) and `provision_profile` (0025) — a FUNCTION EXECUTE grant, **not** a data-table grant, so the minimal-privilege posture is preserved and the service-role footprint is not expanded.

**The predicate is admin-scoped, never absent.** This is the load-bearing governance ruling of this ADR. The function re-imposes, internally:
```
has_role('institution-admin', NULL)  -- caller is an institution-admin in this tenant (tenant-wide membership)
AND p_tenant_id = current_tenant_id()  -- caller may provision ONLY within their own tenant
```
and RAISES `42501` otherwise. The helpers read the **caller's** session claims (`current_tenant_id()`, `has_role()` resolving against the caller's memberships), not the definer's — so the guard binds the caller to provisioning only within their own institution. **This function is a backdoor without these guards** (identical to the warning in 0025); with them it is a faithful DEFINER mediation of an institution-admin-rosters-within-tenant policy.

**Explicitly rejected design:** an "admin variant that drops the self-check." Removing the predicate without substituting the admin predicate would let any authenticated caller provision any identity — the precise backdoor this ADR exists to prevent. The requirement is *substitution* of the predicate, not its *removal*.

**Adversarial proof obligation (binding on T-6.6):** the seam is not accepted until proven that (a) a non-admin caller is refused, and (b) an institution-admin calling for a *different* tenant is refused. A deliberately-wrong cross-principal call must be refused **by the database**.

### D3 — The rostering transaction is atomic
A single member-provisioning operation performs, all-or-nothing:
1. `auth.users` creation via the Supabase Admin API (`auth.admin.createUser`), **email-confirmed at creation** (pre-confirmed — see D5);
2. `public.users` mirror row (`id ← auth user id`, `tenant_id`) — note: `public.users` has no `role` column (dropped by platform 0023); the role is written solely into the `memberships` row (step 3);
3. `memberships` row (`tenant_id`, `user_id`, `role`, `org_unit_id`, `status='active'`) — the role may be any value in the D1 set;
4. thin `profile` (`first_name`, `last_name`) via the provisioning seam;
5. for students, optionally the `enrollments` row (status per SPEC-P003 lifecycle).

Partial application is forbidden — a failure at any step rolls back the whole. (Implementation note for T-6.6: steps 2–5 are DB-side within one transaction through the DEFINER seam; step 1 is an Admin-API call sequenced and reconciled by the api route — the route is responsible for compensating step 1 if the DB transaction fails.)

### D4 — The Supabase Admin-API privilege is explicitly sanctioned
`auth.admin.createUser` requires the Supabase **service-role key** — a privilege escalation surface. Consistent with the documented-rationale discipline applied to every service-role grant (0014/0016), this ADR **explicitly sanctions** the api's use of the Admin API **solely** for institution-admin-initiated member provisioning, gated behind the D2 predicate at the api-route authorization layer (the route asserts the caller holds `institution-admin` before invoking the Admin API). The Admin-API key is server-held, never reaches any client, and is used for no other operation. This is a minimal, documented, single-purpose escalation — visible to DD by design.

### D5 — Student identity: roll-number-as-email
Students are identified and authenticated by a **roll-number-derived email-format identifier**, namespaced by school:
```
{rollnumber}@{school-namespace}
```
e.g.  `7B23@abcschool.eduos`   (class-section-studentID @ school)

Rulings on the scheme:
- **Name-out.** The identifier carries the *institutional* roll number, **not** the student's given name. The roll number is an institutional identifier; the name is personal data. Excluding the name minimises the PII surface in the credential, which propagates into JWTs, logs, and audit records (DPDP data-minimization).
- **School-namespaced.** The school namespace partitions the identifier space (two schools may both have a "7B23"), mirrors the tenant boundary, and leaves room for future per-school real domains.
- **Pre-confirmed, no inbox required.** Accounts are created email-confirmed (D3 step 1); no confirmation message is sent; the namespace domain needs no MX record or live mailbox. The identifier is a credential, not a mailbox.
- **Staff** (faculty/admin) with real email addresses may be provisioned with their real email; the roll-number scheme is the student-persona default for the email-less case.

**Demo / production split (recorded carry).** The roll-number-as-email scheme is **demo-appropriate as specified** (synthetic students, no real PII). For **production with real student PII (Tier-A)**, identifier minimisation is to be revisited — an opaque-identifier form (roll-number → UUID-backed credential, mapping held in the RLS-governed users/memberships layer) may be required so no institutional identifier propagates into auth-layer logs. This mirrors the demo-substrate ↔ India-production split engineered elsewhere; it is flagged here, deferred to production-hardening, not resolved in this ADR.

### D6 — GAP-6 reconciliation
GAP-6 (R33 Open-Gaps Ledger) tracks the ungoverned `enrollments` INSERT (no DEFINER seam). The provisioning chokepoint (D2/D3 step 5) governs the enrollment-provisioning write through the same admin-scoped DEFINER path. On T-6.6 completion, GAP-6's institution-provisioning limb is closed; any residual self-service enrollment path (if retained) remains separately tracked.

## 4. Conforming Amendments (the cascade)

| # | Artifact | Amendment | Type |
|---|----------|-----------|------|
| C1 | `public.users.role` + `memberships.role` | Verified closed — no action. `public.users.role` was dropped (platform 0023); the role-bearing CHECK lives on `memberships.role` and was already widened to the full ADR-P002 D1 vocabulary (`student`, `faculty`, `institution-admin`, `registrar`, `HOD`, `counsellor`, `guardian` + transitional legacy) by platform 0021. The mirror expresses identity (`id`, `tenant_id`); the membership expresses role. Recorded as a checked-and-satisfied precondition, not a build task. | None (closed) |
| C2 | `provision_membership()` DEFINER fn | New chokepoint per D2/D3 — admin-scoped predicate, atomic member write, EXECUTE to `authenticated`. | Schema (T-6.6) |
| C3 | api route `POST /v1/admin/roster` (or `/v1/admin/members`) | The institution-admin rostering endpoint; asserts `institution-admin` at the authorization layer; orchestrates Admin-API createUser (D4) + the DEFINER transaction. | api (T-6.6) |
| C4 | `/v1/profile` (or new `/v1/me`) | Return the caller's `roles[]` + `tenant_id` (+ tenants[] if multi-tenant) from `my_tenants()`/memberships — the keystone for frontend per-role branching. | api (T-6.8) |
| C5 | SPEC-P003 §2 | The `rostered` state's mechanism is now specified by this ADR; SPEC-P003's lifecycle gains a back-reference to ADR-P005 for the rostering transaction. (Reference-only; no SPEC-P003 content re-authored here.) | Cross-ref |
| C6 | Contract Registry (R24) | The new `/v1/admin/roster` + the extended `/v1/profile` shapes register in R24 at contract-freeze. | Contract (T-6.2) |

## 5. Consequences

**Positive.** The institution-primary model (ADR-P002) becomes operable — an institution can stand up its full membership graph through one governed, audited, admin-scoped surface. The rostering chokepoint extends the "database makes it impossible" posture to the provisioning surface (cross-tenant provisioning refused by the DB). GAP-6 closes. Email-less students (the government-school reality) can authenticate. The Admin-API escalation is minimal, documented, and DD-visible.

**Cost / risk.** Institution provisioning is **net-new backend** — not frontend wiring (the Stage-3 finding that the "complete" backend was complete for the student-self surface, not the institution-provisioning surface). The Admin-API key is a new server-held secret with a real escalation surface — mitigated by D4's single-purpose, route-gated, never-client-exposed discipline. The roll-number-as-email scheme carries a production-PII revisit (D5) — flagged, deferred.

**Binding constraint on T-6.6.** The `provision_membership()` seam does not close until the D2 adversarial proof (non-admin refused; cross-tenant refused) passes on both substrates, in the same manner the 0025/0013 seams were proven forge-proof.

**Conforming amendment C1 is closed (precondition satisfied).** The `public.users.role` CHECK was already dropped by platform 0023; `memberships.role` was already widened to the full D1 vocabulary by platform 0021. No work remains.

## 6. Alternatives Considered

- **Custom (non-Supabase) roll-number auth provider** — rejected: weeks of work, re-opens the auth layer, re-introduces a custom-credential governance-review surface; disproportionate to the email-less requirement, which the synthetic-email scheme (D5) meets without architecture change.
- **Phone+OTP student auth** — rejected for the student persona: 12-year-olds typically lack a personal phone; routing through a guardian's phone collides with the guardianship model and DPDP minor-consent.
- **"Admin variant of `provision_profile` that drops the self-check"** — rejected as a governance backdoor (D2); the correct form substitutes an admin predicate, never removes the predicate.
- **Opaque-UUID identifier for the demo** — deferred, not rejected: more PII-defensible but adds a login-time lookup step; the readable name-out form is sufficient for synthetic-demo data, with the opaque form flagged for production (D5).

## 7. Cross-Reference

Consumes: ADR-P002 (institution-as-subject, role model), ADR-P004/R37 (B2C excision — the deferral this closes), ADR-P001 (data-fiduciary), SPEC-P003 (lifecycle states). Feeds: R33 T-6.6 (rostering build), T-6.8 (profile role-exposure), T-6.2 (contract-freeze), R24 (contract registry). Resolves: ADR-P004 §8 deferral; R33 GAP-6 (institution-provisioning limb).

## 8. Open Questions

- **OQ-1 (production identifier minimisation).** The opaque-identifier form for real-PII production (D5) — exact scheme deferred to production-hardening.
- **OQ-2 (org_unit at roster time).** Whether rostering binds a member to an `org_unit` (class/section) at provisioning or in a separate step — a T-6.6 implementation grain; default is optional `org_unit_id` at provisioning (the memberships shape already supports null).
- **OQ-3 (bulk roster).** CSV/bulk rostering vs one-at-a-time — a T-6.6 UI/throughput grain, not a governance question; the DEFINER seam is per-member regardless.

## 9. Amendment Protocol

This ADR is amended, not rewritten, on change. Status draft → living (on review) → locked (on ratification). The D2 admin-scoped-predicate ruling and the D1 institution-as-provisioner ruling are load-bearing; changes to either require founder ratification (vision/governance implication). D5 scheme refinements (production identifier) land as amendments under OQ-1.

## 10. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-28 | Initial draft. Closes the ADR-P004 §8 institution-provisioning deferral. Specifies: institution-as-provisioner of all roles (D1); admin-scoped DEFINER chokepoint with substitute-predicate ruling, working name `provision_membership()` (D2); atomic rostering transaction (D3); explicit Admin-API privilege sanction (D4); roll-number-as-email student identity, name-out, pre-confirmed, with demo/production split (D5); GAP-6 reconciliation (D6). Conforming cascade C1 (closed — precondition verified by platform 0021/0023) through C6. Authored Stage-3 Phase-6 pre-build per amendment discipline. **Promoted draft→locked 2026-06-28** (founder ratification, S-35; content frozen, freeze-in-place per Authoring-Protocol §8 — no version bump, no rename; build dependency 'R38 locked' now satisfied). | Founder (AG) — with Chief Product Architect |
