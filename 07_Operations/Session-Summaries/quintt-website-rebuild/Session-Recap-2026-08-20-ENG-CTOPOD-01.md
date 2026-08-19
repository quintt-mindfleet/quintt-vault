# VAULT AGENT EXECUTION HANDOFF

**Packet ID:** `ENG-CTOPOD-20260820-01`
**Repository:** `quintt-mindfleet/quintt-vault`
**Execution mode:** gated, additive, no canonical Engineering write

## STEP-0

1. Fetch `origin/main`, switch to `main`, and record the pre-write commit.
2. Confirm the repository top-level and clean working tree.
3. Confirm the five existing Company Narrative source files and confirm the two referenced missing files remain absent unless the sync has changed them.
4. Search each intended destination for the exact packet filenames. Expected count is zero for every new additive record. Abort before write if any count is non-zero.
5. Confirm no packet path targets `01_Canonical/`.
6. Confirm no secret values are present in packet files.

## Apply order

Apply Packet A to the approved Engineering function-local website-release path. Apply Packets B, C, and D as separate additive files in the Website-Dev tracker folder only after confirming that the missing master tracker and asset brief have not appeared under an authoritative path. Route Packet E to Strategy & Capital / masterpod as a proposal; do not self-apply it to canonical space. Hold Packet F until OpenCode provides P1.1 production close evidence. Apply Packet G to the approved Engineering session-summary path after the current session is ready to close.

## Assertions

Before each write, assert exact target count `== 0`, explicit parent path, and expected source state. After each write, read back the full file, verify frontmatter/path/tags, run a secret scan, and confirm no unrelated files changed.

## Commit discipline

Create one atomic commit per logical group. Do not combine Strategy proposal or conditional production close with function-local state commits. Run `git diff --check`, verify exact filenames, and push only after all assertions pass.

## Final return format

```text
VAULT_PACKET_RESULT: PASS | ABORT
PACKET_ID: ENG-CTOPOD-20260820-01
PRE_WRITE_COMMIT: <hash>
COMMITS: <hashes by logical group>
PUSHED: yes | no
CANONICAL_WRITES: none | proposal only | unexpected
UNAPPLIED_CONDITIONALS: <list>
ABORT_LINE: <only when aborted>
```

After a successful push, AG must **Sync now** this project. The final return must explicitly state that the website repository and vault repository are separate and that both current commits are known.
