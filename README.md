# AI tutor and folding back

Materials for the chapter *AI-Enhanced Learning in Calculus Education* by Zheng Yang, Michael Todd
Edwards, Carlos A. Lopez Gonzalez, and Aaditya Paudel.

A project of the [Technology Educator Alliance](https://mathaiproject.org/).

## The study

In fall 2026, first-year students each had three conversations with an AI tutor, one tutor per
activity. They were in two sections of a calculus-based mathematical modeling course at the Sichuan
University–Auckland Institute. We wrote the tutors to ask one short question at a time and never to
solve the problem for the student. We read the conversations through the Pirie–Kieren theory of the
growth of mathematical understanding.

## Contents

| Folder | What it holds |
|---|---|
| [`tutor-instructions/`](tutor-instructions/) | The instructions for the three AI tutors, one file per activity |
| [`selection/`](selection/) | The rubric used to choose three students for close reading |
| [`data/`](data/) | Class medians and counts for each activity |
| [`scripts/`](scripts/) | The scripts that computed those numbers and chose the pool of candidates |
| [`turn-coder-guide.pdf`](turn-coder-guide.pdf) | How the researchers trained, coded, and chose the cases in Turn Coder |

## How we protected student identities

No student's words, survey answers, or name are published here. The only data are medians and counts
for the whole class. No row describes a single student or a single conversation.

## Tutor instructions

The tutors ran on the Alkimi platform with the DeepSeek model deepseek-v4-pro-0813. All three begin
with the same instructions on how to reply. Only the activity steps differ.

| Activity | Question | Instructions |
|:---:|---|---|
| 1 | How much colder does it get when you walk uphill? | [`activity-1-uphill.txt`](tutor-instructions/activity-1-uphill.txt) |
| 2 | Design smooth robot motion: fast, safe, or energy-efficient? | [`activity-2-robot-arm.txt`](tutor-instructions/activity-2-robot-arm.txt) |
| 3 | Will a battery ever finish charging? | [`activity-3-battery.txt`](tutor-instructions/activity-3-battery.txt) |

We adapted the robot-arm and battery activities from classroom materials by Zheng Yang (Engineering
Calculus I, 2026).

## Choosing the cases

The scripts chose a pool of candidates. The rubric in [`selection/rubric.json`](selection/rubric.json)
then chose three students from that pool for close reading. It gives each of Martin's (2008) three
features of folding back a score from 0 to 2. The features are outcome, form, and source. Todd
Edwards wrote the rubric with help from Claude. Claude scored every candidate in the early rounds,
and Zheng Yang and Todd Edwards judged the semifinals and the final.

## Data

[`summary.csv`](data/summary.csv) has the medians and counts reported in the chapter, one row per
activity. They cover the students who agreed to take part. When a student had two conversations for
the same activity, the longer one counts.

## Scripts

The scripts in [`scripts/`](scripts/) produced the counts and chose the pool of candidates for close
reading. They read the de-identified conversation records, which are not published here, so they do
not run on their own. The code shows how each number was computed.

## Turn Coder

Zheng Yang and Todd Edwards coded the conversations in Turn Coder, a web tool Todd Edwards built
with Claude for this study. It is not in this repository because it displays student conversations
and passages from published studies. The [Turn Coder guide](turn-coder-guide.pdf) shows each step on
made-up demonstration data. Write to [editor@mathaiproject.org](mailto:editor@mathaiproject.org) for access to the tool.

## License

The scripts are under the PolyForm Noncommercial License 1.0.0 ([`LICENSE`](LICENSE)). Everything
else is under Creative Commons Attribution-NonCommercial 4.0 International
([`LICENSE-CONTENT.md`](LICENSE-CONTENT.md)). Ask [editor@mathaiproject.org](mailto:editor@mathaiproject.org) before any commercial use of either.
