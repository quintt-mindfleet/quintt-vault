---
title: "BUILD-OPS-024 — SSH is down and the site is up: the console runbook, and what to do if it does not come back"
version: v1.0
status: active
date: 2026-11-04
owner: Engineering
agent_scope: internal-exclude
supersedes: none
related:
  - "[[AWS-Console-Runbook-2026-11-02-v1.0]]"
  - "[[BUILD-COMMIT-022-commit-and-deploy-v1.0]]"
  - "[[BUILD-AWS-013-event-deploy-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
tags: [ops, aws, ssh, security-group, event, runbook]
---

# BUILD-OPS-024 — SSH is down, the site is up

**RUNS ON: the AWS console, in the founder's browser.** No terminal, no repository, no agent. **Five checks, one of which is a one-field fix.**

---

## PART A — What was measured, and what it rules out

**Measured from this session, 2026-11-04:**

```
https://learn.quintt.co.in   →  200, full auth page renders
                                ("Governed learning infrastructure", sign-in, Google SSO)
ssh ec2-user@15.252.127.16:22 →  Operation timed out (EXIT=255), repeatedly
```

**Both facts together are the diagnosis, and they eliminate most of the candidate causes:**

| Hypothesis | Ruled out by |
|---|---|
| Instance stopped, terminated, or crashed | **443 is serving** — a stopped instance serves nothing |
| App, Docker or Caddy broken | **443 is serving a complete page** |
| `sshd` dead, or the disk full | dead `sshd` behind an open port gives **"connection refused"**, not a timeout. **A timeout means packets are dropped before they reach a listener** |
| DNS or Elastic IP detached | **443 resolves and answers at that same address** |
| Network ACL or route table | possible, but there is no reason for one to have changed |

**What survives: the security group's inbound rule for port 22.**

**And this runbook already predicted the exact failure:**

> **`AWS-Console-Runbook-2026-11-02-v1.0`, step 3, "Why port 22 must not be `Anywhere`":** SSH is scoped to the founder's IP. **Its own troubleshooting table: *"Can't SSH: Connection timed out — your IP changed."***

**`443` is open to `0.0.0.0/0`. `22` is open to one `/32`.** **So the single most likely cause, by a wide margin, is that the founder's public IP changed** — a different network, a different router, an ISP lease, or a mobile hotspot. **Everything else keeps working; only the founder's own key stops being allowed in.**

**That is a 30-second console edit, and it is not an infrastructure fault.**

---

## PART B — The five checks, in this order, read-only first

**Do not change anything until check 5.** Checks 1–4 are observation and cost nothing.

| # | Where | What to read | Expected | If not |
|---|---|---|---|---|
| **1** | EC2 → Instances | Instance state · Status checks (2/2) | `running`, **2/2 passed** | **If status checks fail, stop here** — this is a real instance fault, not a firewall one |
| **2** | EC2 → Instances → the instance | Public IPv4 address | **`15.252.127.16`** | If different, the Elastic IP has been disassociated — **that is a different repair** (Part D) |
| **3** | EC2 → Security Groups → `academy-web` | Inbound rules | **22** ← *one* `/32` · **80** `0.0.0.0/0` · **443** `0.0.0.0/0` | **Note the exact source on the 22 rule** — that is the rule to fix |
| **4** | Any browser → a "what is my IP" page | Your current public IPv4 | — | **Compare with check 3.** If they differ, the cause is confirmed |
| **5** | EC2 → Security Groups → `academy-web` → Edit inbound rules → the **22** rule → Source | — | — | **Set Source to `My IP`, save** |

**Then re-test, from the Mac, one command:**

```
ssh -o ConnectTimeout=8 -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'echo ok'
```

**`ok` means the block is cleared. Resume `BUILD-COMMIT-022` Part II at Prompt 2-R1 STEP 4** — the api deploy, which is where the halted run stopped.

---

## PART C — The one action that must not be taken

**Do not stop, start, or reboot the instance to "see if that fixes it."**

**It is serving the only working frontend you have, tonight, before an event.** **A stop/start gets a new public IP unless the Elastic IP re-associates cleanly, and brings the containers back only if their restart policy says so** — and that policy has never been verified on this box. **A timeout with a serving site is not an instance problem; rebooting is a repair aimed at the wrong thing, with the entire working deployment as the stake.**

**`Reboot` (not stop/start) is the milder option if check 1 shows failing status checks — and even then it is a last resort, not a first move.**

**Also: do not terminate, do not detach the Elastic IP, and do not "replace" the instance.** **There are Docker images on that box that exist nowhere else** (`r1 r2 r3 r6 r8 r10` — see `N-340`), and **no registry copy has been verified.** **Replacing the instance destroys the rollback targets for tonight.**

---

## PART D — If the security group is not the cause

**Work down this list only after checks 1–4 have been read and recorded.**

| Check | Where | What it tells you | What to do |
|---|---|---|---|
| **A** | EC2 → Instances → Actions → Monitor and troubleshoot → **Get system log** | Boot log. **A full disk or a failing `sshd` shows here** | If the log shows disk-full or `sshd` errors, the repair is on the box and needs console access (D-1) |
| **B** | EC2 → Connect → **EC2 Instance Connect** (browser terminal) | Reaches the instance **without your IP being allowed** only if the SG permits 22 from the service's range — **often it does not**, and the error will say so | If it connects, you are in. **Run the deploy from there** and note the founder's key is not needed |
| **C** | Systems Manager → **Session Manager** → Start session | **Needs the SSM agent installed and an instance role with `AmazonSSMManagedInstanceCore`.** If the instance is not listed, the role does not exist | **This is the durable fix for exactly this class of failure** — a session path that does not depend on an IP. **Not to be built tonight** |
| **D** | EC2 → Elastic IPs | Is `15.252.127.16` associated with the instance? | If not, **associate it** (`Actions → Associate Elastic IP address`). DNS already points there, so nothing else changes |

**`B` and `C` are the two ways in that do not require port 22 to be open to your IP.** **Both are worth knowing tonight and neither is worth building tonight.**

---

## PART E — If SSH does not come back before the event

**The platform runs on `r10` tomorrow, exactly as it does now.** **That is a decision, not a failure** — and it changes what the event can honestly show.

**What is live right now and will be live tomorrow:**

| | State |
|---|---|
| Sign-in, signup, onboarding | **working** — the auth page renders and `r10` is the image that fixed sign-in (`N-337`) |
| AI Governance programme, 25 lessons, 2 free | **working** |
| Paywall, Razorpay | **working** — 7 payments recorded, 1 succeeded |
| Activity forms, progress, dashboard | **working** — 5 of 25 |
| **FDE catalogue** | **not live.** It is committed (`2c2f9c6`) and undeployed |
| **`Cited` in the badge** | **still rendered, still overclaiming** — 2 of 25 lessons carry a citation (`N-350`) |

**So the two consequences, stated plainly:**

1. **The FDE catalogue is not on screen tomorrow.** It exists in `main` and shows the moment an image is built. **Nothing about it is wasted; it is pending, not lost.**
2. **The `Grounded · Cited · Audited` badge is visible to every visitor and "Cited" is not yet true at the level the criterion asks.** **This is the one thing on screen tonight that a careful buyer could challenge**, and it cannot be fixed without a deploy either.

**If the founder is asked about FDE at the event with no catalogue live, the honest answer is: it is published as a programme and its syllabus is built; enrolment opens when the labs are ready.** **Do not quote a date from the booth.**

---

## PART F — The deploy decision, once SSH returns

**Sequence, unchanged from `BUILD-COMMIT-022` Part II, and the order matters:**

| # | Action | Risk | Recommendation |
|---|---|---|---|
| 1 | **api redeploy from `9a715b9`** | low — one container, no frontend change, and it fixes the provenance stamp that `N-348` found | **do it** — it is the smaller of the two and it makes the dashboard's completions verifiable |
| 2 | **`r11` from `902a904`** (label + citations) | medium — frontend | **only if the six-step test can be run straight away.** A frontend image that is deployed and not tested is the `r9`/`r6` failure mode again |
| 3 | **`r12` from `2c2f9c6`** (catalogue) | medium | **only after `r11` passes.** Never in the same window as the test |

**The rule for tonight: do not deploy a frontend image you cannot test within the hour.** **`r10` works. Working beats current.**

---

## PART G — Who is told what

- **This packet needs no agent, no repository and no terminal beyond one `ssh` command.**
- **If check 5 fixes it, the report back is one line: `ok`, and the ip in the rule.**
- **If it does not, the report back is checks 1–4 as read, verbatim** — and the next packet is written from those, not from a guess.
- **Nothing in this packet has been executed. No instance has been touched.**
