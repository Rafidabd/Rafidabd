# Classroom comprehension pilot

**The handouts are ready. No trial has been run.**

## Question and design

Does naming the classmates included in a percentile graph help readers avoid interpreting two separate paired comparisons as one three-quiz improvement?

Recruit **12 to 20 consenting adults (18+)** for a short **exploratory A/B comparison**, ideally with a teacher present. A sample this small measures usability and comprehension in these volunteers, not population effectiveness. Do not present any differences as causal or statistically established.

Use fictional marks only. Do not collect any student grades, names, IDs, demographic information, contact details or personal records. Get permission from a teacher or organizer before running it. Participation is entirely optional, with no academic or social consequences. For minors, set this protocol aside and seek the school's guidance on guardian consent, student assent and required review. For publication or formal human-subject research, seek institutional ethics guidance before collecting data.

## Facilitator instructions

1. Print [the two-page PDF](../../docs/when-80/Handouts.pdf) single-sided. Make equal numbers of [Version A](TRIAL_HANDOUT_A.md) and [Version B](TRIAL_HANDOUT_B.md). Shuffle the sheets and distribute one per consenting adult. Do not give both versions to the same person or show the explanatory website beforehand.
2. Say: "This is an optional, anonymous exercise about understanding a graph made from fictional quiz marks. You can skip any question or stop. I will count answers together, not evaluate individuals. No names or actual grades are collected. Would you like to participate?"
3. Allow **4 minutes** to answer independently. No hints, discussion or coaching until all sheets are collected.
4. Give each sheet a unique code such as P01 or P02. Copy the answer choices into a **private** copy of [the blank CSV template](TRIAL_RESULTS_TEMPLATE.csv). Do not post completed sheets or results files to GitHub.
5. Debrief everyone using the [five-person fictional example](CLASSROOM.md). Explain why the two rising lines use different student groups and why neither a percentile rise nor fall proves learning.
6. Summarize results, including how many participants received each version, how they were assigned, and any problems participants reported.

## What differs?

Both versions show exactly the same student's three marks, **75, 75, 75**, and two comparisons:

- Quiz 1 to Quiz 2: **37.5 to 50.0** midpoint percentile.
- Quiz 2 to Quiz 3: **25.0 to 37.5** midpoint percentile.

Version B also labels the first comparison's group as **Me, A, B, C** and the second as **Me, A, B, D**. Version A omits that roster information.

The two versions let us check whether labels help readers notice a change of classmates. Neither version asks them to calculate ranks.

## Answer key set before data collection

| Question | Correct | Interpretation |
| --- | --- | --- |
| 1 | B | Two rising segments do not establish improvement across a fixed roster. |
| 2 | B | Check whether the same people were compared. |
| 3 | C | Percentiles alone cannot establish how much someone learned. |

Score each participant **0 to 3**. For each version, report the number of participants, number correct on Q1, mean score out of 3 and mean confidence out of 5 among those who answered it. Give skipped answers zero credit and record how many sheets are incomplete.

To summarize an anonymous local response file, run:

```sh
python3 research/when-80/trial_summary.py path/to/private_completed_responses.csv
```

The script uses the Python standard library and prints aggregate descriptive results. It flags repeated nonempty participant codes, counts incomplete sheets and treats confidence as optional.

## Interpreting the results

Compare the fraction choosing B on the first question in each group. Show the raw counts alongside the fractions. Record the assignment method, incomplete sheets and any problems with the instructions. The small volunteer group limits what can be inferred. The exercise measures how these readers interpreted a graph. It cannot establish an effect on grades or learning, or verify the mathematical proofs.

[Classroom exercise and debrief](CLASSROOM.md) · [Test the summary script](REPRODUCE.md#check-the-classroom-materials)
