# B-21 · Handover acceptance — conditional, and the notify-action ruling

**Status:** issued 2026-12-21. Response to the B-19 closeout (commit `81caba0`, tag `handover-2026-12-14`)
and the Academy placeholder report.

## 1. Accepted

- Commit `81caba0`, 261 tests across 45 files, Node build, TypeScript, lint all pass.
- `git status --short` empty.
- Dedupe revised and passing: concurrent repeats, fresh brochure tokens, cross-variant, quota.
- SMTP crash-recovery passes.
- Method matrix as amended in B-19 §3.
- Six legacy redirects resolve to current pages, none to a retired anchor.
- Placeholder: standalone output containing only page, stylesheet and background. Contrast measured
  7.01:1 action text, 12.21:1 heading. 10/10 Enrol placements on the canonical host with the correct
  new-tab attributes.

Good work, and the two self-reports — the notify friction and the audit findings — are the right kind
of report: problems named before someone else finds them.

## 2. The tag names a date the tree did not exist on

`handover-2026-12-14` is eight days before the release. A tag is the name the operator pulls and the
name future archaeology starts from; a release artefact must not misstate its own date.

- Create `handover-2026-12-22` (or the actual date you finish) on the same commit.
- Delete `handover-2026-12-14` locally **and** on the remote.
- Confirm with `git ls-remote --tags` — exactly one handover tag, pointing at the final commit.
- If the commit changes for any reason below, the tag moves with it.

## 3. The notify action — `enrol`, not `talk`

`talk` was my fallback and it is the wrong answer now that we know `talk` demands industry and role too.

**Ruling:** the placeholder action uses **`enrol`**.

- `enrol` routes to the programme queue, p3, 540 minutes. `talk` routes to a founder queue. A person
  asking to be told when Academy opens is a prospective learner; the wrong queue is a wrong owner.
- `enrol` is the word the button says everywhere else on the site.
- No new intent key. That constraint has not moved.

**Field requirement.** Make `industry` and `role` optional **for `enrol` only**, and only if the
columns are already nullable.

- If nullable: drop the requirement to `email` + consent. Nothing else is needed to notify someone,
  and the approved architecture asks for *light* fields at intake, not an interrogation.
- If the columns are `NOT NULL`: **do not add a migration during a handover.** Leave the fields
  required, ship, and fix after launch. Say which case applies.

**Why this is bigger than the placeholder.** An individual learner enrolling in AI Governance has no
industry to give. Requiring it on the primary revenue path is a real defect that the placeholder merely
made visible — a person who clicked Enrol to buy is asked a question they cannot answer.

## 4. Three small confirmations

| # | Item | Evidence wanted |
|---|---|---|
| 1 | The placeholder is **not** reachable on the main host | request `https://quintt.co.in/academy-launch` → 404 |
| 2 | The placeholder has a **documented build command** in the environment contract | the command, and where it writes, since `dist/` is not committed — otherwise the operator cannot produce the artefact |
| 3 | Name the three development-tool audit findings | the three, and for each: present in the production dependency tree — yes or no |

## 5. Then re-tag

Apply 2–4, re-run the suite, move the tag to the final commit, push, and report the SHA plus
`git ls-remote --tags` output. The operator pulls **once**, from that tag.
