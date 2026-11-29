#!/usr/bin/env python3
"""Refresh keyword-assisted decision topic maps from the authoritative PMO index."""
from pathlib import Path
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parent
MASTER = ROOT.parents[1] / '00_PMO-and-Control/04_Decisions-and-Trace/academy-pmo-master-index-v0.1.md'
CATEGORIES = ROOT / '01_Topic-Categories'
START = '<!-- DECISION-IDS:START -->'
END = '<!-- DECISION-IDS:END -->'
# Search decision wording only, not the commentary column. Topic overlap is intentional.
TOPICS = {
    '01-identity-and-access': ('Identity and access', r'\b(identity|identities|email|account|sign.in|authenticat\w*|authori[sz]\w*|permission\w*|access|verification|verif\w*|password|login|credentials?)\b'),
    '02-organisations-seats-and-payments': ('Organisations, seats and payments', r'\b(organi[sz]ation\w*|b2b|b2c|sponsor\w*|seat\w*|invitation\w*|invit\w*|credit\w*|pay\w*|pricing|price\w*|discount\w*|purchase\w*|billing|invoice\w*|quote\w*|commercial|entitlement\w*)\b'),
    '03-programmes-learning-and-content': ('Programmes, learning and content', r'\b(programme\w*|curricul\w*|lesson\w*|learn\w*|study|studies|teaching|education\w*|content|audio|scripts?|tutor\w*|course\w*|scenario\w*|f1.f5|activity|activities)\b'),
    '04-assessment-faculty-and-certificates': ('Assessment, faculty and certificates', r'\b(assess\w*|faculty|fqp|qualif\w*|certificate\w*|certification|exam\w*|submission\w*|reviewer\w*|professional review|evidence|misconduct|challenge|reassessment)\b'),
    '05-personas-tools-and-coordination': ('Personas, tools and coordination', r'\b(persona\w*|agent\w*|nex\w*|orbi\w*|pris\w*|lumi\w*|masterpod|handoff\w*|tool\w*|delegat\w*|model\w*|workforce|ai)\b'),
    '06-privacy-governance-and-safety': ('Privacy, governance and safety', r'\b(privacy|consent|governance|ethic\w*|safety|security|sensitive|incident\w*|retention|delet\w*|trace\w*|audit\w*|denial\w*|denied|kill.switch|pause\w*|risks?|disclosure\w*|compliance|protect\w*)\b'),
    '07-support-experience-and-accessibility': ('Support, experience and accessibility', r'\b(support\w*|experience\w*|onboarding|home|accessib\w*|reminder\w*|notifications?|notic\w*|messag\w*|communication\w*|human route|outage\w*|unavailable|continuity|escalat\w*)\b'),
    '08-architecture-data-and-infrastructure': ('Architecture, data and infrastructure', r'\b(architect\w*|database\w*|data\b|postgres\w*|aws|infrastructure|backup\w*|restor\w*|migration|deploy\w*|storage|provider\w*|platform\w*|systems?|components?|retrieval|integration\w*|technical|contract\w*)\b'),
    '09-pmo-authoring-approval-and-readiness': ('PMO, authoring, approvals and readiness', r'\b(pmo|founder approved|approval\w*|approved|authoring|draft\w*|decision\w*|trace\w*|amendment\w*|gap\w*|specification\w*|requirements?|review\w*|release\w*|readiness|test\w*|gate\w*|sprints?|development|vault|reorgani[sz]\w*)\b'),
}


def decisions():
    rows = {}
    for line in MASTER.read_text(encoding='utf-8').splitlines():
        if not re.match(r'^\| D-\d{3} \|', line):
            continue
        protected = re.sub(r'\[\[([^\]]+)\]\]', lambda m: m.group(0).replace('|', '\uE000'), line)
        cells = protected.split('|')
        if len(cells) < 6 or not re.fullmatch(r'D-\d{3}', cells[1].strip()):
            raise ValueError('Malformed decision row: ' + line[:120])
        ident = int(cells[1].strip()[2:])
        if ident in rows:
            raise ValueError(f'Duplicate decision D-{ident:03d}')
        rows[ident] = cells[3].replace('\uE000', '|').strip()
    if not rows or sorted(rows) != list(range(1, max(rows) + 1)):
        raise ValueError('Decision IDs not consecutive; review master index')
    return rows


def trace_file(n):
    for file in sorted((ROOT / '02_Trace-Batches').glob('academy-decision-trace-batch-*-v1.0.md')):
        match = re.search(r'batch-(\d+)-(\d+)-v1\.0', file.name)
        if match and int(match.group(1)) <= n <= int(match.group(2)):
            return file
    return None


def generated(ids, rows):
    latest = max(rows)
    out = [START, '', f'**Candidate matches:** {len(ids)}; indexed master decisions D-001–{latest:03d}. Previews are truncated quotations, not complete decisions; search the master index for each ID to read its full wording and context.', '']
    groups = {}
    for n in ids:
        f = trace_file(n)
        key = f.stem if f else None
        groups.setdefault(key, []).append(n)
    if not groups:
        out.append('No keyword matches in this snapshot.')
    for key, ns in groups.items():
        heading = f'[[{key}|D-{key.split("batch-")[1].split("-v1.0")[0]} trace]]' if key else '**No trace batch located** (not evidence of no other trace; check current records)'
        out.extend([f'#### {heading}', ''])
        for n in ns:
            preview = re.sub(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', lambda m: m.group(2) or m.group(1), rows[n])
            preview = re.sub(r'\s+', ' ', preview).strip()
            if len(preview) > 115:
                preview = preview[:112].rsplit(' ', 1)[0] + '…'
            out.append(f'- **D-{n:03d}** — {preview}')
        out.append('')
    out += ['', END]
    return '\n'.join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    try:
        rows = decisions()
        compiled = {key: re.compile(expr, re.I) for key, (_, expr) in TOPICS.items()}
        matches = {key: [i for i, wording in rows.items() if pat.search(wording)] for key, pat in compiled.items()}
        matched = {i for ids in matches.values() for i in ids}
        matches['10-unclassified'] = [i for i in rows if i not in matched]
        stale = []
        changes = []
        for key, ids in matches.items():
            path = CATEGORIES / ('academy-decision-topic-' + key + '-v0.1.md')
            text = path.read_text(encoding='utf-8')
            if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
                raise ValueError(f'Invalid markers: {path}')
            pre, rest = text.split(START, 1)
            _, post = rest.split(END, 1)
            new = pre + generated(ids, rows) + post
            if new != text:
                stale.append(path.name)
                changes.append((path, new))
        if args.check and stale:
            print('Stale topic maps: ' + ', '.join(stale), file=sys.stderr)
            return 1
        for path, content in changes:
            path.write_text(content, encoding='utf-8')
        print(f'Topic maps current through D-{max(rows):03d}; {len(matched)} matched at least one topic; {len(matches["10-unclassified"])} unclassified.')
        return 0
    except (OSError, ValueError, IndexError) as error:
        print(f'Cannot refresh topic maps: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
