#!/usr/bin/env python3
"""BUILD-B2 F1-U1 lesson F1.1.1 bank-ingest: Mastery Bank items -> 05_Assessment-Pack records.

Parses nothing fragile: fields are lifted here verbatim from
02_Apparatus/Assessment-Bank/F1-Mastery-Bank-v1.0.md (§2.1 MCQ-01..06, §2.2 SA-01..02)
and each source_quote is validated by whitespace-normalised containment against the
lesson body bytes (N-60 exact-and-contiguous; the comparator collapses whitespace runs
so markdown hard-wraps do not defeat the check — the byte run is still one passage).

QUOTE-GAP finding (O-F1-04 candidate): MCQ-02 (float) and MCQ-05 (subprocess) test
distinctions absent from the F1.1.1 pack body (bank §5 says "field notes"; the field
notes never shipped into the lesson text — grep of the whole Learner-Pack finds
'subprocess' only in the bank). Their records are written with quote_gap: true and are
EXCLUDED from emission; B2 surplus-wave items will cover the per-lesson count (G1).
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT.parent / "04_Learner-Pack" / "F1-Foundations-and-Core-Engineering" / "F1.1.1_Python-as-an-Integration-Language.pack.md"
OUT = ROOT / "05_Assessment-Pack"
LESSON = "F1.1.1"

ITEMS = [
 dict(id="F1-U1-MCQ-01", type="multiple-choice", difficulty="medium",
  outcome_ref="F1.1.1:runtime-validation-at-the-boundary",
  stem='A handler receives {"amount": "1500"} where the schema requires a number. In Python it is stored without error because "1500" is a valid str. What was actually missing?',
  options={
   "A": "A runtime type check at the boundary — Python's annotations are not enforced at runtime",
   "B": "A try/except block",
   "C": "A docstring describing the expected type",
   "D": "A database constraint"},
  key="A",
  rationale="Type hints are inert metadata; nothing validates them at runtime. The failure is a boundary-validation gap, not error handling.",
  quote="The annotation said int. Python ignored it. The result is a string. Nothing raised."),
 dict(id="F1-U1-MCQ-02", type="multiple-choice", difficulty="medium",
  outcome_ref="F1.1.1:represent-data-honestly",
  stem="Which statement about Python's float is correct and operationally relevant?",
  options={
   "A": "float is exact for monetary values as long as two decimals are used",
   "B": "float is binary floating point and cannot represent 0.1 exactly",
   "C": "float and Decimal are interchangeable for arithmetic",
   "D": "float errors only appear above one million"},
  key="B",
  rationale="Binary floating point cannot represent most decimal fractions exactly, which is why monetary arithmetic belongs in Decimal or integer minor units.",
  quote=None, quote_gap=True,  # float distinction absent from lesson body (bank-cited field note never shipped)
 ),
 dict(id="F1-U1-MCQ-03", type="multiple-choice", difficulty="medium",
  outcome_ref="F1.1.1:absence-handled-explicitly",
  stem="A normaliser receives a nested record with a missing optional key. What is the correct behaviour?",
  options={
   "A": "Raise, so the caller knows data is imperfect",
   "B": "Substitute a sentinel such as \"N/A\" so downstream code never sees None",
   "C": "Return None for the absent key and handle absence explicitly downstream",
   "D": "Drop the record"},
  key="C",
  rationale='"N/A" is a fabricated value that behaves like data. Explicit None preserves the distinction between absent and present-but-empty.',
  quote="Distinguish clearly between absent, and that is acceptable (get with a default) and absent, which is an error (direct indexing, which raises immediately at the boundary)."),
 dict(id="F1-U1-MCQ-04", type="multiple-choice", difficulty="easy",
  outcome_ref="F1.1.1:pure-normalisation-and-scoring",
  stem="Why is a pure normalisation function easier to test than one that reads a file and writes to a database?",
  options={
   "A": "It runs faster",
   "B": "It uses fewer lines",
   "C": "It needs no type hints",
   "D": "Its output depends only on its input, so a test can assert on a value rather than on the state of the world"},
  key="D",
  rationale="Purity makes the test a comparison of input to output; side effects make the test depend on setup and teardown state.",
  quote="A pure function — same input, same output, no network, no clock, no randomness — can be tested without a mock."),
 dict(id="F1-U1-MCQ-05", type="multiple-choice", difficulty="hard",
  outcome_ref="F1.1.1:safe-external-calls",
  stem="An integration script must call an external command. Which is the primary risk of subprocess with shell=True?",
  options={
   "A": "The command string is interpreted by a shell, so untrusted input can inject additional commands",
   "B": "It is slower than shell=False",
   "C": "It cannot return an exit code",
   "D": "It fails on Windows only"},
  key="A",
  rationale="Shell interpretation turns data into executable syntax. Pass an argument list with shell=False.",
  quote=None, quote_gap=True,  # subprocess absent from lesson body (field note never shipped)
 ),
 dict(id="F1-U1-MCQ-06", type="multiple-choice", difficulty="hard",
  outcome_ref="F1.1.1:exceptions-keep-failures-visible",
  stem="A colleague writes try: parse(x) except Exception: pass around a parser. What has been lost?",
  options={
   "A": "Performance",
   "B": "The distinction between \"this input is invalid\" and \"the parser is broken\", so a real defect becomes invisible",
   "C": "Type safety",
   "D": "Nothing; this is defensive programming"},
  key="B",
  rationale="Catching everything and continuing converts a bug into silence. Catch the specific failure you can act on.",
  quote="Never use a bare except. except Exception: pass converts a diagnosable failure into a mystery. If you catch, name what you catch and do something meaningful."),
 dict(id="F1-U1-SA-01", type="short-answer", difficulty="hard",
  outcome_ref="F1.1.1:runtime-validation-at-the-boundary",
  stem="Explain why Python type hints do not prevent the defect of a string arriving where a number was expected, and name the mechanism that does.",
  canonical_answer="Annotations are stored as metadata and are not enforced when the function runs, so a str reaches arithmetic and fails there rather than at entry. Prevention requires explicit runtime validation at the boundary — a check that inspects and either rejects or coerces, raising a specific error naming the field.",
  rationale="Full credit requires both the inertness of annotations and the boundary mechanism. Naming a library alone is partial.",
  quote="This is why integration code needs runtime validation in addition to type hints."),
 dict(id="F1-U1-SA-02", type="short-answer", difficulty="medium",
  outcome_ref="F1.1.1:absence-handled-explicitly",
  stem='A normaliser returns "N/A" for a missing amount. State two distinct harms this causes downstream.',
  canonical_answer="First, absence becomes indistinguishable from a genuine value, so aggregates, filters and totals treat it as data. Second, downstream comparisons and arithmetic either crash later, far from the source, or silently propagate a wrong result. Correct behaviour is None with explicit handling.",
  rationale='Two distinct harms required. "It looks bad" is not a harm.',
  quote="raises TypeError only when amount is None — and if the missing field is optional, the bug appears three layers downstream, in a different service, attributed to a different team."),
]

def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()

def main() -> int:
    body = norm(PACK.read_text(encoding="utf-8"))
    OUT.mkdir(exist_ok=True)
    gaps, written = [], []
    for it in ITEMS:
        rec = {
            "item_id": it["id"], "lesson_ref": LESSON, "type": it["type"],
            "stem": it["stem"], "difficulty": it["difficulty"],
            "status": "approved", "outcome_ref": it["outcome_ref"],
            "rationale": it["rationale"],
        }
        if it["type"] == "multiple-choice":
            rec["options"] = [{"key": k, "text": v} for k, v in it["options"].items()]
            rec["key"] = it["key"]
        else:
            rec["canonical_answer"] = it["canonical_answer"]
        if it.get("quote_gap"):
            rec["quote_gap"] = True
            rec["source_quote"] = None
            gaps.append(it["id"])
        else:
            q = norm(it["quote"])
            assert q in body, f"N-60 containment FAILED for {it['id']}"
            rec["source_quote"] = q
        # YAML 1.2: values JSON-encoded (valid YAML), one key per line.
        lines = [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in rec.items()]
        (OUT / f"{it['id']}.yml").write_text("\n".join(lines) + "\n", encoding="utf-8")
        written.append(it["id"])
    print(f"lesson={LESSON} records_written={len(written)} quote_gaps={gaps}")
    print(f"emission-eligible (quote-complete): {len(written)-len(gaps)} of {len(written)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
