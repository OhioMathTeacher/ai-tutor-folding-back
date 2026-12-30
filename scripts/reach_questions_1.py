#!/usr/bin/env python3
"""Activity 1 (uphill walk): furthest of the six chapter questions each conversation reached.
Conventions follow reach_counts.py: consenting students only, one conversation
per student (more student messages), round 1, tutor (assistant) messages only. Prints counts only.
Run: python3 -I reach_activity1.py
"""
import glob, json, os, re, sys, statistics as st
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # class_table.py sits beside this; -I drops it
from class_table import CONSENT, DATA
from reach_questions_1_markers import MARKERS

def conversations():
    """Participant code -> (student messages, questions whose marker fired), one conversation per student."""
    best = {}
    for f in sorted(glob.glob(os.path.join(DATA, "Round-1-in-class", "deidentified", "*.json"))):
        try: d = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        if not isinstance(d, dict) or not isinstance(d.get("messages"), list): continue
        msgs = [m for m in d["messages"] if isinstance(m, dict)]
        n_user = sum(m.get("role") == "user" for m in msgs)
        if not n_user: continue
        pc = re.match(r"(P\d{3})", os.path.basename(f)).group(1)
        if pc not in CONSENT: continue
        tutor = [str(m.get("content") or "") for m in msgs if m.get("role") == "assistant"]
        hit = {q for q, mk in MARKERS.items() if any(mk(t) for t in tutor)}
        if pc not in best or n_user > best[pc][0]: best[pc] = (n_user, hit)
    return best

def furthest_by_student():
    """Participant code -> furthest of the six questions the tutor reached (0 if none)."""
    return {pc: max(h) if h else 0 for pc, (_, h) in conversations().items()}

def main():
    best = conversations()
    n = len(best)
    far = [max(h) if h else 0 for _, h in best.values()]
    print("conversations", n)
    print("per-question hits", {q: sum(q in h for _, h in best.values()) for q in MARKERS})
    assert sum(5 in h for _, h in best.values()) == 15 and n == 86, "does not reproduce 15 of 86"
    print("furthest distribution", {k: far.count(k) for k in range(7)})
    print("median furthest", st.median(far))
    ge3 = sum(x >= 3 for x in far); all6 = sum(x == 6 for x in far)
    print(f">=3 of 6: {ge3} ({100*ge3/n:.1f}%)   all 6: {all6} ({100*all6/n:.1f}%)")
    print("furthest >=5:", sum(x >= 5 for x in far))

if __name__ == "__main__":
    main()
