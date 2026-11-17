---
title: "BUILD-QA-G1-P4 — FDE lesson-universe manifest"
type: build-packet
status: implementation-contract-authorized-output-boundary-stop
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
inventory's already-identified safe slice, this packet authorizes **only** the source-only preflight
for a Platform FDE lesson-universe manifest and static consistency test.

The purpose is to create a reviewable control over the existing committed 36-lesson FDE universe.
It must not create or infer assessment questions, answer keys, source quotes, scoring, passing
criteria, learner answers, or validator/SME approval. It does not close P4.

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

### S3e outcome and S3f — masked statement-shape capture (authorized, no mutation)

S3e correctly preserved all 72 sentinels (`documents=72`, `markers=72`) but stopped before role
output (`unique_chapters=0`, `resolved=False`). That means the FDE documents are not inside the
ordinary `INSERT INTO (...) VALUES (...)` tuple shape S3d expected. No source content was printed and
no UUID was selected. This is a source-structure finding, not a test, runtime, or database result.

S3f was intended to emit only normalized SQL statement shapes, but it failed to mask the migration's
separate `FDEL` dollar-quoted learner-content delimiter. It therefore displayed course-source text,
violating this packet's output boundary. **Do not rerun S3f or any source-dump/parser command.** No
secret, production, database, cloud, configuration, or learner-record access occurred, but the
terminal output is not further copied into this Vault record. The structural facts already observed
are sufficient for the bounded source contract below.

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
import re
import sys

source = sys.stdin.read()
raw_pattern = re.compile(r"\\$FDEF\\$(.*?)\\$FDEF\\$::jsonb", re.DOTALL)
sanitized = raw_pattern.sub("<FDE_JSON>", source)
uuid_re = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}")
string_re = re.compile(r"\x27(?:\x27\x27|[^\x27])*\x27")
def mask_literal(match):
    value = match.group(0)[1:-1].replace("\x27\x27", "\x27")
    if uuid_re.fullmatch(value):
        return "<UUID>"
    return "<LITERAL>"
masked = "<FDE_JSON>".join(
    string_re.sub(mask_literal, segment)
    for segment in sanitized.split("<FDE_JSON>")
)
markers = list(re.finditer(r"<FDE_JSON>", masked))

shapes = {}
for marker in markers:
    statement_start = masked.rfind(";", 0, marker.start()) + 1
    statement_end = masked.find(";", marker.end())
    if statement_end == -1:
        statement_end = len(masked)
    statement = masked[statement_start:statement_end]
    statement = re.sub(r"--[^\n]*", "", statement)
    statement = re.sub(r"/\\*.*?\\*/", "", statement, flags=re.DOTALL)
    statement = re.sub(r"<UUID:[^>]+>", "<UUID>", statement)
    statement = re.sub(r"\s+", " ", statement).strip()
    digest = hashlib.sha256(statement.encode()).hexdigest()
    shapes.setdefault(digest, {"count": 0, "shape": statement})["count"] += 1

if len(markers) == 72 and sum(entry["count"] for entry in shapes.values()) == 72:
    print("P4_FDE_MANIFEST_STATEMENT_SHAPE_BEGIN")
    print(f"CURRENT_BRANCH={sys.argv[1]}")
    print(f"FDE_DOCUMENT_COUNT={len(markers)}")
    print(f"UNIQUE_STATEMENT_SHAPE_COUNT={len(shapes)}")
    for ordinal, (digest, entry) in enumerate(sorted(shapes.items()), 1):
        print("SHAPE_{:02d}|OCCURRENCES={}|SHA256={}|SQL={}".format(
            ordinal, entry["count"], digest, entry["shape"][:1600]
        ))
    print("P4_FDE_MANIFEST_STATEMENT_SHAPE_CAPTURED")
else:
    print("P4_FDE_MANIFEST_STATEMENT_SHAPE_STOP markers={} shape_occurrences={}".format(
        len(markers), sum(entry["count"] for entry in shapes.values())
    ))
' "$current_branch"
else
  printf '%s\n' 'P4_FDE_MANIFEST_STATEMENT_SHAPE_STOP'
fi

unset baseline current_branch current_status
```

**Expected result:** `FDE_DOCUMENT_COUNT=72`, one or more capped masked structural SQL shapes whose
occurrence counts total 72, followed by `P4_FDE_MANIFEST_STATEMENT_SHAPE_CAPTURED`. No source edit
is authorized by the capture.

**Stop condition:** if the checkout is dirty, the migration object is absent, statement-shape capture
stops, or any unmasked content appears, stop there. Do not widen source output, fetch, pull, switch
branches, edit files, run Node/npm/tests, inspect configuration/environment, or access database/cloud/service.

### S3f outcome — output-boundary breach stopped; source mapping is sufficient

S3f returned its capture marker but violated its stated output boundary because the migration's
`FDEL` dollar-quoted learner-content field was not masked. That command is permanently retired.
This packet records no reproduced course text from that output. The failure does not authorize a
wider audit, re-run, database access, configuration/environment read, or source dump.

The permitted structural observations are sufficient and are now locked:

1. The migration has 36 canonical `chapter_id` values, each represented by one `INSERT INTO lessons`
   frontmatter document and one matching `ASSERT` frontmatter check, for 72 byte-identical FDE JSON
   documents in total.
2. The insert shape explicitly orders `lessons` fields as `id`, `module_id`, `title`, `sequence`,
   `frontmatter`, and `learner_content`.
3. For each chapter, the first UUID in its insert occurrence is therefore the explicit `lessons.id`;
   the immediately following UUID is `module_id`. The matching assertion uses that same lesson UUID
   in `WHERE id = ...`.
4. The 36 first-insert UUID values captured as identity metadata are the canonical lesson IDs. The
   manifest may include only those UUIDs and their paired chapter IDs; it must not include module
   UUIDs, titles, content, activities, questions, keys, scores, quotes, approvals, learner answers,
   or executable code.

## 4. Authorized source-only implementation and proof contract

OpenCode may implement only these new files in a **separate clean Platform worktree** based on pinned
baseline `d94db1163126ba3264be053defe405b1e4b72519`:

- `contracts/fde/lesson-universe.mjs`; and
- `contracts/fde/lesson-universe.test.mjs`.

It must not modify the active P3 checkout or branch, any existing analytics contract/test, the
migration, schemas, item-bank content, API/frontend code, package files, configuration/environment,
workflow/CI code, or a database/cloud resource.

`lesson-universe.mjs` must export one frozen array of exactly 36 plain objects, each with exactly:

```js
{ chapterId: "F1.1.1", lessonId: "uuid" }
```

(with the established 36 real chapter IDs, not that single example). It must have
no imports, no content values, and no executable behaviour beyond exporting immutable metadata.

`lesson-universe.test.mjs` must use only Node built-ins (`node:test`, `node:assert/strict`,
`node:fs`, and `node:crypto` if needed). It must read the committed learner-content migration as
local text only, without logging any source content, and assert:

1. the manifest has exactly 36 unique, valid chapter-ID/UUID pairs with no additional object fields;
2. the migration has exactly 72 FDE JSON documents forming two byte-identical documents per one of
   the 36 chapter IDs;
3. exactly 36 `INSERT INTO lessons` frontmatter rows are present, with the explicit first UUID in
   each row matching the manifest's `lessonId` and its parsed frontmatter `chapter_id` matching the
   manifest's `chapterId`;
4. the companion 36 frontmatter assertions use the same lesson IDs; and
5. the manifest contains none of the prohibited content-bearing fields or values (`answer`, `key`,
   `quote`, `score`, `approval`, `activity`, `learner_content`); the test may name policy terms and
   the literal `learner_content` field only to prove the migration shape, but must never embed or
   print course/assessment content.

After the edit, run **only**:

```zsh
node --test contracts/fde/lesson-universe.test.mjs
```

Do not run `npm`, `contracts` build/conformance scripts, global tests, migrations, Docker, CI,
workflow dispatch, cloud/database/service/configuration commands, or any source-dump/parser command.

A passing static test establishes only source consistency control. It does not establish assessment
content coverage, answer-key isolation at an API/runtime boundary, a P4 `PASS`, P3 resolution, G1
`PASS`, deployment, or production readiness.

## 5. Current disposition

```text
P4_FDE_LESSON_UNIVERSE_MANIFEST: SOURCE OUTPUT BOUNDARY BREACH STOP / TWO-FILE IMPLEMENTATION AUTHORIZED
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
| v1.0 | 2026-11-13 | S3f breached its own output boundary by failing to mask `FDEL` learner-content blocks. It is permanently retired; its output is not copied into this record. The already-observed insert/assert structure is sufficient to lock `lessons.id` as the canonical lesson UUID and authorize only the separate two-file static manifest/test implementation. No global/runtime/database/cloud/configuration/CI action is authorized. |
