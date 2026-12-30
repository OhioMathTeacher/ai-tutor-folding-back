#!/usr/bin/env python3
"""Activity 3 (battery): how far each conversation got through the tutor's 7 questions.

Questions are the \\items of the third activitybox in TEA-Taylor-MANUSCRIPT 3-methods.tex, numbered 1..7.
Conventions follow reach_counts.py: consenting students only, one conversation per
student (more student messages), round 3, tutor (assistant) messages only. Each marker takes one tutor
message. Furthest = highest question whose marker fires anywhere in the conversation.
Also prints an order check: questions 3-7 count only in messages after the first question-2 message.
Prints counts only.  Run:  python3 -I reach_activity3.py
"""
import glob, json, os, re, statistics as st, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # class_table.py sits beside this; -I drops it
from class_table import CONSENT, DATA

def R(p): return re.compile(p, re.I)
# Q4 needs three parts in one message: "how can" + "power positive" + "finite"
_HOW = R(r"how (can|could|is it possible)|怎么理解|如何理解|怎样理解|怎么可能|为什么.{0,30}(仍|却|还)")
_POS = R(r"above zero|positive|>\s*0|大于零|大于\s*\$?0|不为零|为正")
_FIN = R(r"finite|有限")
# Q6 needs "realistic/steady" + "finite/leave out" in one message
_REAL = R(r"realistic|steady|真实|现实|稳定")
_ASK6 = R(r"finite|leave out|有限|遗漏")
MARKERS = {
    1: lambda t: R(r"P_\{?1\}?|e\^\{?\s*-\s*k\s*t|exponential integral").search(t),
    2: lambda t: R(r"P_\{?2\}?|1\s*\+\s*k\s*t").search(t),          # = reach_counts.py, round 3
    3: lambda t: R(r"which (values of )?\$?p\b|values? of \$?p\b|dividing line|for (a )?general \$?p"
                   r"|every \$?p\b|only when \$?p\s*>\s*1|哪些.{0,4}(值|\$?p)|临界|分界|一般的?\s*\$?p").search(t),
    4: lambda t: _HOW.search(t) and _POS.search(t) and _FIN.search(t),
    5: lambda t: R(r"9[09]\s*\\?(%|％)|百分之九十|units? (of|for) \$?k\b|what units (must|does|do) \$?k"
                   r"|k\$?\s*的单位|P_0\$?,?\s*(in|（单位)\s*kW").search(t),
    6: lambda t: _REAL.search(t) and _ASK6.search(t),
    7: lambda t: R(r"when would you (decide to )?stop|when (do|should|will) you stop|何时.{0,15}停止"
                   r"|什么时候.{0,8}停止|(compare|相比|比较).{0,80}(capacity|容量)"
                   r"|(capacity|容量).{0,80}(compare|相比|比较)").search(t),
}

def conversations():
    best = {}
    for f in sorted(glob.glob(os.path.join(DATA, "Round-3-in-class", "deidentified", "*.json"))):
        try: d = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        if not isinstance(d, dict) or not isinstance(d.get("messages"), list): continue
        msgs = [m for m in d["messages"] if isinstance(m, dict)]
        n_user = sum(m.get("role") == "user" for m in msgs)
        if not n_user: continue
        pc = re.match(r"(P\d{3})", os.path.basename(f)).group(1)
        if pc not in CONSENT: continue
        tutor = [str(m.get("content") or "") for m in msgs if m.get("role") == "assistant"]
        if pc not in best or n_user > best[pc][0]: best[pc] = (n_user, tutor)
    return best

def furthest(tutor, ordered=False):
    q2 = next((i for i, t in enumerate(tutor) if MARKERS[2](t)), None)
    top = 0
    for q, hit in MARKERS.items():
        for i, t in enumerate(tutor):
            if ordered and q >= 3 and (q2 is None or i < q2): continue
            if hit(t): top = max(top, q); break
    return top

def furthest_by_student(ordered=True):
    """Participant code -> furthest question reached; the chapter uses the ordered count (later questions only after question 2)."""
    return {pc: furthest(t, ordered) for pc, (_, t) in conversations().items()}

def report(label, vals):
    n = len(vals)
    dist = [sum(v == k for v in vals) for k in range(8)]
    half, allq = sum(v >= 4 for v in vals), sum(v == 7 for v in vals)
    print(f"{label}: n={n} | furthest 0..7 = {dist} | median {st.median(vals)} | "
          f">=4: {half} ({100*half/n:.0f}%) | all 7: {allq} ({100*allq/n:.0f}%)")

def main():
    b = conversations()
    hits = {q: sum(any(MARKERS[q](t) for t in tut) for _, tut in b.values()) for q in MARKERS}
    print("conversations with each marker:", hits)
    assert hits[2] == 36 and len(b) == 94, "question 2 does not reproduce 36 of 94"
    report("any order", [furthest(t) for _, t in b.values()])
    report("Q3-7 after Q2", [furthest(t, ordered=True) for _, t in b.values()])

if __name__ == "__main__":
    main()
