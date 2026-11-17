---
title: "BUILD-QA-G1-P4 — FDE lesson-universe manifest"
type: build-packet
status: s3g-pinned-mapping-capture-authorized
version: v1.0
date: 2026-11-13
gate: G1
work_item: P4
implementation_owner: Arena 2 / Academy Platform
review_owner: Arena 1
classification: internal
related:
  - "[[RESULTS-QA-G1-P4-SOURCE-INVENTORY-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P1-FDE-RUNTIME-METADATA-2026-11-13-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P4, fde, assessment, source-only]
---

# BUILD-QA-G1-P4 — FDE lesson-universe manifest

## 1. Authority and bounded purpose

The Founder directed Arena to progress sequentially through the next safe tracker action without
waiting for a separate prompt after each completed milestone. Under Amendment A6 and the P4 source
inventory's already-identified safe slice, this packet authorizes **only S3g**, a pinned-object,
dollar-quote-aware structural mapping capture. It does not authorize a Platform source edit, test,
manifest, static test implementation, commit, push, pull request, or worktree change.

The purpose is to establish—or safely stop before establishing—the committed 36-lesson
`chapter_id` → explicit `lessons.id` mapping. It must not create or infer assessment questions,
answer keys, source quotes, scoring, passing criteria, learner answers, or validator/SME approval.
It does not close P4.

## 2. Fixed boundaries

This packet authorizes no database, service, environment, or deployment action. It does **not**
authorize:

- assessment content, answer keys, source quotes, scores, approvals, or learner-facing claims;
- a migration, schema change, API/frontend change, runtime integration, Docker/container, or cloud
  operation;
- AWS/RDS/Supabase access, CLI use, database connection, `.env` or configuration inspection,
  credentials, secrets, learner/application data, or CI/workflow action; or
- a P4 `PASS`, P3 merge, G1 `PASS`, deployment, or production claim.

The committed learner-content SQL remains historical source layout for this static source task only.
It is not authority to access Supabase or an active runtime.

> **Active execution note — 2026-11-13:** Sections S1 through S3g are retained only as historical
> evidence. **Do not execute any command in those sections.** The one-run `S3g-OC` exception
> succeeded and is consumed: it captured and structurally verified 36 explicit `chapter_id` →
> `lessons.id` pairs from the pinned migration object without content output. OpenCode then drafted
> the authorized two files; its no-migrations control resumes. The Founder-owned isolated Node
> static test passed 2/2, and the verified two-file source change is committed/pushed at `854770e` on
> `feat/p4-fde-lesson-universe-manifest`. PR #23 is open against `main`, has one successful automatic
> check, and the Founder has approved a normal merge. The Founder browser confirms verified merge
> commit `0845f41` on `main`, with parents `33794c9` and `854770e`, for PR #23. The source-only
> manifest control is therefore `IMPLEMENTED_MAIN`; no production/runtime action is authorized.

## 3. S1 — FDE lesson-source and static-test-layout capture

**Machine / terminal:** Founder Mac, a fresh non-production Terminal window; do not use an
AWS, RDS, `psql`, Docker, or service terminal.

**Checkout / directory:** existing Academy Platform checkout:

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'
```

**Purpose:** capture only the tracked FDE learner-content source location and the existing
source-only test/layout candidates needed to propose a manifest. It does not execute Node/npm, a
test, a migration, an application, or a service; it does not read package scripts, configuration,
or environment values.

```zsh
if [ "$(git branch --show-current 2>/dev/null)" = 'main' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  printf '%s\n' 'P4_FDE_MANIFEST_PREFLIGHT_BEGIN'
  git rev-parse HEAD

  git ls-files -- \
    supabase/migrations/20261113160000_fde_learner_content_pack.sql \
    contracts \
    tests | sed -n '1,240p'

  git grep -n -E 'chapter_id|F[1-5]\.[1-3]\.[1-3]' -- \
    supabase/migrations/20261113160000_fde_learner_content_pack.sql 2>/dev/null | sed -n '1,260p'

  printf '%s\n' 'P4_FDE_MANIFEST_PREFLIGHT_CAPTURED'
else
  printf '%s\n' 'P4_FDE_MANIFEST_PREFLIGHT_STOP'
fi
```

**Expected result:** the clean Platform `main` SHA, the tracked learner-content migration path,
existing `contracts`/`tests` candidate filenames, and chapter-ID source context, followed by
`P4_FDE_MANIFEST_PREFLIGHT_CAPTURED`.

**Stop condition:** if the checkout is unavailable, not on `main`, dirty, the migration path is not
tracked, or the stop marker appears, return only the marker, branch/status, SHA when available, and
filenames/context already printed. Do not switch branches, edit a file, execute Node/npm/tests,
inspect a package/configuration/environment file, access a database/cloud/service, or widen into
assessment content.

### S1 outcome — active Platform checkout preserved; no source read or mutation

S1 returned `P4_FDE_MANIFEST_PREFLIGHT_STOP` because the existing Platform checkout is on
`feat/p3-audited-analytics-contract`, not `main`. The command's branch guard stopped before it read
source, ran a test, or changed the P3 checkout. That is the correct stop behaviour: P3's open branch
must remain untouched, and switching it is neither needed nor authorized for P4.

### S1b — pinned-baseline Git-object capture (authorized, no checkout switch)

The P4 source inventory already identifies committed Platform baseline
`d94db1163126ba3264be053defe405b1e4b72519`. S1b reads only that existing local Git object if it is
present. It does not switch or update any branch, fetch from GitHub, alter the P3 checkout, execute
Node/npm/tests, read configuration/environment values, or contact a service.

**Machine / terminal:** Founder Mac, the same non-production Academy Platform terminal, remaining
on its current P3 branch.

**Purpose:** capture the exact tracked FDE learner-content source and static test/layout candidates
from the pinned baseline object without touching the active checkout.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

baseline='d94db1163126ba3264be053defe405b1e4b72519'
current_branch="$(git branch --show-current 2>/dev/null)"
current_status="$(git status --porcelain 2>/dev/null)"

if [ -n "$current_branch" ] \
  && [ -z "$current_status" ] \
  && git cat-file -e "${baseline}^{commit}" 2>/dev/null \
  && git cat-file -e "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" 2>/dev/null; then
  printf '%s\n' 'P4_FDE_MANIFEST_BASELINE_OBJECT_BEGIN'
  printf '%s\n' "CURRENT_BRANCH=${current_branch}"
  git rev-parse "$baseline"

  git ls-tree -r --name-only "$baseline" -- contracts tests \
    supabase/migrations/20261113160000_fde_learner_content_pack.sql | sed -n '1,240p'

  git show "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" \
    | grep -n -E 'chapter_id|F[1-5]\.[1-3]\.[1-3]' | sed -n '1,260p'

  printf '%s\n' 'P4_FDE_MANIFEST_BASELINE_OBJECT_CAPTURED'
else
  printf '%s\n' 'P4_FDE_MANIFEST_BASELINE_OBJECT_STOP'
fi

unset baseline current_branch current_status
```

**Expected result:** the current branch name is displayed only as a preservation marker, followed by
the exact pinned baseline SHA, its tracked candidate filenames, its chapter-ID source context, and
`P4_FDE_MANIFEST_BASELINE_OBJECT_CAPTURED`.

**Stop condition:** if the working tree is dirty, the pinned object or its learner-content file is
absent, or the stop marker appears, return the marker and any non-sensitive branch/SHA information
already printed. Do not fetch, pull, switch branches, edit source, execute Node/npm/tests, inspect
configuration/environment, access database/cloud/service, or widen into assessment content.

### S1b outcome and S2 — static source-layout capture (authorized, no mutation)

S1b returned `P4_FDE_MANIFEST_BASELINE_OBJECT_CAPTURED` at the pinned baseline
`d94db1163126ba3264be053defe405b1e4b72519` while preserving the active P3 feature branch. It
confirms the learner-content migration is present and that Platform has an existing Node static
contract-test pattern under `contracts/analytics/`. No existing FDE manifest or FDE static test is
present in the captured paths, so the analytics files must remain untouched.

The displayed migration text confirms `chapter_id` is carried in the committed FDE source. The output
is intentionally only a bounded first slice and does **not** itself enumerate all 36 stable
chapter/lesson pairs or establish assessment-bank content, keys, source quotes, scoring, or approval.
Those remain outside the manifest and outside P4 completion.

S2 reads only the pinned baseline's `contracts/package.json` and existing analytics contract/test
source to select a compatible, source-only manifest/test layout. It does not execute Node/npm, read
any root package/configuration/environment file, import application code, access a database/cloud/
service, or mutate a checkout.

**Machine / terminal:** Founder Mac, the same clean non-production Academy Platform terminal. Leave
its active P3 branch unchanged.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

baseline='d94db1163126ba3264be053defe405b1e4b72519'
current_branch="$(git branch --show-current 2>/dev/null)"
current_status="$(git status --porcelain 2>/dev/null)"

if [ -n "$current_branch" ] \
  && [ -z "$current_status" ] \
  && git cat-file -e "${baseline}:contracts/package.json" 2>/dev/null \
  && git cat-file -e "${baseline}:contracts/analytics/read-models.mjs" 2>/dev/null \
  && git cat-file -e "${baseline}:contracts/analytics/read-models.test.mjs" 2>/dev/null; then
  printf '%s\n' 'P4_FDE_MANIFEST_LAYOUT_BEGIN'
  printf '%s\n' "CURRENT_BRANCH=${current_branch}"
  git show "${baseline}:contracts/package.json" | sed -n '1,220p'
  git show "${baseline}:contracts/analytics/read-models.mjs" | sed -n '1,280p'
  git show "${baseline}:contracts/analytics/read-models.test.mjs" | sed -n '1,360p'
  printf '%s\n' 'P4_FDE_MANIFEST_LAYOUT_CAPTURED'
else
  printf '%s\n' 'P4_FDE_MANIFEST_LAYOUT_STOP'
fi

unset baseline current_branch current_status
```

**Expected result:** current P3 branch preservation marker, the contracts package/test metadata and
existing static-test style, followed by `P4_FDE_MANIFEST_LAYOUT_CAPTURED`.

**Stop condition:** if the working tree is dirty, any listed Git object is absent, or the stop marker
appears, return only the marker and non-sensitive branch information already printed. Do not fetch,
pull, switch branches, edit files, run Node/npm/tests, inspect root package/configuration/environment,
or access database/cloud/service.

### S2 outcome and S3 — FDE identity-pair capture (authorized, no mutation)

S2 returned `P4_FDE_MANIFEST_LAYOUT_CAPTURED` while preserving the active P3 branch. It establishes
that `contracts/package.json` exposes only unrelated OpenAPI build/conformance scripts, so neither
script is an approved P4 proof command. The existing `contracts/analytics/read-models.test.mjs`
uses Node built-ins and static local file reads only; its pattern supports a separate FDE
`contracts/fde/` module/test pair without modifying any analytics file or invoking a database.

The P4 manifest must represent exactly 36 chapter/lesson identity pairs, but S1b's source slice does
not yet establish the exact immutable lesson identifier paired with each `chapter_id`. S3 therefore
uses a standard-library Python reader to parse only the migration's embedded FDE JSON documents and
print **identity metadata only**: ordinal, `chapter_id`, any JSON-level identifier field, and UUID
literal candidates found immediately before that document. It never prints lesson text, activities,
questions, answer-like content, scores, quotes, learner responses, configuration, or secrets. It
runs no Node/npm/test/application code and makes no network, database, cloud, or source mutation.

**Machine / terminal:** Founder Mac, the same clean non-production Academy Platform terminal. Keep
the current P3 feature branch unchanged.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

baseline='d94db1163126ba3264be053defe405b1e4b72519'
current_branch="$(git branch --show-current 2>/dev/null)"
current_status="$(git status --porcelain 2>/dev/null)"

if [ -n "$current_branch" ] \
  && [ -z "$current_status" ] \
  && git cat-file -e "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" 2>/dev/null; then
  git show "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" | python3 -c '
import json
import re
import sys

source = sys.stdin.read()
blocks = list(re.finditer(r"\\$FDEF\\$(.*?)\\$FDEF\\$::jsonb", source, re.DOTALL))
uuid_re = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}")
chapter_re = re.compile(r"^F[1-5]\\.[1-3]\\.[1-3]$")

rows = []
for ordinal, match in enumerate(blocks, 1):
    document = json.loads(match.group(1))
    chapter_id = document.get("chapter_id")
    json_id = document.get("id") or document.get("lesson_id") or document.get("uuid") or ""
    preceding = source[max(0, match.start() - 900):match.start()]
    candidates = sorted(set(uuid_re.findall(preceding)))
    rows.append((ordinal, chapter_id, json_id, candidates))

if len(rows) == 36 and all(chapter_re.fullmatch(chapter_id or "") for _, chapter_id, _, _ in rows):
    print("P4_FDE_MANIFEST_IDENTITY_BEGIN")
    print(f"CURRENT_BRANCH={sys.argv[1]}")
    print(f"FDE_DOCUMENT_COUNT={len(rows)}")
    for ordinal, chapter_id, json_id, candidates in rows:
        rendered = ",".join(candidates) if candidates else "NONE"
        print("{:02d}|{}|JSON_ID={}|PRECEDING_UUIDS={}".format(ordinal, chapter_id, json_id or "NONE", rendered))
    print("P4_FDE_MANIFEST_IDENTITY_CAPTURED")
else:
    print(f"P4_FDE_MANIFEST_IDENTITY_STOP count={len(rows)}")
' "$current_branch"
else
  printf '%s\n' 'P4_FDE_MANIFEST_IDENTITY_STOP'
fi

unset baseline current_branch current_status
```

**Expected result:** exactly 36 identity-only rows and
`P4_FDE_MANIFEST_IDENTITY_CAPTURED`. `JSON_ID=NONE` or `PRECEDING_UUIDS=NONE` is a source finding,
not an error; Arena will then define the manifest's safe identifier rule from the captured output.

**Stop condition:** if the checkout is dirty, the migration Git object is absent, the output emits an
identity stop marker, or any content beyond identity metadata is printed, stop there. Do not retry
with a wider source dump; do not fetch, pull, switch branches, edit files, run Node/npm/tests,
inspect configuration/environment, or access database/cloud/service.

### S3 outcome and S3b — duplicate identity classification (authorized, no mutation)

S3 returned `P4_FDE_MANIFEST_IDENTITY_STOP count=72`. It therefore did not print any migration
content or identity rows. The result establishes only that the migration contains 72 `$FDEF$` JSON
documents, rather than the expected 36 direct blocks. It does not establish whether those documents
are duplicate lesson rows, distinct source representations, or a valid 36-pair manifest. No test,
source mutation, branch change, database/cloud access, or configuration/environment read occurred.

S3b classifies the 72 documents without printing their content. It groups only `chapter_id` metadata,
document kind, JSON-level identity fields, UUID candidates in the immediate preceding SQL context,
and SHA-256 digests of each embedded JSON document. It accepts the expected structural shape only
when there are exactly 36 unique valid FDE chapter IDs with exactly two documents each. The digest
comparison identifies whether each duplicate pair is source-identical without exposing its text.

**Machine / terminal:** Founder Mac, the same clean non-production Academy Platform terminal. Keep
the current P3 feature branch unchanged.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

baseline='d94db1163126ba3264be053defe405b1e4b72519'
current_branch="$(git branch --show-current 2>/dev/null)"
current_status="$(git status --porcelain 2>/dev/null)"

if [ -n "$current_branch" ] \
  && [ -z "$current_status" ] \
  && git cat-file -e "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" 2>/dev/null; then
  git show "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" | python3 -c '
import hashlib
import json
import re
import sys

source = sys.stdin.read()
blocks = list(re.finditer(r"\\$FDEF\\$(.*?)\\$FDEF\\$::jsonb", source, re.DOTALL))
uuid_re = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}")
chapter_re = re.compile(r"^F[1-5]\\.[1-3]\\.[1-3]$")

groups = {}
for match in blocks:
    raw_document = match.group(1)
    document = json.loads(raw_document)
    chapter_id = document.get("chapter_id") or ""
    json_id = document.get("id") or document.get("lesson_id") or document.get("uuid") or "NONE"
    document_kind = document.get("doc_kind") or "NONE"
    preceding = source[max(0, match.start() - 900):match.start()]
    candidates = sorted(set(uuid_re.findall(preceding)))
    groups.setdefault(chapter_id, []).append({
        "digest": hashlib.sha256(raw_document.encode()).hexdigest(),
        "json_id": json_id,
        "document_kind": document_kind,
        "preceding_uuids": candidates,
    })

valid_chapters = all(chapter_re.fullmatch(chapter_id) for chapter_id in groups)
paired_shape = len(blocks) == 72 and len(groups) == 36 and all(len(entries) == 2 for entries in groups.values())
if valid_chapters and paired_shape:
    print("P4_FDE_MANIFEST_DUPLICATE_CLASSIFICATION_BEGIN")
    print(f"CURRENT_BRANCH={sys.argv[1]}")
    print(f"FDE_DOCUMENT_COUNT={len(blocks)}")
    print(f"UNIQUE_CHAPTER_COUNT={len(groups)}")
    for chapter_id in sorted(groups, key=lambda value: tuple(int(part[1:]) if index == 0 else int(part) for index, part in enumerate(value.split(".")))):
        entries = groups[chapter_id]
        digests = sorted({entry["digest"] for entry in entries})
        kinds = sorted({entry["document_kind"] for entry in entries})
        json_ids = sorted({entry["json_id"] for entry in entries})
        uuids = sorted({uuid for entry in entries for uuid in entry["preceding_uuids"]})
        print("{}|DOCUMENTS={}|DISTINCT_DIGESTS={}|KINDS={}|JSON_IDS={}|PRECEDING_UUIDS={}".format(
            chapter_id,
            len(entries),
            len(digests),
            ",".join(kinds),
            ",".join(json_ids),
            ",".join(uuids) if uuids else "NONE",
        ))
    print("P4_FDE_MANIFEST_DUPLICATE_CLASSIFICATION_CAPTURED")
else:
    print("P4_FDE_MANIFEST_DUPLICATE_CLASSIFICATION_STOP documents={} unique_chapters={} valid_chapters={}".format(
        len(blocks), len(groups), valid_chapters
    ))
' "$current_branch"
else
  printf '%s\n' 'P4_FDE_MANIFEST_DUPLICATE_CLASSIFICATION_STOP'
fi

unset baseline current_branch current_status
```

**Expected result:** `FDE_DOCUMENT_COUNT=72`, `UNIQUE_CHAPTER_COUNT=36`, exactly 36 identity-only
chapter rows with `DOCUMENTS=2`, and
`P4_FDE_MANIFEST_DUPLICATE_CLASSIFICATION_CAPTURED`. The `DISTINCT_DIGESTS`/identifier fields are
source findings to classify; no implementation is authorized until they are reviewed.

**Stop condition:** if the checkout is dirty, the migration object is absent, duplicate classification
stops, or any non-identity content appears, stop there. Do not widen source output, fetch, pull,
switch branches, edit files, run Node/npm/tests, inspect configuration/environment, or access a
database/cloud/service.

### S3b outcome and S3c — UUID proximity capture (authorized, no mutation)

S3b returned the expected structural shape: 72 documents, 36 unique chapter IDs, exactly two
`fde-chapter` documents per chapter, and exactly one distinct SHA-256 digest per duplicate pair.
Thus the migration has 36 canonical chapter documents duplicated byte-for-byte; the manifest must
represent each `chapter_id` once, not 72 times. No JSON-level lesson identifier exists. Each chapter
has three UUID candidates in its preceding source context, but their semantic role is not established
by proximity alone; none may be selected as a lesson ID yet.

S3c prints only each duplicate occurrence's UUID candidates with their negative character offsets
from the JSON-document boundary. It neither prints SQL/lesson text nor decides which candidate is a
lesson identity. This is a bounded structural read needed to identify the next exact source context
for an authoritative ID mapping; it does not authorize an implementation.

**Machine / terminal:** Founder Mac, the same clean non-production Academy Platform terminal. Keep
the current P3 feature branch unchanged.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

baseline='d94db1163126ba3264be053defe405b1e4b72519'
current_branch="$(git branch --show-current 2>/dev/null)"
current_status="$(git status --porcelain 2>/dev/null)"

if [ -n "$current_branch" ] \
  && [ -z "$current_status" ] \
  && git cat-file -e "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" 2>/dev/null; then
  git show "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" | python3 -c '
import json
import re
import sys

source = sys.stdin.read()
blocks = list(re.finditer(r"\\$FDEF\\$(.*?)\\$FDEF\\$::jsonb", source, re.DOTALL))
uuid_re = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}")
chapter_re = re.compile(r"^F[1-5]\\.[1-3]\\.[1-3]$")

groups = {}
for match in blocks:
    document = json.loads(match.group(1))
    chapter_id = document.get("chapter_id") or ""
    window_start = max(0, match.start() - 900)
    occurrences = []
    for candidate in uuid_re.finditer(source[window_start:match.start()]):
        occurrences.append((candidate.group(0), candidate.start() + window_start - match.start()))
    groups.setdefault(chapter_id, []).append(occurrences)

valid_chapters = all(chapter_re.fullmatch(chapter_id) for chapter_id in groups)
paired_shape = len(blocks) == 72 and len(groups) == 36 and all(len(entries) == 2 for entries in groups.values())
if valid_chapters and paired_shape:
    print("P4_FDE_MANIFEST_UUID_PROXIMITY_BEGIN")
    print(f"CURRENT_BRANCH={sys.argv[1]}")
    print(f"FDE_DOCUMENT_COUNT={len(blocks)}")
    print(f"UNIQUE_CHAPTER_COUNT={len(groups)}")
    for chapter_id in sorted(groups, key=lambda value: tuple(int(part[1:]) if index == 0 else int(part) for index, part in enumerate(value.split(".")))):
        rendered_occurrences = []
        for ordinal, occurrences in enumerate(groups[chapter_id], 1):
            rendered = ",".join(f"{value}@{offset}" for value, offset in occurrences) or "NONE"
            rendered_occurrences.append(f"O{ordinal}={rendered}")
        print(f"{chapter_id}|" + "|".join(rendered_occurrences))
    print("P4_FDE_MANIFEST_UUID_PROXIMITY_CAPTURED")
else:
    print("P4_FDE_MANIFEST_UUID_PROXIMITY_STOP documents={} unique_chapters={} valid_chapters={}".format(
        len(blocks), len(groups), valid_chapters
    ))
' "$current_branch"
else
  printf '%s\n' 'P4_FDE_MANIFEST_UUID_PROXIMITY_STOP'
fi

unset baseline current_branch current_status
```

**Expected result:** 36 identity-only rows, each with two occurrence-labelled UUID proximity lists,
followed by `P4_FDE_MANIFEST_UUID_PROXIMITY_CAPTURED`. The output proves only position, not semantic
ownership; Arena will use it to authorize a final bounded structural mapping read rather than infer
an ID from a nearby UUID.

**Stop condition:** if the checkout is dirty, the migration object is absent, the proximity capture
stops, or non-identity content appears, stop there. Do not widen source output, fetch, pull, switch
branches, edit files, run Node/npm/tests, inspect configuration/environment, or access database/cloud/service.

### S3c outcome, S3d parser stop, and S3e — marker-preserving UUID field-role capture

S3c returned its expected 72/36 pair shape. For every chapter, the second duplicate occurrence has a
UUID at approximately offset `-131` and, except for the first lesson, the preceding chapter's UUID at
approximately `-257`; the first occurrence also carries a further shared UUID across each three-lesson
module. This is a consistent source structure, but character position is not semantic evidence. No
candidate UUID is selected as a lesson identity yet.

S3d correctly stopped with `documents=72 markers=20 unique_chapters=0 valid_chapters=True
resolved=False`. Its generic SQL-literal masker crossed 52 JSON sentinel boundaries, so it did not
produce any table/column role or select a UUID. No source content, test, mutation, branch change,
database/cloud access, or configuration/environment read occurred. The parser stop is recorded as a
command-design defect, not source evidence.

S3e uses the same bounded structural parser but masks SQL literals **separately between** the 72
already-inserted JSON sentinels. This preserves every sentinel marker before it derives only the
enclosing `INSERT` target, the column carrying the JSON sentinel, and the source column name attached
to each UUID literal in that values tuple. It prints table/column names and UUID metadata only—never
lesson text, activities, questions, answer-like content, scores, quotes, learner responses,
configuration, or secrets. It does not execute Node/npm/tests, alter source, switch/fetch branches,
or contact database/cloud/service.

**Machine / terminal:** Founder Mac, the same clean non-production Academy Platform terminal. Keep
the current P3 feature branch unchanged.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

baseline='d94db1163126ba3264be053defe405b1e4b72519'
current_branch="$(git branch --show-current 2>/dev/null)"
current_status="$(git status --porcelain 2>/dev/null)"

if [ -n "$current_branch" ] \
  && [ -z "$current_status" ] \
  && git cat-file -e "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" 2>/dev/null; then
  git show "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" | python3 -c '
import json
import re
import sys

source = sys.stdin.read()
raw_pattern = re.compile(r"\\$FDEF\\$(.*?)\\$FDEF\\$::jsonb", re.DOTALL)
blocks = list(raw_pattern.finditer(source))
uuid_re = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}")
chapter_re = re.compile(r"^F[1-5]\\.[1-3]\\.[1-3]$")

sanitized = raw_pattern.sub("<FDE_JSON>", source)
string_re = re.compile(r"\x27(?:\x27\x27|[^\x27])*\x27")
def mask_literal(match):
    value = match.group(0)[1:-1].replace("\x27\x27", "\x27")
    if uuid_re.fullmatch(value):
        return f"<UUID:{value}>"
    return "<LITERAL>"
masked = "<FDE_JSON>".join(
    string_re.sub(mask_literal, segment)
    for segment in sanitized.split("<FDE_JSON>")
)
markers = list(re.finditer(r"<FDE_JSON>", masked))

def split_values(text):
    values = []
    depth = 0
    start = 0
    for index, char in enumerate(text):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif char == "," and depth == 0:
            values.append(text[start:index].strip())
            start = index + 1
    values.append(text[start:].strip())
    return values

def tuple_for_marker(marker):
    statement_start = masked.rfind(";", 0, marker.start()) + 1
    statement_end = masked.find(";", marker.end())
    if statement_end == -1:
        return None
    statement = masked[statement_start:statement_end]
    header = re.search(r"INSERT\s+INTO\s+([A-Za-z0-9_.\"]+)\s*\((.*?)\)\s*VALUES\b", statement, re.IGNORECASE | re.DOTALL)
    if not header:
        return None
    columns = [column.strip().strip("\"") for column in header.group(2).split(",")]
    values_start = header.end()
    depth = 0
    tuple_start = None
    local_marker = marker.start() - statement_start
    for index in range(values_start, len(statement)):
        char = statement[index]
        if char == "(":
            if depth == 0:
                tuple_start = index
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0 and tuple_start is not None:
                if tuple_start <= local_marker <= index:
                    fields = split_values(statement[tuple_start + 1:index])
                    return header.group(1), columns, fields
                tuple_start = None
    return None

groups = {}
roles = []
for index, block in enumerate(blocks):
    document = json.loads(block.group(1))
    chapter_id = document.get("chapter_id") or ""
    mapped = tuple_for_marker(markers[index]) if index < len(markers) else None
    if mapped is None:
        roles.append((chapter_id, None))
        continue
    target, columns, fields = mapped
    fde_indices = [field_index for field_index, field in enumerate(fields) if "<FDE_JSON>" in field]
    uuid_fields = []
    for field_index, field in enumerate(fields):
        column = columns[field_index] if field_index < len(columns) else f"POSITION_{field_index + 1}"
        for value in re.findall(r"<UUID:([0-9a-fA-F-]{36})>", field):
            uuid_fields.append(f"{column}={value}")
    fde_field = columns[fde_indices[0]] if len(fde_indices) == 1 and fde_indices[0] < len(columns) else "UNRESOLVED"
    roles.append((chapter_id, (target, fde_field, uuid_fields)))
    groups.setdefault(chapter_id, []).append((target, fde_field, uuid_fields))

valid_chapters = all(chapter_re.fullmatch(chapter_id) for chapter_id, _ in roles)
paired_shape = len(blocks) == 72 and len(groups) == 36 and all(len(entries) == 2 for entries in groups.values())
resolved = paired_shape and all(role is not None for _, role in roles)
if valid_chapters and resolved:
    print("P4_FDE_MANIFEST_UUID_FIELD_ROLE_FIXED_BEGIN")
    print(f"CURRENT_BRANCH={sys.argv[1]}")
    print(f"FDE_DOCUMENT_COUNT={len(blocks)}")
    print(f"UNIQUE_CHAPTER_COUNT={len(groups)}")
    for chapter_id in sorted(groups, key=lambda value: tuple(int(part[1:]) if index == 0 else int(part) for index, part in enumerate(value.split(".")))):
        rendered = []
        for ordinal, (target, fde_field, uuid_fields) in enumerate(groups[chapter_id], 1):
            rendered.append("O{}=TARGET:{};FDE_FIELD:{};UUID_FIELDS:{}".format(
                ordinal, target, fde_field, ",".join(uuid_fields) if uuid_fields else "NONE"
            ))
        print(f"{chapter_id}|" + "|".join(rendered))
    print("P4_FDE_MANIFEST_UUID_FIELD_ROLE_FIXED_CAPTURED")
else:
    print("P4_FDE_MANIFEST_UUID_FIELD_ROLE_FIXED_STOP documents={} markers={} unique_chapters={} valid_chapters={} resolved={}".format(
        len(blocks), len(markers), len(groups), valid_chapters, resolved
    ))
' "$current_branch"
else
  printf '%s\n' 'P4_FDE_MANIFEST_UUID_FIELD_ROLE_FIXED_STOP'
fi

unset baseline current_branch current_status
```

**Expected result:** `markers=72` is preserved internally, followed by 36 identity-only chapter rows
with two `TARGET`, `FDE_FIELD`, and `UUID_FIELDS` structural mappings each, then
`P4_FDE_MANIFEST_UUID_FIELD_ROLE_FIXED_CAPTURED`. Only a source column named and structurally mapped
to a UUID can later be treated as the canonical lesson ID.

**Stop condition:** if the checkout is dirty, the migration object is absent, structural mapping
stops, or output contains non-structural content, stop there. Do not widen source output, fetch,
pull, switch branches, edit files, run Node/npm/tests, inspect configuration/environment, or access
database/cloud/service.

### S3e outcome, S3f boundary breach, and S3g — pinned mapping capture (authorized, no mutation)

S3e preserved all 72 FDE sentinels but stopped before role output because its ordinary
`INSERT ... VALUES` parser was not safe for the migration's PostgreSQL dollar-quoted fields. S3f
then violated the output boundary by semicolon-scanning without first masking `$FDEL$...$FDEL$`
learner-content literals. **S3f is permanently retired and its output is not evidence.** Do not
rerun S3d, S3e, S3f, or any broad source-dump/parser command.

The first S3g run stopped safely with `reason=CHAPTER_LITERAL_CARDINALITY` before outputting any
mapping or source content. Its lexer/masking boundary held, but broad chapter-pattern scanning inside
a valid FDE JSON document is not a canonical field read. The JSON-field correction then stopped with `reason=FDE_DOCUMENT_COUNT`; its replacement
classifier was too strict because it required an additional `kind` field instead of using the
already-established canonical top-level chapter field. Neither stop establishes a UUID mapping or
authorizes implementation.

The active corrected S3g below keeps the all-dollar-literal mask and identifies an FDE document only
as a masked **dollar-quoted JSON object** with one valid top-level `chapter_id` in the established
FDE namespace. It never uses delimiter labels, incidental chapter-like text, `kind`, JSON, or other
source text as output. Its first two output markers include revision `TOP_LEVEL_CHAPTER_V3`, so a
future bounded stop can prove the active parser version without revealing source data.

A prior report described a separate P4 worktree and two uncommitted implementation files created on
the strength of the retired S3f result. That reported `4/4` local static-test result is **not P4
evidence** and must not be committed, pushed, reviewed, or used as a manifest. The subsequent
metadata-only diagnostic confirmed that worktree is already clean at the pinned baseline
(`tracked_entries=0`, `untracked_entries=0`, and both reported files absent); no cleanup mutation
occurred. S3g below is the sole permitted next source action.

**Machine / terminal:** Founder Mac, a fresh non-production Terminal window; do not use an AWS,
RDS, `psql`, Docker, or service terminal.

**Checkout / directory:** the existing `academy-platform-p4-fde-manifest` worktree only after its
two unauthorized untracked files have been removed. Never alter the active P3 checkout:

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform-p4-fde-manifest'
```

**Precondition disposition:** a metadata-only diagnostic has confirmed this worktree is already at
`d94db1163126ba3264be053defe405b1e4b72519`, has no tracked or untracked entries, and has neither
reported implementation file. Do **not** rerun the earlier cleanup command; there is nothing to
delete. If the worktree stops being clean before S3g, stop rather than altering it.

**Purpose:** read exactly one pinned Git object through file descriptor 3. The Python program masks
*every* PostgreSQL dollar-quoted literal and ordinary single-quoted literal before statement or tuple
parsing. It retains literal values only in process memory for cardinality/UUID comparisons and prints
only allowed structural counts and the 36 chapter-ID/`lessons.id` UUID mappings. It never prints SQL,
JSON, titles, frontmatter, learner content, source text, configuration, environment data, or a
traceback.

```zsh
baseline='d94db1163126ba3264be053defe405b1e4b72519'
migration='supabase/migrations/20261113160000_fde_learner_content_pack.sql'
current_branch="$(git branch --show-current 2>/dev/null)"
current_status="$(git status --porcelain 2>/dev/null)"

if [ -n "$current_branch" ] \
  && [ -z "$current_status" ] \
  && git cat-file -e "${baseline}:${migration}" 2>/dev/null; then
  python3 - "$current_branch" 3< <(git show "${baseline}:${migration}") <<'PY'
import hashlib
import json
import os
import re
import sys

BASELINE = 'd94db1163126ba3264be053defe405b1e4b72519'
CHAPTER = re.compile(r'(?<![A-Z0-9])F[1-5]\.[1-3]\.[1-3](?![0-9])')
UUID = re.compile(r'[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}')
TOKEN = re.compile(r'__P\d{6}__')
DOLLAR = re.compile(r'\$(?:[A-Za-z_][A-Za-z_0-9]*)?\$')
HEADER = re.compile(
    r'\binsert\s+into\s+(?:[A-Za-z_][A-Za-z_0-9]*\.)?lessons\s*\(([^)]*)\)\s*values\b',
    re.IGNORECASE | re.DOTALL,
)
WHERE_ID = re.compile(
    r'\bwhere\s+(?:[A-Za-z_][A-Za-z_0-9]*\.)?id\s*=\s*(__P\d{6}__)(?:\s*::\s*uuid)?',
    re.IGNORECASE,
)
class Stop(Exception):
    pass

def require(condition, reason):
    if not condition:
        raise Stop(reason)

def mask_literals(source):
    literals, output, index = {}, [], 0
    def store(kind, tag, value):
        token = f'__P{len(literals):06d}__'
        literals[token] = (kind, tag, value)
        output.append(token)
    while index < len(source):
        if source.startswith('--', index):
            end = source.find('\n', index)
            if end == -1:
                output.append(' ')
                break
            output.append('\n')
            index = end + 1
            continue
        if source.startswith('/*', index):
            end = source.find('*/', index + 2)
            require(end != -1, 'UNTERMINATED_COMMENT')
            output.append(' ')
            index = end + 2
            continue
        if source[index] == "'":
            start = index
            index += 1
            while index < len(source):
                if source[index] == "'":
                    if index + 1 < len(source) and source[index + 1] == "'":
                        index += 2
                    else:
                        index += 1
                        break
                else:
                    index += 1
            require(index <= len(source) and source[index - 1] == "'", 'UNTERMINATED_SINGLE_LITERAL')
            store('single', '', source[start + 1:index - 1].replace("''", "'"))
            continue
        if source[index] == '$':
            opening = DOLLAR.match(source, index)
            if opening is not None:
                delimiter = opening.group(0)
                end = source.find(delimiter, opening.end())
                require(end != -1, 'UNTERMINATED_DOLLAR_LITERAL')
                store('dollar', delimiter, source[opening.end():end])
                index = end + len(delimiter)
                continue
        output.append(source[index])
        index += 1
    return ''.join(output), literals

def fde_chapter(value):
    try:
        document = json.loads(value)
    except (TypeError, json.JSONDecodeError):
        return None
    if not isinstance(document, dict):
        return None
    chapter_id = document.get('chapter_id')
    if not isinstance(chapter_id, str) or CHAPTER.fullmatch(chapter_id) is None:
        return None
    return chapter_id

def fields(tuple_text):
    result, start, depth = [], 0, 0
    for index, char in enumerate(tuple_text):
        if char == '(':
            depth += 1
        elif char == ')':
            depth -= 1
            require(depth >= 0, 'TUPLE_PARENTHESIS')
        elif char == ',' and depth == 0:
            result.append(tuple_text[start:index].strip())
            start = index + 1
    require(depth == 0, 'TUPLE_PARENTHESIS')
    result.append(tuple_text[start:].strip())
    return result

def value_tuples(tail):
    result, index, length = [], 0, len(tail)
    while True:
        while index < length and tail[index].isspace():
            index += 1
        if index >= length or tail[index] != '(':
            break
        start, index, depth = index + 1, index + 1, 1
        while index < length and depth:
            if tail[index] == '(':
                depth += 1
            elif tail[index] == ')':
                depth -= 1
            index += 1
        require(depth == 0, 'VALUES_TUPLE_UNTERMINATED')
        result.append(tail[start:index - 1])
        while index < length and tail[index].isspace():
            index += 1
        if index < length and tail[index] == ',':
            index += 1
            continue
        break
    return result

def token_value(token, literals):
    require(token in literals, 'UNKNOWN_LITERAL_TOKEN')
    return literals[token][2]

def only_uuid(field, literals):
    tokens = TOKEN.findall(field)
    require(len(tokens) == 1, 'LESSON_ID_LITERAL_CARDINALITY')
    value = token_value(tokens[0], literals)
    require(UUID.fullmatch(value) is not None, 'LESSON_ID_NOT_UUID')
    return value

def fde_tokens(field, literals):
    result = []
    for token in TOKEN.findall(field):
        kind, _tag, value = literals[token]
        if kind != 'dollar':
            continue
        chapter_id = fde_chapter(value)
        if chapter_id is not None:
            result.append((token, chapter_id))
    return result

def fde_chapter_from_field(field, literals):
    matches = fde_tokens(field, literals)
    require(len(matches) == 1, 'FRONTMATTER_FDE_CARDINALITY')
    return matches[0][1]

def has_dollar_literal(field, literals):
    return any(literals[token][0] == 'dollar' for token in TOKEN.findall(field))

def key(chapter_id):
    return tuple(int(part) for part in chapter_id[1:].split('.'))

def main():
    print('P4_FDE_MANIFEST_S3G_BEGIN')
    print('P4_FDE_MANIFEST_S3G_PARSER_REVISION=TOP_LEVEL_CHAPTER_V3')
    source = os.fdopen(3, encoding='utf-8').read()
    masked, literals = mask_literals(source)
    documents = {}
    for kind, _tag, value in literals.values():
        if kind != 'dollar':
            continue
        chapter_id = fde_chapter(value)
        if chapter_id is not None:
            documents.setdefault(chapter_id, []).append(hashlib.sha256(value.encode()).hexdigest())
    require(sum(len(values) for values in documents.values()) == 72, 'FDE_DOCUMENT_COUNT')
    require(len(documents) == 36, 'UNIQUE_CHAPTER_COUNT')
    require(all(len(values) == 2 and len(set(values)) == 1 for values in documents.values()), 'FDE_DUPLICATE_PAIRING')

    mappings, assertions = {}, {}
    for statement in masked.split(';'):
        header = HEADER.search(statement)
        if header is not None:
            columns = tuple(part.strip().strip('"').lower() for part in header.group(1).split(','))
            require(len(columns) == len(set(columns)), 'LESSONS_DUPLICATE_COLUMNS')
            require(columns and columns[0] == 'id', 'LESSONS_ID_COLUMN_POSITION')
            require('frontmatter' in columns and 'learner_content' in columns, 'LESSONS_COLUMN_STRUCTURE')
            frontmatter_index = columns.index('frontmatter')
            learner_content_index = columns.index('learner_content')
            for tuple_text in value_tuples(statement[header.end():]):
                row = fields(tuple_text)
                if len(row) != len(columns):
                    continue
                fde_matches = fde_tokens(row[frontmatter_index], literals)
                if not fde_matches:
                    continue
                chapter_id = fde_chapter_from_field(row[frontmatter_index], literals)
                require(chapter_id not in mappings, 'DUPLICATE_INSERT_CHAPTER')
                require(has_dollar_literal(row[learner_content_index], literals), 'LEARNER_CONTENT_DOLLAR_MASK')
                mappings[chapter_id] = only_uuid(row[0], literals)
        if re.search(r'frontmatter', statement, re.IGNORECASE):
            where = WHERE_ID.search(statement)
            statement_fde_matches = fde_tokens(statement, literals)
            if where is not None and len(statement_fde_matches) == 1:
                chapter_id = statement_fde_matches[0][1]
                lesson_id = token_value(where.group(1), literals)
                require(UUID.fullmatch(lesson_id) is not None, 'ASSERTION_ID_NOT_UUID')
                require(chapter_id not in assertions, 'DUPLICATE_ASSERTION_CHAPTER')
                assertions[chapter_id] = lesson_id

    require(len(mappings) == 36, 'LESSON_INSERT_COUNT')
    require(set(mappings) == set(documents), 'INSERT_CHAPTER_SET')
    require(len(set(mappings.values())) == 36, 'LESSON_ID_UNIQUENESS')
    require(len(assertions) == 36, 'FRONTMATTER_ASSERTION_COUNT')
    require(assertions == mappings, 'ASSERTION_MAPPING_MISMATCH')

    print(f'BASELINE={BASELINE}')
    print(f'CURRENT_BRANCH={sys.argv[1]}')
    print('FDE_DOCUMENT_COUNT=72')
    print('UNIQUE_CHAPTER_COUNT=36')
    print('LESSON_INSERT_COUNT=36')
    print('FRONTMATTER_ASSERTION_COUNT=36')
    for chapter_id in sorted(mappings, key=key):
        print(f'MAPPING|{chapter_id}|{mappings[chapter_id]}')
    print('P4_FDE_MANIFEST_S3G_CAPTURED')

try:
    main()
except Stop as error:
    print(f'P4_FDE_MANIFEST_S3G_STOP reason={error}')
except Exception:
    print('P4_FDE_MANIFEST_S3G_STOP reason=INTERNAL_PARSER_FAILURE')
PY
else
  printf '%s\n' 'P4_FDE_MANIFEST_S3G_STOP reason=PRECONDITION'
fi

unset baseline migration current_branch current_status
```

**Executed result:** the active revision marker was emitted and the parser stopped at
`P4_FDE_MANIFEST_S3G_STOP reason=FDE_DOCUMENT_COUNT`. It printed no mapping or source content. The
V3 parser is retired and must not be rerun or altered further without a new Founder decision.

**Current stop condition for the historical S3g commands:** they are retired. Do not inspect,
print, copy, or classify learner content; fetch, pull, switch branches, edit files, run Node/npm/tests;
or access database/cloud/service. The sole exception is the one-run `S3g-OC` protocol below.

### S3g-OC — Founder-authorized, single-run OpenCode capture

**Machine / terminal:** Founder Mac, OpenCode launched only in the already-clean
`academy-platform-p4-fde-manifest` worktree at pinned baseline
`d94db1163126ba3264be053defe405b1e4b72519`.

**Authority:** the Founder has granted a narrow exception solely for OpenCode to read this one Git
object in memory:

```text
d94db1163126ba3264be053defe405b1e4b72519:supabase/migrations/20261113160000_fde_learner_content_pack.sql
```

It does **not** authorize OpenCode to read another migration, checkout, configuration/environment,
secret, credential, learner record, service, database, cloud resource, network, CI/workflow, or
any live system. It does not authorize it to create/modify/retain a Platform source file, manifest,
test, worktree, branch, commit, push, pull request, deployment, or migration execution.

**OpenCode instruction — paste exactly:**

```text
Perform exactly one bounded P4 source-only capture. Work only in the clean
academy-platform-p4-fde-manifest worktree at commit
d94db1163126ba3264be053defe405b1e4b72519.

You are authorized to read exactly one Git object, and only by streaming it into an in-memory parser:
d94db1163126ba3264be053defe405b1e4b72519:supabase/migrations/20261113160000_fde_learner_content_pack.sql

Do not open, print, copy, quote, summarize, store, or place the raw SQL, JSON, titles, learner
content, activity content, comments, or any other source value into terminal output, chat, a file,
a diff, or a temporary source-data file. Do not use an interactive file viewer or a command that
prints the object. A temporary parser program may be created only under /tmp, must contain no source
values, and must be deleted before you finish.

Do not access any other file or migration; do not use network, AWS, RDS, Supabase, psql, Docker,
secrets, credentials, configuration/environment, npm, Node, tests, CI, workflows, migrations,
deployment, git checkout/switch/reset/clean/add/commit/push, or any database/service command. Do
not modify any tracked or untracked Platform file.

Write and run one in-memory structural parser. It must mask every PostgreSQL dollar-quoted and
single-quoted literal before semicolon or tuple parsing. It must not infer a lesson UUID from
position, proximity, duplicate order, delimiter labels, or any undocumented JSON field. It may
output a chapter/UUID pair only when both conditions are structurally proven from the pinned object:
1. an explicit `INSERT INTO lessons` source form binds that UUID to the `id` field; and
2. the paired frontmatter assertion/equality source form references that exact UUID through
   `lessons.id`/`WHERE id` for the same top-level valid FDE `chapter_id`.

Before emitting a capture, verify 72 FDE frontmatter documents form 36 byte-identical chapter pairs,
36 unique valid chapter IDs, 36 unique explicit lesson IDs, and 36 matching assertion IDs. Do not
rely on the failed S3g tag, kind, or broad-regex classifier assumptions; derive the actual committed
source structure internally without exposing it.

The final terminal output must be exactly one of these two safe forms, with no progress logs,
tracebacks, SQL, JSON, raw content, titles, or prose:

Success:
P4_FDE_MANIFEST_OPENCODE_BEGIN
BASELINE=d94db1163126ba3264be053defe405b1e4b72519
FDE_DOCUMENT_COUNT=72
UNIQUE_CHAPTER_COUNT=36
LESSON_INSERT_COUNT=36
FRONTMATTER_ASSERTION_COUNT=36
MAPPING|F1.1.1|uuid  (exactly 36 real rows)
P4_FDE_MANIFEST_OPENCODE_CAPTURED

Stop:
P4_FDE_MANIFEST_OPENCODE_STOP reason=SAFE_STRUCTURAL_REASON

After the one capture or stop marker, delete the parser program if one was created. Do not implement
a manifest or test, and do not make any Platform/Git mutation.
```

**Executed result:** `P4_FDE_MANIFEST_OPENCODE_CAPTURED` returned exactly the required structural
counts and 36 chapter-ID/explicit-`lessons.id` mappings. Arena independently verified the baseline,
cardinality, chapter-ID/UUID formats, uniqueness, expected 6/9/6/6/9 foundation distribution, and
canonical mapping digest:

```text
P4_FDE_OPENCODE_CAPTURE_STRUCTURAL_VERIFICATION_PASS
P4_FDE_OPENCODE_MAPPING_SHA256=2df177c2cd99f5cb107539da7594c93e24e1608dab015f836ae3795b4bdfb38a
```

The migration-read exception is consumed. The capture proves only committed-source structural
identity; it does not create assessment content or a P4 `PASS`.

## 4. Authorized two-file source-only implementation

OpenCode may now create **only** these new files in the same clean P4 worktree:

- `contracts/fde/lesson-universe.mjs`; and
- `contracts/fde/lesson-universe.test.mjs`.

It may not read the migration or any other source object during this implementation. It may use only
the already-captured 36 mapping rows from its immediately preceding `S3g-OC` output and the canonical
SHA-256 above. If those rows are unavailable in its context or do not reproduce that digest, it must
stop without reading the migration or changing a file.

`lesson-universe.mjs` must export one immutable array of exactly 36 plain objects, each having exactly
`chapterId` and `lessonId`. It must have no imports, no module/title/content field, no assessment
field, and no executable behavior beyond the immutable metadata export.

`lesson-universe.test.mjs` must use only Node built-ins and local static reads at **Founder test
time**. It must not log source text. It must prove the manifest's exact mapping digest, shape,
uniqueness, and UUID/chapter format; then parse the local migration safely enough to prove the 72
frontmatter documents form the captured 36 duplicate chapter pairs, the explicit `lessons.id` insert
values match the manifest, and the 36 matching frontmatter assertions use those same IDs. It may
name structural field identifiers only; it must not embed or print source/learner/assessment content.

**OpenCode implementation instruction — paste exactly:**

```text
Implement only contracts/fde/lesson-universe.mjs and
contracts/fde/lesson-universe.test.mjs in the clean
academy-platform-p4-fde-manifest worktree.

Use exactly the 36 chapterId/lessonId rows from your immediately preceding successful S3g-OC capture.
Before writing, serialize them in capture order as chapterId|lessonId followed by a newline per row
and verify SHA-256 equals:
2df177c2cd99f5cb107539da7594c93e24e1608dab015f836ae3795b4bdfb38a
If the prior rows are unavailable or the digest differs, STOP without reading any migration or
creating/modifying a file.

Create no other file. Do not read a migration or any other source object. Do not run the test. Do not
access network, AWS, RDS, Supabase, psql, Docker, secrets, credentials, configuration/environment,
CI/workflows, database/service, npm, migration/deployment command, or Git mutation command. Do not
create a branch/worktree, commit, push, or pull request.

lesson-universe.mjs must export an immutable array of exactly 36 plain objects with exactly chapterId
and lessonId fields. It must have no imports and no module/title/content/assessment fields.

lesson-universe.test.mjs must use only node:test, node:assert/strict, node:fs, and node:crypto. It
must validate the manifest mapping digest, shape, uniqueness, and formats. It must contain a
content-safe local static parser for the migration that will run later only under the Founder-owned
node --test command: it must not print or embed raw migration/learner/assessment text, but must prove
72 FDE frontmatter documents form 36 byte-identical chapter pairs, their explicit lessons.id insert
values match the manifest, and their 36 frontmatter assertions reference those exact lesson IDs.

Do not run any command after writing. Return only: the two changed paths, their SHA-256 hashes, and
P4_FDE_MANIFEST_IMPLEMENTATION_DRAFTED. Do not return a diff or file contents.
```

**Draft result:** OpenCode created the two authorized paths and reported the expected draft marker.
The reported file hashes are:

```text
contracts/fde/lesson-universe.mjs bd7a390012fbb475c85ac30ad83b06a1d8f0da8f7bba9519527ca081cfbfa424
contracts/fde/lesson-universe.test.mjs d48e190815156d68a98c1f79c04100365b88d8f597d46a525efd2ac7867a7e66
P4_FDE_MANIFEST_IMPLEMENTATION_DRAFTED
```

OpenCode additionally displayed its file contents despite the no-diff instruction. The displayed
material contained only the permitted manifest identities and static-parser code—no raw migration,
learner, assessment, configuration, or secret value—but that output-protocol deviation is recorded.
Do not ask it to display the files again.

**Founder test command:** run this only when the worktree is pinned and contains exactly the two
reported untracked files. It proves source consistency locally; it is not an OpenCode action.

```zsh
baseline='d94db1163126ba3264be053defe405b1e4b72519'
expected_status=$'?? contracts/fde/lesson-universe.mjs\n?? contracts/fde/lesson-universe.test.mjs'
worktree_status="$(git status --porcelain --untracked-files=all 2>/dev/null)"

if [ "$(git rev-parse HEAD 2>/dev/null)" = "$baseline" ] \
  && [ "$worktree_status" = "$expected_status" ]; then
  node --test contracts/fde/lesson-universe.test.mjs
else
  printf '%s\n' 'P4_FDE_MANIFEST_STATIC_TEST_STOP'
fi

unset baseline expected_status worktree_status
```

**Executed result:** the guarded command passed both static tests (`pass 2`, `fail 0`) in
177.771749 ms. The precondition guard therefore also established the pinned baseline and exact
two-file worktree state before Node read the local committed migration text. No application/runtime,
database, cloud, configuration, or service action occurred.

### Founder source-preservation commit and push

**Machine / terminal:** Founder Mac, same clean P4 worktree after the passing static test.

**Purpose:** commit and push exactly the verified two-file source-control delta to the existing
`feat/p4-fde-lesson-universe-manifest` branch. This is a reviewable source change only; it is not a
deployment, migration, runtime, or production mutation.

```zsh
baseline='d94db1163126ba3264be053defe405b1e4b72519'
expected_branch='feat/p4-fde-lesson-universe-manifest'
expected_status=$'?? contracts/fde/lesson-universe.mjs\n?? contracts/fde/lesson-universe.test.mjs'
worktree_status="$(git status --porcelain --untracked-files=all 2>/dev/null)"
current_branch="$(git branch --show-current 2>/dev/null)"

if [ "$(git rev-parse HEAD 2>/dev/null)" = "$baseline" ] \
  && [ "$current_branch" = "$expected_branch" ] \
  && [ "$worktree_status" = "$expected_status" ]; then
  git add contracts/fde/lesson-universe.mjs contracts/fde/lesson-universe.test.mjs
  git diff --cached --check
  if [ "$?" -eq 0 ]; then
    if git commit -m 'feat(academy): add FDE lesson universe manifest'; then
      if git push -u origin "$current_branch"; then
        printf '%s\n' 'P4_FDE_MANIFEST_SOURCE_PUSHED'
      else
        printf '%s\n' 'P4_FDE_MANIFEST_SOURCE_COMMIT_STOP'
      fi
    else
      printf '%s\n' 'P4_FDE_MANIFEST_SOURCE_COMMIT_STOP'
    fi
  else
    printf '%s\n' 'P4_FDE_MANIFEST_SOURCE_COMMIT_STOP'
  fi
else
  printf '%s\n' 'P4_FDE_MANIFEST_SOURCE_COMMIT_STOP'
fi

unset baseline expected_branch expected_status worktree_status current_branch
```

**Executed result:** `854770e feat(academy): add FDE lesson universe manifest` committed exactly
the two verified files (422 inserted lines) and pushed the new
`origin/feat/p4-fde-lesson-universe-manifest` branch. The worktree now tracks that remote branch.

### Founder pull-request preservation

**Machine / terminal:** Founder GitHub browser session, using the PR URL printed by the successful
push:

```text
https://github.com/quintt-ai/academy-platform/pull/new/feat/p4-fde-lesson-universe-manifest
```

**Purpose:** open a reviewable source-only PR from
`feat/p4-fde-lesson-universe-manifest` into `main`. Arena's GitHub CLI could not resolve the private
Academy Platform repository, so it cannot create this PR on the Founder's behalf from the Vault
workspace. Do not reconnect or expose credentials in response to this record.

**Title:**

```text
feat(academy): add FDE lesson universe manifest
```

**Body:**

```text
## Scope
- Adds an immutable 36-pair FDE chapter-to-lessons.id manifest.
- Adds an isolated Node static source-consistency test.

## Structural evidence
- Pinned learner-content baseline: d94db1163126ba3264be053defe405b1e4b72519
- Source capture: 72 FDE documents, 36 canonical chapters, 36 explicit lesson inserts, and 36 matching frontmatter assertions.
- Canonical mapping SHA-256: 2df177c2cd99f5cb107539da7594c93e24e1608dab015f836ae3795b4bdfb38a
- Founder static test: pass 2, fail 0.

## Boundaries
No migration, schema, API/frontend, runtime, cloud, database, configuration, CI, deployment, assessment item, answer-key, score, or learner-content change is included.

## P4 status
This source control does not complete P4. Founder- and named-SME-approved FDE assessment content remains blocked.
```

**Executed result:** Academy Platform PR [#23](https://github.com/quintt-ai/academy-platform/pull/23)
is open with base `main`, head `feat/p4-fde-lesson-universe-manifest`, one commit (`854770e`), two
changed files (422 additions), no conflicts, zero conversation/review comments, and one successful
`Academy Platform CI / build-and-test (pull_request)` check (run `44133944143`, 27 seconds).

**Executed disposition:** the Founder approved normal merge of PR #23. Arena executed the required
`gh pr merge 23 --repo quintt-ai/academy-platform --merge` command, but its GitHub connection
returned a repository-resolution error. The Founder then completed the approved browser merge; PR #23
is successfully merged and closed at verified main commit `0845f41`, with parents `33794c9` and
`854770e`. Do not retry Arena `gh` in this lane until its GitHub repository access is reconnected.

**Mainline result:** the two-file manifest/static-test source control is `IMPLEMENTED_MAIN` at
`0845f41`. Do not delete the source branch, dispatch CI, or perform any
deployment/runtime/database/cloud action under this result.

A passing static test establishes source-consistency control only. It does not establish assessment
content coverage, answer-key isolation at runtime, P4 `PASS`, P3 resolution, G1 `PASS`, deployment,
or production readiness.

## 5. Current disposition

```text
P4_FDE_LESSON_UNIVERSE_MANIFEST: IMPLEMENTED_MAIN AT 0845f41
P4_ASSESSMENT_CONTENT: BLOCKED — FOUNDER AND NAMED SME APPROVAL REQUIRED
P4: BLOCKED — NOT PASS
G1: BLOCKED — P3, P4, P5
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Founder-directed automatic tracker progression records the next P4 safe source-only preflight. It is limited to FDE learner-content identity and test-layout capture; it neither invents assessment content nor authorizes an implementation, runtime, database, cloud, CI, deployment, or P4 completion. |
| v1.0 | 2026-11-13 | S1 correctly stopped at the active P3 Platform feature branch before any source read or mutation. S1b uses the already-inventoried local Git baseline object only, avoiding a branch switch, fetch, configuration read, test, or P3 working-tree change. |
| v1.0 | 2026-11-13 | S1b passed at pinned baseline `d94db116`: the learner-content source and generic Node contract-test layout were captured while the P3 checkout remained unchanged. The initial output does not enumerate all 36 pairs or establish any assessment content; S2 is limited to the existing contracts package/module/test style before any manifest path is proposed. |
| v1.0 | 2026-11-13 | S2 passed: existing analytics contracts demonstrate an isolated Node built-in static-test style, while the package exposes only unrelated OpenAPI build/conformance scripts. P4 will not modify or run either. S3 emits only bounded identity metadata from the pinned FDE migration before any separate `contracts/fde/` manifest/test pair is specified. |
| v1.0 | 2026-11-13 | S3 stopped correctly at 72 embedded FDE documents, so it emitted no identity rows and establishes no 36-pair manifest. S3b classifies only duplicate metadata and SHA-256 equality across the proposed 36 chapter pairs; it remains source-only and authorizes no manifest/test edit. |
| v1.0 | 2026-11-13 | S3b passed: 72 documents form exactly 36 byte-identical, two-document `fde-chapter` pairs. The JSON supplies no lesson ID and each pair has three ambiguous preceding UUID candidates. S3c captures only their relative positions; it does not infer a lesson UUID or authorize a source edit. |
| v1.0 | 2026-11-13 | S3c passed: the same per-chapter proximity pattern is present across the 36 canonical pairs, but it does not prove any UUID role. S3d emits only masked SQL table/column structure and UUID-to-column field mappings before any canonical lesson-ID rule or manifest edit is authorized. |
| v1.0 | 2026-11-13 | S3d stopped safely before role output because its generic SQL literal masker crossed 52 FDE sentinels (`72` documents / `20` markers). S3e corrects only that parser boundary by masking each sentinel-delimited SQL segment separately; it does not reopen/widen source access or authorize an edit. |
| v1.0 | 2026-11-13 | S3e preserved all 72 sentinels but correctly stopped because no FDE document is inside the ordinary `INSERT ... VALUES` tuple shape. S3f captures only capped, literal-masked statement structures and occurrence counts to identify the actual source construct before any UUID mapping or manifest/test edit is authorized. |
| v1.0 | 2026-11-13 | S3f breached its own output boundary by failing to mask `FDEL` learner-content blocks. It is permanently retired; its output is not copied into this record. |
| v1.0 | 2026-11-13 | Correction: S3f's unsafe capture cannot establish a canonical mapping or authorize implementation. A reported uncommitted two-file worktree implementation and its local `4/4` test result are not P4 evidence. S3g is the sole next permitted source action: it masks all dollar-quoted literals before statement/tuple parsing and emits only structural 36 chapter-ID/explicit-`lessons.id` mappings plus counts, or a bounded stop marker. |
| v1.0 | 2026-11-13 | The prior guarded cleanup correctly stopped. A follow-up metadata-only diagnostic confirmed the P4 worktree HEAD is pinned, has zero tracked/untracked entries, and neither reported implementation file exists. No source cleanup mutation occurred; the worktree is now an eligible clean location for S3g. |
| v1.0 | 2026-11-13 | The first S3g run stopped at `CHAPTER_LITERAL_CARDINALITY` without emitting source content or mappings. The all-dollar-literal mask remains the correct boundary, but broad regex scanning is replaced with a top-level JSON `chapter_id` field read. Only this corrected S3g rerun is authorized; no implementation is authorized. |
| v1.0 | 2026-11-13 | The JSON-field S3g revision stopped at `FDE_DOCUMENT_COUNT` without outputting source content or mappings. Its additional `kind` classifier was too strict. The active correction identifies masked dollar-quoted JSON documents solely by valid top-level FDE `chapter_id`, retains the same pinned-object/output-safety boundaries, and emits `TOP_LEVEL_CHAPTER_V3` before any bounded result. |
| v1.0 | 2026-11-13 | `TOP_LEVEL_CHAPTER_V3` executed and again stopped at `FDE_DOCUMENT_COUNT` without outputting a mapping or content. Repeated speculative parser changes are retired. Further capture requires a new Founder decision. OpenCode remains prohibited from migration access unless the Founder records a narrow exception with output, storage, and no-mutation limits. |
| v1.0 | 2026-11-13 | Founder selected the narrow OpenCode migration-read exception. `S3g-OC` authorizes one in-memory read of only the pinned FDE migration object in the clean P4 worktree, with strict no-content-output/storage, no-mutation, no-environment/service/cloud/network, and no-manifest/test boundaries. It must return one safe capture or safe stop marker. |
| v1.0 | 2026-11-13 | `S3g-OC` captured all 72 documents, 36 canonical chapters, 36 explicit lesson inserts, 36 matching assertions, and 36 chapter-to-`lessons.id` mappings. Arena independently validated cardinality, formats, uniqueness, foundation distribution, and canonical mapping digest `2df177c2cd99f5cb107539da7594c93e24e1608dab015f836ae3795b4bdfb38a`. The migration-read exception is consumed; only the two-file implementation is now authorized. |
| v1.0 | 2026-11-13 | OpenCode drafted only the authorized manifest/test pair at reported hashes `bd7a390012fbb475c85ac30ad83b06a1d8f0da8f7bba9519527ca081cfbfa424` and `d48e190815156d68a98c1f79c04100365b88d8f597d46a525efd2ac7867a7e66`. It displayed code despite the no-diff output instruction; no raw source/learner/assessment/configuration/secret value was reported. The only active action is the guarded Founder static test. |
| v1.0 | 2026-11-13 | The guarded Founder Node static test passed 2/2 (`fail 0`) in 177.771749 ms. The active next action is a guarded two-file source commit/push on the existing P4 branch; no PR, deployment, migration, runtime, database, cloud, configuration, or P4 completion is authorized by this result. |
| v1.0 | 2026-11-13 | The guarded source preservation completed: `854770e` commits exactly the two verified files and is pushed to `origin/feat/p4-fde-lesson-universe-manifest`. Founder PR preservation is active; no merge/auto-merge, CI dispatch, deployment, or P4 completion is authorized. |
| v1.0 | 2026-11-13 | Academy Platform PR #23 is open against `main` with the verified two-file/422-addition delta, zero review comments, no conflict, and successful automatic `build-and-test` check run `44133944143`. Mainline merge is awaiting explicit Founder review/merge disposition; this PR does not resolve the assessment/SME blocker or P4. |
| v1.0 | 2026-11-13 | Founder approved normal merge of PR #23. Arena executed the required `gh pr merge` command, but its GitHub connection could not resolve the private Academy Platform repository and no merge occurred. The approved browser-session merge is active; no auto-merge, CI dispatch, deployment, database, cloud, or P4 completion action is authorized. |
| v1.0 | 2026-11-13 | Founder browser reports PR #23 successfully merged and closed. The exact mainline merge SHA is not in the receipt, and Arena cannot query the private repository through its current GitHub connection. Mainline source receipt remains incomplete pending SHA-only browser capture; the source branch is retained pending that evidence. |
| v1.0 | 2026-11-13 | Founder browser captured verified main merge commit `0845f41`, with parents `33794c9` and `854770e`: “Merge pull request #23 from quintt-ai/feat/p4-fde-lesson-universe-manifest.” The two-file P4 lesson-universe source control is `IMPLEMENTED_MAIN`; the distinct approved assessment/SME-content requirement keeps P4 blocked. |
