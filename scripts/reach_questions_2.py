#!/usr/bin/env python3
"""Activity 2 (robot arm): how far each conversation got through the tutor's 7 questions.

Questions are the 7 \\items in the Activity 2 box of the Chapter 9 Methods section (instruction
steps 2-9; step 1 is the opening and is not numbered; steps 3 and 4, find a and find b, are one item).
Conventions follow reach_counts.py: consenting students only, one conversation
per student (the one with more student messages), round 2 = Activity 2, tutor (assistant) messages
only. A marker is a regex on one tutor message. Furthest = highest-numbered question whose marker
fires anywhere in the conversation. Question 6 uses reach_counts.py's marker unchanged.
Prints counts only. Run:  python3 -I reach_activity2.py
"""
import glob, json, os, re, statistics, sys
sys.dont_write_bytecode = True  # leave the repo untouched
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # class_table.py sits beside this; -I drops it
from class_table import CONSENT, DATA

I = re.I
_SAFE = re.compile(r"safest|最安全", I)
_LOW = re.compile(r"lowest|top speed|peak speed|maximum speed|最高速度|最低|最大速度", I)
_SP = r"(?:\\[,;:!]|\\cdot|\s|\*)*"
M = {
 1: re.compile(r"fundamental theorem|微积分基本定理|基本定理|\bFTC\b|\\int_0\^\{?t\}?" + _SP + r"v\(u\)|area under (the |any |a |each |your )?(velocity|speed)|速度(曲线|图像|图)[^。？?]{0,10}(下|下方)的?面积", I),
 2: re.compile(r"\ba" + _SP + r"t" + _SP + r"\(\s*5\s*-\s*t\s*\)|\bb" + _SP + r"t\^\{?2\}?" + _SP + r"\(\s*5\s*-\s*t\s*\)\^\{?2\}?", I),
 3: re.compile(r"which\b[^.?!]{0,80}\b(higher|greater|larger|bigger|highest)\s+(top\s+|peak\s+|max(imum)?\s+)?(speed|velocity)|哪[个种条一][^。？?]{0,30}(最高速度|最大速度|峰值速度|速度最大|速度最高)|(最高速度|最大速度)[^。？?]{0,10}(更大|更高)", I),
 4: re.compile(r"acceleration[^?!]{0,80}\bat\s+(the\s+)?(very\s+)?(start|beginning|\$?t\s*=\s*0)[^?!]{0,40}(end|t\s*=\s*5)|v_?\{?[12]\}?'\s*\(\s*[05]\s*\)|加速度[^。？?]{0,30}(开始|起点|起始|起步|t\s*=\s*0|两端|端点)|(开始|起点|起始|起步|t\s*=\s*0|两端|端点)[^。？?]{0,30}加速度", I),
 5: re.compile(r"(invent|design|create|make up|propose)\s+(a|your own)\s+(third|new)|third\s+(velocity|profile|design|motion)|第三(种|个|条)?[^。？?]{0,6}(速度|曲线|设计|方案|函数)", I),
 6: lambda t: _SAFE.search(t) and _LOW.search(t),
 7: re.compile(r"which\s+(velocity\s+)?(design|profile|motion|one|option|curve)s?\b[^.?!]{0,30}would you (choose|pick|select|use)|what does\s*[“\"'‘]?best[”\"'’]?\s*mean|[“\"]best[”\"]\s*(mean|means)|你会选(择)?哪|你(会)?选哪|选择哪(个|种|一)|[“\"]?最好[”\"]?[^。？?]{0,6}(意味|指|是什么意思)|[“\"]?最佳[”\"]?[^。？?]{0,6}(意味|指|是什么意思)", I),
}
def fires(q, t):
    m = M[q]
    return bool(m(t)) if callable(m) else bool(m.search(t))

def conversations():
    best = {}
    for f in sorted(glob.glob(os.path.join(DATA, "Round-2-in-class", "deidentified", "*.json"))):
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

def furthest_by_student():
    """Participant code -> furthest of the seven questions the tutor reached (0 if none)."""
    return {pc: max({q for q in M if any(fires(q, t) for t in tutor)}, default=0)
            for pc, (_, tutor) in conversations().items()}

def main():
    b = conversations()
    n = len(b)
    reached = {q: 0 for q in M}
    far = []
    for _, tutor in b.values():
        hit = {q for q in M if any(fires(q, t) for t in tutor)}
        for q in hit: reached[q] += 1
        far.append(max(hit, default=0))
    print(f"conversations: {n}")
    print("marker fires in (any order):", " ".join(f"Q{q}={reached[q]}" for q in M))
    print("furthest question reached:", " ".join(f"{k}:{far.count(k)}" for k in range(8)))
    print(f"median furthest: {statistics.median(far)}")
    h = sum(x >= 4 for x in far); a = sum(x == 7 for x in far)
    print(f"reached >=4 of 7: {h} ({100*h/n:.0f}%)   reached 7: {a} ({100*a/n:.0f}%)")

if __name__ == "__main__":
    main()
