# AI tutor and folding back

Materials for the chapter *AI-Enhanced Learning in Calculus Education* by Zheng Yang, Michael Todd Edwards,
Carlos A. Lopez Gonzalez, and Aaditya Paudel.

A project of the [Technology Educator Alliance](https://mathaiproject.org/).

In fall 2026, first-year students at the Sichuan University–Auckland Institute had up to three conversations with an
AI tutor, one tutor per activity. We wrote the tutors to ask one short question at a time and never to solve the
problem for the student. We read the conversations through the Pirie–Kieren theory of the growth of mathematical
understanding.

## What's here

Click any link to open the file in your browser.

**The three AI tutors' instructions**
- Activity 1: [How much colder does it get when you walk uphill?](tutor-instructions/activity-1-uphill.txt)
- Activity 2: [Design smooth robot motion: fast, safe, or energy-efficient?](tutor-instructions/activity-2-robot-arm.txt)
- Activity 3: [Will a battery ever finish charging?](tutor-instructions/activity-3-battery.txt)

**The two surveys** (questions only)
- [Start-of-Semester Survey (PDF)](surveys/start-of-semester-survey.pdf)
- [End-of-Semester Survey, English and Chinese (PDF)](surveys/end-of-semester-survey.pdf)

**The teaching assistant interview** (questions only)
- [Teaching Assistant Interview, English and Chinese (PDF)](interview/teaching-assistant-interview.pdf)

**How we chose three students for close reading**
- [How Claude rated the conversations](selection/engagement-ratings.md)
- [The bracket's rules](selection/bracket-rules.md)
- [The scoring rubric](selection/rubric.json)

**Numbers and tools**
- [Class medians and counts for each activity](data/summary.csv)
- [The scripts that computed them](scripts/)
- [Turn Coder guide (PDF)](turn-coder-guide.pdf): how the researchers trained, coded, and chose the cases

## How to download everything

1. Near the top of this page, click the green **Code** button.
2. Choose **Download ZIP**.
3. Open the ZIP file on your computer. The PDFs open in any browser or PDF reader, and the `.txt` and `.md` files
   open in any text editor.

To download a single file, open it here and click the download button (an arrow pointing down) at the top right
of the file.

## The surveys

Students answered a fourteen-item survey on Wenjuanxing in mid-September 2026, before the first activity, and a
27-item survey between 19 and 21 December 2026, after the third. The end-of-semester survey appeared in English and
Chinese. Each survey is here as students saw it, as a PDF and as plain text
([start](surveys/start-of-semester-survey.md), [end](surveys/end-of-semester-survey.md)). Students' answers are not
published.

## How to cite

Yang, Z., Edwards, M. T., Lopez Gonzalez, C. A., & Paudel, A. (in press). AI-enhanced learning in calculus
education. In M. T. Edwards, A. M. Moldavan, Z. Yang, & C. A. Lopez Gonzalez (Eds.), *Engaging mathematics
learners with AI*. Contemporary Mathematics. American Mathematical Society.

## License

You may share and adapt these materials for noncommercial purposes, with credit. Ask
[editor@mathaiproject.org](mailto:editor@mathaiproject.org) before any commercial use.

---

## Details

### How we protected student identities

No student's words, survey answers, or name are published here. The only data are medians and counts for the
whole class. No row describes a single student or a single conversation.

### Tutor instructions

The tutors ran on the Alkimi platform with the DeepSeek model deepseek-v4-pro-0813. All three begin with the same
rules for replies. Only the activity steps differ. Todd Edwards wrote the uphill activity. He adapted the
robot-arm and battery activities from classroom materials by Zheng Yang for Engineering Calculus I.

### Choosing the cases

The scripts built the pool of 78 students. Claude Opus 5.5 rated each conversation and marked likely fold backs,
and Zheng Yang and Todd Edwards read many of the candidates' conversations closely, along with every portfolio
judged in the semifinals and finals. Claude then scored every candidate with the
[rubric](selection/rubric.json), which gives a score from 0 to 2 for each of Martin's (2008) three features of
folding back. They are outcome, form, and source. The scores seeded a bracket in each group, and Zheng Yang and
Todd Edwards judged the semifinals and the finals. The [bracket's rules](selection/bracket-rules.md) give every step and the
random seed.

### Data

[`summary.csv`](data/summary.csv) has the medians and counts reported in the chapter, one row per activity. They
cover the students who agreed to take part. When a student had two conversations for the same activity, the
longer one counts.

### Scripts

The scripts in [`scripts/`](scripts/) produced every number in the chapter's class table and start-of-semester
survey table, and built the pool of 78 students.
They read the de-identified conversation records, which are not published here, so they do not run on their own.
The code shows how each number was computed.

### Turn Coder

Zheng Yang and Todd Edwards coded the case conversations in Turn Coder, a web tool he built with Claude for this
study. It is not in this repository because it displays student conversations and passages from published
studies. The [Turn Coder guide](turn-coder-guide.pdf) shows each step on made-up demonstration data. Write to
[editor@mathaiproject.org](mailto:editor@mathaiproject.org) for access to the tool.

### License terms

The scripts are under the PolyForm Noncommercial License 1.0.0 ([`LICENSE`](LICENSE)). Everything else is under
Creative Commons Attribution-NonCommercial 4.0 International ([`LICENSE-CONTENT.md`](LICENSE-CONTENT.md)).
