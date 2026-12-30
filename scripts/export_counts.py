#!/usr/bin/env python3
"""Per-conversation counts for the public repository ai-tutor-folding-back (Todd, 20 Dec 2026).

Writes two CSV files into the folder given on the command line:
  conversations.csv  one row per consenting student per activity (the longer conversation, as in
                     class_table.py): messages, words, the student's share, minutes, Chinese, replies,
                     and whether the tutor reached the activity's late question (reach_counts.py)
  summary.csv        every row of the chapter's Table 2 (the class in each activity), computed from those
                     rows; the question rows come from reach_questions_{1,2,3}.py, the reply rows pool
                     every tutor reply, and "over the limit" is the tutor's own rule (class_table.py)
Identities: each student gets a new random ID (S01, S02, ...) drawn fresh on every run. The draw uses
the operating system's random source, is not seeded, and is never saved, so no ID links to a
participant code, a student number, or a name. No dates or times are written; minutes are rounded.
Run:  python3 -I export_counts.py OUT_DIR     (prints counts only)
"""
import csv, glob, json, os, re, secrets, statistics as st, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I drops it
from class_table import CONSENT, DATA, words, has_cjk, ts, over_limit
import reach_questions_1, reach_questions_2, reach_questions_3
from reach_counts import MARKERS

def rows_for(r):
    best = {}
    for f in sorted(glob.glob(os.path.join(DATA, f"Round-{r}-in-class", "deidentified", "*.json"))):
        try: d = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        if not isinstance(d, dict) or not isinstance(d.get("messages"), list): continue
        msgs = [m for m in d["messages"] if isinstance(m, dict)]
        u = [m for m in msgs if m.get("role") == "user"]
        a = [m for m in msgs if m.get("role") == "assistant"]
        if not u: continue
        pc = re.match(r"(P\d{3})", os.path.basename(f)).group(1)
        if pc not in CONSENT: continue
        times = [ts(m["created_at"]) for m in msgs if m.get("created_at")]
        sw, aw = sum(words(m.get("content")) for m in u), sum(words(m.get("content")) for m in a)
        reply = [words(m.get("content")) for m in a]
        rec = dict(student_messages=len(u), student_words=sw, tutor_words=aw,
                   share=sw / (sw + aw) if sw + aw else None,
                   minutes_exact=(max(times) - min(times)).total_seconds() / 60 if len(times) > 1 else 0.0,
                   wrote_chinese="yes" if any(has_cjk(m.get("content")) for m in u) else "no",
                   tutor_replies=len(a), tutor_replies_over_limit=sum(over_limit(m.get("content")) for m in a), reply_words=reply,
                   reached_late_question="yes" if any(MARKERS[r](str(m.get("content") or "")) for m in a) else "no")
        if pc not in best or rec["student_messages"] > best[pc]["student_messages"]:
            best[pc] = rec
    return best

def main():
    assert len(sys.argv) == 2, "usage: export_counts.py OUT_DIR"
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    per = {r: rows_for(r) for r in (1, 2, 3)}
    codes = sorted({pc for b in per.values() for pc in b})
    order = codes[:]
    for i in range(len(order) - 1, 0, -1):          # Fisher-Yates with the OS random source
        j = secrets.randbelow(i + 1); order[i], order[j] = order[j], order[i]
    new_id = {pc: f"S{n:02d}" for n, pc in enumerate(order, 1)}
    fields = ["student", "activity", "student_messages", "student_words", "tutor_words", "student_share_pct",
              "minutes", "wrote_chinese", "tutor_replies", "tutor_replies_over_limit", "reached_late_question"]
    exact = [dict(student=new_id[pc], activity=r, pc=pc, **rec) for r, b in per.items() for pc, rec in b.items()]
    rows = [{k: v for k, v in e.items() if k not in ("share", "minutes_exact", "reply_words", "pc")} |
            dict(student_share_pct=round(100 * e["share"]) if e["share"] is not None else "",
                 minutes=round(e["minutes_exact"])) for e in exact]
    rows.sort(key=lambda x: (x["student"], x["activity"]))
    with open(os.path.join(out, "conversations.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    with open(os.path.join(out, "summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["activity", "students", "median_student_messages", "median_student_words", "median_tutor_words",
                    "median_student_share_pct", "median_minutes", "conversations_under_10_student_messages",
                    "students_who_wrote_chinese", "reached_late_question", "median_furthest_question", "questions",
                    "reached_at_least_half_the_questions", "median_tutor_reply_words", "tutor_replies_over_limit"])
        far = {1: reach_questions_1.furthest_by_student(), 2: reach_questions_2.furthest_by_student(),
               3: reach_questions_3.furthest_by_student(ordered=True)}
        nq = {1: 6, 2: 7, 3: 7}
        for r in (1, 2, 3):
            x = [e for e in exact if e["activity"] == r]   # exact values, as in class_table.py
            w.writerow([r, len(x), st.median(v["student_messages"] for v in x), st.median(v["student_words"] for v in x),
                        st.median(v["tutor_words"] for v in x),
                        round(100 * st.median(v["share"] for v in x if v["share"] is not None)),
                        round(st.median(v["minutes_exact"] for v in x)), sum(v["student_messages"] < 10 for v in x),
                        sum(v["wrote_chinese"] == "yes" for v in x), sum(v["reached_late_question"] == "yes" for v in x),
                        st.median(far[r][v["pc"]] for v in x), nq[r],
                        sum(2 * far[r][v["pc"]] >= nq[r] for v in x),
                        st.median(w for v in x for w in v["reply_words"]), sum(v["tutor_replies_over_limit"] for v in x)])
    print(f"{len(codes)} students, {len(rows)} rows written to {out}")

if __name__ == "__main__":
    main()
