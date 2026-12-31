#!/usr/bin/env python3
"""End-of-semester survey table for Chapter 9, section 4.3 (31 Dec 2026).

Reads the two de-identified surveys (students who agreed to research use on both) and writes two LaTeX
tables: questions beside their answer counts, then the ten rated statements with the number of students who chose 4 or 5
at the start and at the end. A student who submitted the start-of-semester survey twice counts once, by the first
submission in time. Reads no free-text column and never touches a key file.
Run:  python3 -I exit_survey_table.py OUT.tex      (prints only the student count)
"""
import csv, datetime, os, sys

DATA = os.environ["STUDY_DATA"]   # the study's private data folder (not published)
END = os.path.join(DATA, "Exit-Survey", "deidentified", "exit-survey-deidentified.csv")
START = os.path.join(DATA, "Survey", "deidentified", "pre-survey-deidentified.csv")
when = lambda r: datetime.datetime.strptime(r[3], "%Y/%m/%d %H:%M:%S")

CHOICE = [  # (column, start of its header, label, options in survey order)
    (12, "12.", "When the tutor asked a question, I usually", ["Try to answer it", "Ask again for the answer", "Feel annoyed", "Switch to a different tool", "Prefer not to say"]),
    (11, "11.", "The tutor's questions were mostly", ["Helpful", "Sometimes helpful, sometimes frustrating", "Frustrating"]),
    (13, "13.", "Being asked to go back to an earlier step or idea was usually", ["Helpful", "Confusing", "I don't remember it happening"]),
    (10, "10.", "Main reason for a short conversation", ["I finished", "I ran out of time", "I got stuck and stopped", "The English was hard",
         "The questions did not help me", "I worked on paper", "Mine were not short", "Other"]),
    (6, "6.", "Used another AI app during the activities", ["Never", "Once or twice", "Often"]),
    (7, "7.", "Copied text from another app into the chat", ["Never", "Once or twice", "Often"]),
    (9, "9.", "Wrote or calculated on paper", ["Never", "Sometimes", "Often"]),
    (8, "8.", "Worked with a classmate", ["Mostly alone", "Sometimes with a classmate"]),
    (14, "14.", "Wanted to write to the tutor in Chinese", ["Yes, and I did", "Yes, but I didn't", "No"]),
]
SCALE = [  # (column, the same in both files; statement)
    (15, "Writing a prompt that gets a useful answer"),
    (16, "Changing my prompt when the first answer is not what I needed"),
    (17, "Understanding a mathematical explanation an AI gives me"),
    (18, "Telling when an AI's mathematical answer is wrong"),
    (19, "Explaining an idea from an AI conversation in my own words"),
    (20, "Reading and writing about mathematics in English"),
    (21, "With AI for mathematics, I mostly want the answer"),
    (22, "With AI for mathematics, I mostly want to understand the idea"),
    (23, "I trust the mathematics an AI tells me"),
    (24, "Right now I feel positive about using AI to learn mathematics"),
]

def main(out):
    end = list(csv.reader(open(END, encoding="utf-8-sig"))); start = list(csv.reader(open(START, encoding="utf-8-sig")))
    eh, stu = end[0], end[1:]
    assert start[0][3] == "提交答卷时间" and "trust" in eh[23] and "trust" in start[0][23], "unexpected columns"
    first = {}
    for r in sorted(start[1:], key=when): first.setdefault(r[0], r)
    n = len(stu); assert len({r[0] for r in stu}) == n and all(r[0] in first for r in stu), "a student is missing or repeated"
    two = r"{@{}>{\raggedright\arraybackslash}p{0.36\textwidth} >{\raggedright\arraybackslash}p{0.59\textwidth}@{}}"
    L = [r"\begin{table}", rf"\caption{{How students worked during the activities, from the end-of-semester survey ($n={n}$).}}\label{{tab:exitsurvey}}",
         rf"\begin{{tabular}}{two}", r"\toprule", r"Question & Answers, with the number of students\\"]
    for c, num, label, opts in CHOICE:
        assert eh[c].startswith(num), f"column {c} is not question {num}"
        v = [r[c].strip() for r in stu]; codes = [str(i + 1) for i in range(len(opts))]
        assert set(v) <= set(codes), f"column {c}: unexpected code"
        L += [r"\midrule", f"{label} & " + "; ".join(f"{o} {v.count(k)}" for k, o in zip(codes, opts)) + r"\\"]
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", "", r"\begin{table}",
          rf"\caption{{Students who chose 4 or 5, from 1 to 5, at the start and end of the semester ($n={n}$).}}\label{{tab:exitratings}}",
          r"\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.75\textwidth}rr@{}}", r"\toprule", r"Statement & Start & End\\", r"\midrule"]
    for c, label in SCALE:
        hi = lambda rows: sum(int(r[c]) >= 4 for r in rows)
        L.append(rf"{label} & {hi([first[r[0]] for r in stu])} & {hi(stu)}\\")
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    open(out, "w", encoding="utf-8").write("\n".join(L) + "\n"); print(f"{n} students; table written to {out}")

if __name__ == "__main__": main(sys.argv[1])
