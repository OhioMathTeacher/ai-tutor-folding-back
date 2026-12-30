# How the bracket chose the cases

The chapter's Methods (Section 3.7) gives the short version. This page gives the rules in full.

We put each group of candidates into its own bracket, as in a tournament. The groups were the candidates rated high,
the candidates rated moderate, and the students who started slowly. A candidate's portfolio is their three
conversations, which are not published.

1. **Scores.** Claude Opus 5.5 scored every candidate once with the rubric in [`rubric.json`](rubric.json). It scores each of
   Martin's (2008) three features of folding back from 0 to 2. They are outcome, form, and source, so a total ran
   from 0 to 6. Todd Edwards first chose three general qualities. Before any scores were seen, he replaced them with this rubric,
   built from Martin's framework, which Claude Opus 5.5 drafted at his request. A scoring run of the first rubric had
   already finished. We kept it for the record and did not use it.
2. **Seeds.** The totals set the seeds, so the highest-scoring candidates could meet only in a late round. When a group
   did not fill its bracket, the top seeds passed the first round without a match.
3. **Early rounds.** The higher total advanced.
4. **Ties.** A tie went to the student with likely fold backs in more activities, then to the one with more likely
   fold backs,
   then to Claude's direct comparison of the two portfolios against the same rubric. If the two were still tied,
   a random order decided. A script drew that order once, before Yang or Edwards read any candidate, with the random seed
   2959682056, and was never redrawn.
5. **Semifinals and finals.** Zheng Yang and Todd Edwards judged them. Each read both portfolios and chose alone,
   with a one-sentence reason, and neither saw the other's choice until both had chosen. When they agreed, the
   choice stood. When they differed, they discussed the pair, decided together, and recorded the reason.
   Candidates were identified only by code.

