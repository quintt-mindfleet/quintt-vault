# Arena 2 dispatch: T14 (B2C direct AG/FDE discovery, free preview, entitlement path)

Date: 2026-12-05. Issued by Arena 1 (CTO). Founder relays this text verbatim; Arena 2 cannot read the vault.

## Repository and base
- Repo: `quintt-ai/quint-academy-platform` (private). Branch: `arena/4250bc0b-quint-academy-platform`.
- Base: remote tip, expected `22b9cef4118f577f669ee847aaf578cbcf0f4a29`. Sync first. Commit on top; push as fast-forward only. Never force-push.

## Task (plan row T14)
Direct AG/FDE discovery, free-preview and entitlement-dependent learning path.
Dependencies: T07 (accepted), T12 (accepted), T13 (publish and read done on the Mac; Arena 2 must report the protected-file object-access check; see below).

Acceptance, as written in the plan:
- The first two AG/FDE lessons preview only after verification.
- FDE beyond preview requires verified full AG completion and an applicable entitlement.

## Scope
- Discovery of AG and FDE lessons from the published, approved content only, read through the authorised read service.
- Preview rule: the first two AG/FDE lessons, only for a verified account.
- Gating rule: FDE beyond preview only after verified full AG completion and an applicable entitlement.
- Learner-facing wording stays within the published text. No content edit.

## Not in scope
- No publish, unpublish or seed change. No database write to `academy_test` outside the test suite.
- No migration unless you stop first and report the need; wait for approval.
- No deployment, no AWS, no Mac command, no new frontend or 3D library, no design change.
- No change to the learner API publishing path. The learner API never publishes.

## Tests
- Positive: verified account sees the first two AG/FDE previews.
- Denials: unverified account cannot open a preview; FDE beyond preview is refused without verified full AG completion; refused without an applicable entitlement; a refused request returns a truthful, non-leaking error.
- Run the Platform fixture tests and typecheck with Node 26.14.0.

## Report (in text, not a link)
1. Commit SHA, `git show --stat` for it, and `git ls-remote origin refs/heads/arena/4250bc0b-quint-academy-platform`.
2. Test counts (fixture and typecheck) and what each denial test covers.
3. T13 object-access check: state whether the protected-file object-access check was run and its result. If it was not run, say so; Arena 1 will not close T13 without it.
4. Any migration need, stated and stopped.
5. Batches of up to 20 rows if a list is needed.

## Arena 1 decision reference
Gate 1 closed locally as the learner-text and seed gate (review §67, corrected §68). B2C continues in plan order: T14 to T32. Founder decision 2026-12-05: option A.
