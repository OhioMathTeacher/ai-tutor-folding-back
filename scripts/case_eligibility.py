#!/usr/bin/env python3
"""
Which students are eligible to be a Phase II case. Step 1 of case selection; no AI.

The rule (Methods, "Choosing the Students for Close Reading"; Appendix, "The Participation Rule"):
  - consent: the student answered "yes" on the start-of-semester survey (the survey key).
    No answer counts as no (Todd, 13 Nov 2026).
  - a real conversation in all three rounds: an Alkimi record (format alkimi.chat-export) in which
    the student sent at least MIN messages (10, fixed 6 Dec 2026). Copies (Markdown, PDF, typed,
    photographed) do not count: Methods uses no file that is not an Alkimi record for any measure
    that depends on who wrote each line (Todd, 8 Dec 2026: "Alkimi only").
  - two records for one round: the one with more student messages counts (Todd, 8 Dec 2026).

Students are matched across rounds by participant code; consent is found through the five-digit
number in the round keys. The threshold has no default, as with intake: give it on the command line.

Reads:  the survey key, each round's key, and the de-identified records (none of them published)
Writes: case_eligibility.csv in the private data folder, never in this repository (one row per student in the round-1 key or any
        round's files). Prints counts only, never message text.

    python3 case_eligibility.py --min 10
"""
import csv, json, os, sys
from collections import Counter
from pathlib import Path

DATA = Path(os.environ["STUDY_DATA"])   # the study's private data folder (not published)
ROUNDS = {1: DATA / "Round-1-in-class", 2: DATA / "Round-2-in-class", 3: DATA / "Round-3-in-class"}
OUT = DATA / "case_eligibility.csv"

def student_messages(path):
    """Student message count for an Alkimi record, or None if the file is not one."""
    try: o = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError): return None
    if o.get("format") != "alkimi.chat-export": return None
    roles = {m.get("role") for m in o["messages"]}
    assert roles <= {"user", "assistant"}, f"{path.name}: unexpected roles {roles}"
    return sum(m.get("role") == "user" for m in o["messages"])

def main():
    if "--min" not in sys.argv: sys.exit("give the threshold: --min N (no default; the rule fixed 6 Dec 2026 is 10)")
    MIN = int(sys.argv[sys.argv.index("--min") + 1])

    survey = list(csv.DictReader(open(DATA / "Survey" / "key.csv", encoding="utf-8")))
    consent = {}
    for r in survey:
        assert r["id_tail"] not in consent or consent[r["id_tail"]] == r["consent"], f"survey: {r['id_tail']} answers differ"
        consent[r["id_tail"]] = r["consent"]
    tail = {}   # participant code -> five-digit number, from every round's key (a student may be missing from one)
    for n, root in ROUNDS.items():
        for r in csv.DictReader(open(root / "key.csv", encoding="utf-8")):
            assert tail.get(r["pcode"], r["id_tail"]) == r["id_tail"], f"{r['pcode']}: number differs between round keys"
            tail[r["pcode"]] = r["id_tail"]

    # every file in every round, grouped by participant code (a second file is <pcode>-<suffix>.json)
    best, seen = {}, {}
    for n, root in ROUNDS.items():
        files = sorted((root / "deidentified").iterdir())
        assert files, f"round {n}: no files"
        for f in files:
            pc = "-".join(f.stem.split("-")[:3])
            assert pc.startswith("P") and len(pc.split("-")) == 3, f"round {n}: unexpected file name {f.name}"
            seen.setdefault(pc, {}).setdefault(n, []).append(f.name)
            k = student_messages(f) if f.suffix == ".json" else None
            if k is None: continue
            cur = best.setdefault(pc, {}).get(n)
            assert not (cur and cur[1] == k), f"{pc} round {n}: two records tie at {k} student messages; settle by hand"
            if not cur or k > cur[1]: best[pc][n] = (f.name, k)

    rows, why = [], Counter()
    for pc in sorted(set(tail) | set(seen)):
        c = consent.get(tail.get(pc, ""), "")
        row = {"pcode": pc, "consent": c or "no answer"}
        reasons = [] if c == "yes" else ["consent not yes"]
        for n in ROUNDS:
            name, k = best.get(pc, {}).get(n, ("", None))
            row[f"r{n}_file"], row[f"r{n}_student_msgs"] = name, "" if k is None else k
            row[f"r{n}_other_files"] = ";".join(x for x in seen.get(pc, {}).get(n, []) if x != name)
            if k is None: reasons.append(f"no Alkimi record in round {n}")
            elif k < MIN: reasons.append(f"round {n} under {MIN} student messages")
        row["eligible"] = "yes" if not reasons else "no"
        row["why_not"] = "; ".join(reasons)
        why.update(reasons if reasons else ["eligible"])
        rows.append(row)

    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    unmatched = sum(1 for r in survey if r["id_tail"] not in tail.values())
    print(f"threshold {MIN} student messages; {len(rows)} students; eligible {why['eligible']}")
    for k, v in sorted(why.items()):
        if k != "eligible": print(f"  {v:4d}  {k}")
    print(f"survey rows whose number is in no round key: {unmatched}")
    print(f"written: {OUT.name}")

if __name__ == "__main__":
    main()
