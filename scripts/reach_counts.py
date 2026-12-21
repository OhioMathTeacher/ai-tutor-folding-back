#!/usr/bin/env python3
"""How far students got in each activity, for Chapter 9 Methods (Todd, 20 Dec 2026).

For each round, counts the conversations in which the AI tutor reached a late question, found by the
tutor's own fixed words for that question (assistant messages only; student text is never searched):
  - Activity 1, question 5: the cable car ("cable car", 缆车)
  - Activity 2, question 6: the tutor's claim that the lowest top speed is safest: one tutor message
    with "safest" (最安全) and "lowest" or "top speed" (最高速度, 最低). "safest" alone also catches
    talk of safety elsewhere in the conversation (18 instead of 16; checked 20 Dec 2026)
  - Activity 3, question 2: the second model, P_2(t) = P_0/(1+kt)^p ("P_2", "1+kt")
Same rules as class_table.py: consenting students only, one conversation per student (the one with
more student messages). With --all it also counts every student, to compare with the earlier figures.
Prints counts only. Run:  python3 -I reach_counts.py [--all]
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I drops it
from class_table import CONSENT, DATA

_SAFE = re.compile(r"safest|最安全", re.I)
_LOW = re.compile(r"lowest|top speed|peak speed|maximum speed|最高速度|最低|最大速度", re.I)
MARKERS = {  # each takes one tutor message
    1: lambda t: re.search(r"cable\s*car|缆车", t, re.I),
    2: lambda t: _SAFE.search(t) and _LOW.search(t),
    3: lambda t: re.search(r"P_\{?2\}?|1\s*\+\s*k\s*t", t, re.I),
}

def conversations(r, consenting_only):
    best = {}
    for f in sorted(glob.glob(os.path.join(DATA, f"Round-{r}-in-class", "deidentified", "*.json"))):
        try: d = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        if not isinstance(d, dict) or not isinstance(d.get("messages"), list): continue
        msgs = [m for m in d["messages"] if isinstance(m, dict)]
        n_user = sum(m.get("role") == "user" for m in msgs)
        if not n_user: continue
        pc = re.match(r"(P\d{3})", os.path.basename(f)).group(1)
        if consenting_only and pc not in CONSENT: continue
        tutor = [str(m.get("content") or "") for m in msgs if m.get("role") == "assistant"]
        rec = (n_user, any(MARKERS[r](t) for t in tutor))
        if pc not in best or n_user > best[pc][0]: best[pc] = rec
    return best

def main():
    for label, only in (("consenting", True),) + ((("all students", False),) if "--all" in sys.argv else ()):
        for r in (1, 2, 3):
            b = conversations(r, only)
            print(f"{label} | round {r} | students {len(b)} | reached {sum(x[1] for x in b.values())}")

if __name__ == "__main__":
    main()
