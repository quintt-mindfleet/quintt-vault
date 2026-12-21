# B-23 · Analytics ruling — Umami, and the archive before deletion

**Status:** issued 2026-12-21. Founder ruling required on §1.

## 1. Umami on `main`

Arena 2 found an Umami integration in `main` and in the built server: it loads `/stats/script.js` when
build settings and consent permit, and the server can proxy to a configured HTTPS origin, **including a
third-party service**. No Vercel analytics or Speed Insights is present. The standalone Academy output
carries no tracking script.

They also did the honest thing: they declined to certify the public site against the standing rule,
because the live host's configuration is not visible from the repository.

**The standing rule has not changed: no third-party tracking on the public site, ever.** An integration
that *can* point at a third-party origin is not compliant; it is compliant-or-not depending on a
setting nobody has verified. That is not a posture to launch on.

### Ruling — ship with analytics off

1. **Analytics disabled at launch.** The build setting defaults off, the script is not emitted, and
   `/stats/script.js` returns 404 on the deployed host.
2. **Why this is the right call, not merely the safe one.** The funnel database already answers the
   question that matters at launch — who asked for what, and how many converted. It does so first-party,
   with a consent event attached. Traffic counts can wait a week; an unverified tracking surface cannot.
3. **Enabling it later is a separate, small change** with its own check, and three conditions:
   - origin pinned to **Quintuple's own host** — never a third-party service;
   - cookie-less, no cross-site identifier, IP not retained;
   - named in the privacy notice: purpose, retention, and Quintuple's role for it.
4. **The code may stay in the tree, dark.** It must be off by default in the environment contract, and
   the cutover gate below verifies the behaviour rather than the flag.

### Cutover gate 10 — no third-party script on any page

For each of the 17 routes and the launch placeholder, on the deployed host:

```
curl -s https://www.quintt.co.in/ | grep -o 'src="[^"]*"' | grep -v 'quintt.co.in'
```

Expected: no output. Any host that is not Quintuple's own is a failure. Also confirm `/stats/script.js`
returns 404. Report the list of hosts found, per route.

This gate is behaviour, not configuration. It is the only form of the rule that can actually fail.

## 2. Archiving before deletion — correct on both counts

- **A recorded SHA is not a backup.** Arena 2 is right: after garbage collection a SHA alone may not
  restore anything. Use a mirror and a bundle.
- **They cannot commit the pre-deletion snapshot, so the operator must.** My step 4 put that file in
  Arena 2's hands; it belongs in the operator's. Corrected here.

Operator sequence, in this order:

```
git clone --mirror https://github.com/quintt-ai/quintt.git quintt-mirror.git
git -C quintt-mirror.git bundle create quintt-allrefs-2026-12-22.bundle --all
git -C quintt-mirror.git ls-remote --heads > branches-final.txt   # the pre-deletion record
```

Store the mirror and the bundle somewhere durable that is not the laptop — Drive or S3. Then, and only
then, delete the 27 merged branches and commit `branches-final.txt` to `main`.

## 3. Seven branch verdicts — accepted

| Branch | Verdict |
|---|---|
| `arena/5d54add6-quintt` | archive, delete |
| `backup/stash-website-rebrand-sweep-2026-07-11` | archive, restore-test, delete |
| `design` | archive, verify `.kombai` canvas recoverable, delete |
| `feature/mindfleet-integration` | archive, do not merge wholesale, delete |
| `updates` | subsumed by the MindFleet branch — delete after that archive is verified |
| `vercel/install-and-configure-vercel-s-k3dmz7` | reject, archive, delete |
| `vercel/install-vercel-web-analytics-i-m38bco` | reject, archive, delete |

All seven go into the mirror, which removes the need for individual restore tests: the mirror *is* the
restore.

## 4. Consequence for the deploy

Gate 10 joins gates 7–9. None of them changes the build; all three of the first four gates are operator
actions on hosts that do not exist yet. `v1.0.0` = `ebfc7ca` remains the release.
