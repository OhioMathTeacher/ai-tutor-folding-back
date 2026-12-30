#!/usr/bin/env python3
"""Class numbers for Chapter 9, Findings (Todd, 18 Dec 2026).

Reads the de-identified Alkimi records for rounds 1-3 and prints one row per
round. Rules, from Methods 3.6:
  - consenting students only (Todd, 20 Dec 2026): a student counts when their
    five-digit number answered "yes" on the start-of-semester survey, found as in
    case_eligibility.py (the survey key for consent, the round keys for the number);
    any answer other than "yes" counts as no;
  - every conversation of a consenting student counts (no ten-message minimum);
  - when a student has two conversations for one activity, the longer counts
    (more student messages);
  - medians, not averages;
  - words follow the chapter's rule: each Chinese character is one word, each
    run of other non-space characters is one word;
  - a tutor reply is over the limit by the tutor's own rule (Todd, 30 Dec 2026):
    more than 120 Chinese characters or more than 60 other words. Counting each
    character as a word had put 18 Chinese replies past sixty that kept the rule.
Reads only counts and timestamps, and the keys to apply consent.
Prints no message text and no student number.
Run:  python3 -I class_table.py
"""
import csv, glob, json, os, re, statistics as st
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ["STUDY_DATA"]   # the study's private data folder (not published)
CJK = r"㐀-䶿一-鿿豈-﫿"
WORD = re.compile(rf"[{CJK}]|[^\s{CJK}]+")

def words(t): return len(WORD.findall(t or ""))
def has_cjk(t): return re.search(rf"[{CJK}]", t or "") is not None
def over_limit(t):
    t = t or ""
    return len(re.findall(rf"[{CJK}]", t)) > 120 or len(re.findall(rf"[^\s{CJK}]+", t)) > 60
def ts(s): return datetime.fromisoformat(s.replace("Z", "+00:00"))

def consenting():
    """Base participant codes (P000) of students whose survey answer was yes."""
    answer = {}
    with open(os.path.join(DATA, "Survey", "key.csv"), encoding="utf-8") as f:
        rows = csv.DictReader(f)
        assert {"id_tail", "consent"} <= set(rows.fieldnames), "Survey/key.csv: unexpected columns"
        for row in rows:
            yes = row["consent"].strip().lower() == "yes"
            answer[row["id_tail"]] = yes and answer.get(row["id_tail"], True)
    codes = set()
    for r in (1, 2, 3):
        with open(os.path.join(DATA, f"Round-{r}-in-class", "key.csv"), encoding="utf-8") as f:
            rows = csv.DictReader(f)
            assert {"pcode", "id_tail"} <= set(rows.fieldnames), f"Round-{r} key.csv: unexpected columns"
            for row in rows:
                if answer.get(row["id_tail"]):
                    codes.add(row["pcode"][:4])
    assert codes, "no consenting students found"
    return codes

CONSENT = consenting()

def load(r):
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
        rec = dict(n_user=len(u),
                   sw=sum(words(m.get("content")) for m in u),
                   aw=sum(words(m.get("content")) for m in a),
                   reply_words=[words(m.get("content")) for m in a],
                   reply_over=sum(over_limit(m.get("content")) for m in a),
                   minutes=(max(times) - min(times)).total_seconds() / 60 if len(times) > 1 else 0.0,
                   chinese=any(has_cjk(m.get("content")) for m in u))
        if pc not in best or rec["n_user"] > best[pc]["n_user"]:
            best[pc] = rec
    return best

def main():
    print(f"consenting students with a participant code: {len(CONSENT)}")
    print("round | students | med msgs | med student words | med agent words | med student share | med minutes | <10 msgs | med agent reply words | replies over the limit | wrote Chinese")
    for r in (1, 2, 3):
        b = list(load(r).values())
        share = [x["sw"] / (x["sw"] + x["aw"]) for x in b if x["sw"] + x["aw"]]
        replies = [w for x in b for w in x["reply_words"]]
        print(f"{r} | {len(b)} | {st.median(x['n_user'] for x in b)} | {st.median(x['sw'] for x in b)} | "
              f"{st.median(x['aw'] for x in b)} | {100*st.median(share):.0f}% | {st.median(x['minutes'] for x in b):.0f} | "
              f"{sum(x['n_user'] < 10 for x in b)} | {st.median(replies)} | {sum(x['reply_over'] for x in b)} of {len(replies)} | "
              f"{sum(x['chinese'] for x in b)}")

if __name__ == "__main__":
    main()
