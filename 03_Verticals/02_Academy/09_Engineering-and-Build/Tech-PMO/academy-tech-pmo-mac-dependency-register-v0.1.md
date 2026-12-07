# Mac dependency register (v0.1)

Date: 2026-12-03. Owner: Arena 1. Status: active. Purpose: list everything that waited for Mac access, what each item needs, and what has to happen first. Founder access to the Mac was restored on 2026-12-03.

## 1. Platform checkpoint on the Mac (first action)

Scope: every Platform commit accepted on Arena 2 reports since the last Mac-verified commit, `15c59b9` (T06-C, Mac checkpoint row 1.17).

Head to verify: `226af76` on `arena/4250bc0b-quint-academy-platform` (T07-C2). The Mac checkout is expected at `ccdfc70` or earlier, so a fast-forward pull is needed.

Commits to be covered by the checkpoint, in order:

| Commit | Item | Mac-verified? |
|---|---|---|
| `7bd0c9e`, `f671ee2` | T08-B, T08-C | No |
| `30fcfed` | L-01 local run entry and health route | No |
| `dcce3cc` | I-01 approved-inputs folder | No |
| `90a957d`, `5f6900e` | S2-CLOSE, S2-FIX | No |
| `6918398` | L-02 local code helper | No |
| `d6051c9` | V-01 approved visuals (five PNGs, manifest) | No |
| `e68bacd`, `8f3f70a` | T09-A, T09-B shell | No |
| `98eac6e` | T12 placeholders | No |
| `f769ee3`, `baddba1` | T08-D rate limit, T08-D2 prune (migration 0014) | No |
| `7d7bba6` | T07-B minimum onboarding (migration 0015) | No |
| `226af76` | T07-C2 test fixes | No |

Mac commands are in the Founder command sheet (section 4). The checkpoint is not Gate 1. Gate 1 also needs lesson seeding (section 2).

## 2. Items waiting on the Mac

| # | Item | Blocked by | What the Mac provides | Status |
|---|---|---|---|---|
| M1 | Platform checkpoint (section 1) | Mac access | Database tests on `academy_test`, typecheck, frontend checks | Ready to run |
| M2 | Lesson seeding (T13, T15) | Mac run of the seed loader against `academy_test` at consolidation; Arena 1 verification of `ad3ea68` | Seed of 66 approved lessons (50 AG/FDE + 16 FQP learner lessons), unpublished. Sandbox run reported by Arena 2 (`ad3ea68`); Mac consolidation pending | Sandbox seed done (reported); Mac run deferred to consolidation |
| M3 | QUINT 3D source inspection (T10) | Mac file access. The source is about 212 MB OBJ and must not enter Git | Read-only inspection of geometry, rigging, size and format; a licence and performance brief | Closed 2026-12-03 as superseded. The Founder confirmed the OBJ is a partial, raw sample. T10 is now the written brief `academy-tech-pmo-quint-logo-3d-brief-v0.1.md`. |
| M4 | T11 candidate 3D masters | T10 | Depends on M3 | Closed 2026-12-03 as superseded. T11 part 1 (logo and QUINT mark) is built in code by Arena 2 without the Mac. Persona masters are not yet scheduled. |
| M5 | Platform `main` fast-forward | M1 passing, and the Gate 1 Mac merge | One fast-forward from the arena branch to `main` at the gate | Decision recorded in row 1.29: fast-forward once, at the Gate 1 merge |

## 3. Items not on the Mac, but related

| Item | Blocked by | Status |
|---|---|---|
| D11 local guard for `AWS_*` variables | Founder decision C (row 1.42) | Open |
| D11 legal review of India processing | Founder decision D (row 1.42) | Open |
| T13 curriculum source version | Founder | Open |
| T17 persona audience and charter | Founder | Open |
| T21 commercial offer and sandbox provider | Founder | Open |
| Real provider flow for T05 | D11 selection | Open |

## 4. Founder command sheet for the Mac checkpoint (M1)

Run in a fresh terminal. Pin Node to v26.14.0 for every repository command. Do not use the global Node 24 pnpm. If `pnpm` fails with `spawn ENOTDIR`, use `./node_modules/.bin/` for `tsc` and `vitest`. Do not run `docker compose down -v`. Do not change any Academy database except `academy_test`.

```
export NVM_DIR="$HOME/.nvm"
NODE_BIN="$NVM_DIR/versions/node/v26.14.0/bin"
export PATH="$NODE_BIN:$PATH"
node -v                                   # expect v26.14.0

unset AWS_DEFAULT_PROFILE AWS_REGION AWS_PROFILE AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY

cd "/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/Quint-Academy/quint-academy-platform"
export PATH="$NODE_BIN:$PATH"            # re-export after cd
git fetch origin
git checkout arena/4250bc0b-quint-academy-platform
git pull --ff-only
git rev-parse --short HEAD               # expect 226af76
git status --short                       # expect empty

pnpm install --frozen-lockfile; echo "install exit=$?"
pnpm db:reset:local; echo "reset exit=$?"
pnpm test:local; echo "test run 1 exit=$?"
pnpm test:local; echo "test run 2 exit=$?"
pnpm typecheck; echo "typecheck exit=$?"
git status --short
```

`pnpm install --frozen-lockfile` is a lockfile-only install. If the Founder prefers not to run it, skip it and say so in the report. The Founder approves each installation.

Report back:
- `git rev-parse --short HEAD` output;
- the exit code of each command, and the test file and test counts from both runs;
- any environment guard message;
- the output of the final `git status --short`.

Note for the Founder: the environment guard in `tooling/local/scripts/test-local.sh` refuses to run if `AWS_*`, `PROD*`, `SMTP_*`, `SENDGRID*`, `RESEND*` or `STRIPE_*` variables are set. The `unset` line above clears the AWS ones. If the guard still refuses, send the message and do not edit the guard.

## 5. Order of work once Mac access is confirmed

1. M1, the Platform checkpoint. Its result is recorded in the vault.
2. M3, the QUINT source inspection, if the Founder names the file path. It is read-only.
3. M2, lesson seeding, once the Founder decides T13.
4. M5, the `main` fast-forward, only at the Gate 1 merge.

## 6. Notes

- The checkpoint is not a Gate 1 pass. Gate 1 also needs lessons loaded and the remaining Founder decisions in section 3.
- Nothing on the Mac is pushed to `main` before the Gate 1 merge.
