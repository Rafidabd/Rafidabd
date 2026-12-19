# Classroom comprehension pilot

**Status: materials prepared; no human trial has been run.**

## Question and design

Does naming the classmates included in a percentile graph help readers avoid interpreting two separate paired comparisons as one three-quiz improvement?

Recruit **12 to 20 consenting adults (18+)** for a short **exploratory A/B comparison**, ideally with a teacher present. A sample this small measures usability and comprehension in these volunteers, not population effectiveness. Do not present any differences as causal or statistically established.

Use fictional marks only. Do not collect any student grades, names, IDs, demographic information, contact details or personal records. Get permission from a teacher or organizer before running it. Participation is entirely optional, with no academic or social consequences. For minors, do not use this adult-only protocol: first seek the school's guidance on guardian consent, student assent and required review. For publication or formal human-subject research, seek institutional ethics guidance before collecting data.

## Facilitator instructions

1. Print equal numbers of [Version A](TRIAL_HANDOUT_A.md) and [Version B](TRIAL_HANDOUT_B.md). Shuffle the sheets and distribute one per consenting adult. Do not give both versions to the same person or show the explanatory website beforehand.
2. Say: "This is an optional, anonymous exercise about understanding a graph made from fictional quiz marks. You can skip any question or stop. I will count answers together, not evaluate individuals. No names or actual grades are collected. Would you like to participate?"
3. Allow **4 minutes** to answer independently. No hints, discussion or coaching until all sheets are collected.
4. Assign simple response codes P01, P02, etc. Copy the answer choices into a **private** copy of [the blank CSV template](TRIAL_RESULTS_TEMPLATE.csv). Do not post completed sheets or results files to GitHub.
5. Debrief everyone using the [five-person fictional example](CLASSROOM.md). Explain why the two rising lines use different student groups and why neither a percentile rise nor fall proves learning.
6. Summarize results, including how many participants received each version, how they were assigned, and any problems participants reported.

## What differs?

Both versions show exactly the same student's three marks, **75, 75, 75**, and two comparisons:

- Quiz 1 to Quiz 2: **37.5 to 50.0** midpoint percentile.
- Quiz 2 to Quiz 3: **25.0 to 37.5** midpoint percentile.

Version B also labels the first comparison's group as **Me, A, B, C** and the second as **Me, A, B, D**. Version A omits that roster information.

This intentionally tests the visibility of comparison groups, not whether participants can calculate ranks.

## Answer key set before data collection

| Question | Correct | Interpretation |
| --- | --- | --- |
| 1 | B | Two rising segments do not establish improvement across a fixed roster. |
| 2 | B | Check whether the same people were compared. |
| 3 | C | Percentiles alone cannot establish how much someone learned. |

Score each participant **0 to 3**. Report by version: N, number correct on Q1, mean score out of 3, and mean confidence out of 5 among those who answered it. Do not count skipped answers as correct; say how many responses are incomplete.

To summarize an anonymous local response file, run:

```sh
python3 research/when-80/trial_summary.py path/to/private_completed_responses.csv
```

The script uses the Python standard library and prints aggregate descriptive results. It does not conduct significance tests.

## Reporting language

Before running it: **"Designed a two-version graph-comprehension pilot with fictional quiz marks and prepared adult-volunteer handouts; no participant data collected."**

If real volunteers participate: **"In an exploratory, voluntary classroom exercise (N = actual number), X/Y readers using labeled groups and A/B using unlabeled groups selected the correct interpretation."** Include the actual assignment method, caveat about sample size, and any limitations.

Never claim that the trial improved grades, mental health, educational fairness, learning outcomes or student wellbeing. Do not invent participants or backfill results. If the results do not favor the labeled graph, report them anyway and revise the design.

**This is a practical usability check, not a validation of the paper's mathematical proofs.**
