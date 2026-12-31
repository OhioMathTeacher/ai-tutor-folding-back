#!/usr/bin/env python3
"""Start-of-semester survey table for Chapter 9, section 4.1 (18 Dec 2026).

Reads the de-identified fall pre-survey (consenting students only; see
the survey's intake notes, not published) and writes a LaTeX table of the
multiple-choice items C1-C4, D1-D2, E1a-f and F1a-d.

Rules:
  - one row per student: a student who submitted twice counts once, using
    the first submission (by submit time);
  - choice items are reported as counts per option, in the survey's order, all on one line per
    question;
  - 1-5 matrix rows are reported as the median and the count at 4 or 5;
  - two tables: questions beside their answers, then the rated statements with their own number columns; the
    survey's item codes (C1, E1a) are not printed, since the chapter never uses them;
  - F2 is left out: the survey as entered made it a matrix of the five
    options, not the single choice the source file asked for, so its codes
    do not answer the item as written.
Reads no free-text column and never touches key.csv.
Run:  python3 -I survey_table.py OUT.tex      (prints only the student count)
"""
import csv, datetime, os, statistics as st, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.environ["STUDY_DATA"], "Survey", "deidentified", "pre-survey-deidentified.csv")  # private, not published

CHOICE = [  # (column, short label, options in survey order)
    (9,  "C1. How often do you use AI chatbots?",
         ["Never", "Less than once a week", "Once a week", "Several times per week", "Daily"]),
    (10, "C2. Used an AI chatbot to learn mathematics?",
         ["Yes, often", "Yes, a few times", "No"]),
    (11, "C3. Language used with AI chatbots",
         ["Chinese", "English", "Both about equally", "I don't use them"]),
    (12, "C4. Own API key for an AI service?",
         ["Yes", "No", "I don't know what that is"]),
    (13, "D1. When stuck on a mathematics problem, I usually",
         ["Keep trying on my own", "Ask a classmate", "Look in the textbook or notes",
          "Ask an AI for a hint", "Ask an AI for the answer"]),
    (14, "D2. If an AI answered with a question, I would most likely",
         ["Try to answer it", "Ask again for the answer", "Feel annoyed",
          "Switch to a different tool"]),
]
SCALE = [  # (column, statement)
    (15, "E1a. Writing a prompt that gets a useful answer"),
    (16, "E1b. Changing my prompt when the first answer is not what I needed"),
    (17, "E1c. Understanding a mathematical explanation an AI gives me"),
    (18, "E1d. Telling when an AI's mathematical answer is wrong"),
    (19, "E1e. Explaining an idea from an AI conversation in my own words"),
    (20, "E1f. Reading and writing about mathematics in English"),
    (21, "F1a. With AI for mathematics, I mostly want the answer"),
    (22, "F1b. With AI for mathematics, I mostly want to understand the idea"),
    (23, "F1c. I trust the mathematics an AI tells me"),
    (24, "F1d. Right now I feel positive about using AI to learn mathematics"),
]

def tex(s): return s.replace("&", r"\&").replace("%", r"\%")

def main(out):
    rows = list(csv.reader(open(SRC, encoding="utf-8-sig")))
    head, body = rows[0], rows[1:]
    assert head[0] == "pcode" and head[3] == "提交答卷时间", "unexpected columns"
    first = {}
    for r in sorted(body, key=lambda r: datetime.datetime.strptime(r[3], "%Y/%m/%d %H:%M:%S")):  # as dates, not text: as text, October sorts before September
        first.setdefault(r[0], r)
    stu = list(first.values())
    n = len(stu)

    # AMS Author Handbook: no float options, no \centering, no size change, no rule under half a point
    # (booktabs rules, not \hline).
    lines = [r"\begin{table}",
             rf"\caption{{How students used AI at the start of the semester ($n={n}$).}}\label{{tab:presurvey}}",
             r"\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.36\textwidth} >{\raggedright\arraybackslash}p{0.59\textwidth}@{}}",
             r"\toprule", r"Question & Answers, with the number of students\\"]
    for c, label, opts in CHOICE:
        vals = [r[c].strip() for r in stu]
        codes = {str(i + 1) for i in range(len(opts))}
        bad = [v for v in vals if v not in codes]
        assert not bad, f"column {c}: unexpected codes {sorted(set(bad))}"
        counts = "; ".join(f"{tex(o)} {vals.count(str(i + 1))}" for i, o in enumerate(opts))
        lines += [r"\midrule", rf"{tex(label.split('. ', 1)[1])} & {counts}\\"]
    lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}", "", r"\begin{table}",
              rf"\caption{{Students' ratings at the start of the semester, from 1 to 5, with the number who chose 4 or 5 ($n={n}$).}}\label{{tab:preratings}}",
              r"\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.75\textwidth}rr@{}}", r"\toprule", r"Statement & Median & 4 or 5\\", r"\midrule"]
    for c, label in SCALE:
        vals = [int(r[c]) for r in stu]
        assert all(1 <= v <= 5 for v in vals), f"column {c}: value outside 1-5"
        med = st.median(vals)
        lines.append(rf"{tex(label.split('. ', 1)[1])} & {med:g} & {sum(v >= 4 for v in vals)}\\")
    lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"{n} students; table written to {out}")

if __name__ == "__main__":
    main(sys.argv[1])
