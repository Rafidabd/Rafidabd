# When 80 Doesn't Mean the Same

**Rafid Abdullah** · Notre Dame College, Dhaka · Working paper, 19 December 2026

[Read the paper (PDF)](manuscript/When80.pdf) · [Run the examples](REPRODUCE.md) · [October pilot](RESULTS.md) · [Research notes](PROGRESS.md)

My tracker predicted at least 80 on my next maths quiz. I got 65, the highest mark in my group.

If the program had guessed 65 exactly, the screen would have said 65 twice. I still wouldn't have known that last part. So I wanted a second line on the graph for my standing. Three quizzes, three dots. I got stuck on the middle one.

In a [five-person example](CLASSROOM.md), both pairs of quizzes give me a rising line. Keep the same classmates across all three quizzes and I fall twice. [Change the group on the graph](https://rafidabd.github.io/Rafidabd/when-80/#context) to see why.

Then I tried keeping the group fixed and covering the names.

## A puzzle you can check on paper

Say I get **75 on all three quizzes**. Here are four fictional classmates. The last two columns are two possible endings.

| Classmate | Quiz 1 | Quiz 2 | Quiz 3, case I | Quiz 3, case II |
| :--- | ---: | ---: | ---: | ---: |
| A | 70 | 70 | 70 | 70 |
| B | 70 | 70 | 75 | 75 |
| C | 70 | 75 | **70** | **80** |
| D | 75 | 75 | **80** | **70** |

Cover the names. List the pairs for quizzes 1 and 2. Do the same for quizzes 2 and 3. Both endings give the same two lists. My percentile falls from **80 to 70 to 60** either way.

For each lower mark, count one. Count half for each equal mark, including mine. Divide by the group size and multiply by 100.

Now leave out C on every quiz. In case II, my percentile stays at 75 throughout. In case I, I still lose ground to B and D on the last quiz. I'd have to leave them out too.

**How few classmates can I leave out to stop both drops?** The answer can be one or three. Leaving out two people can work, but two can never be the minimum for these lists. [Try it on the two tables](https://rafidabd.github.io/Rafidabd/when-80/two-quiz-lists.html#two-drops).

### How wrong could a single answer be?

Page 3 gives a different pair of examples, this time with nobody tied with me. In one class, the same person accounts for both movements. In the other, two people split the work. Make ten copies of each variable row and keep one classmate who stays above me. The two lists look identical across the two classes. One answer is ten and the other is twenty.

Any program that gives the same single estimate for those lists is wrong by at least five classmates in one case. The more useful question is which answers are actually possible.

## What the paper shows

- **With any number of ties**, group rows by exact middle mark. Within each group, sort contributions to each step in the same order to maximize the number of successful sets of each size. Opposite orders minimize it. See page 4.
- **If at most one classmate enters or leaves a tie with me on each step**, every integer between the smallest and largest finite minima occurs. A classmate who stays tied doesn't count as a change. See pages 5–7.
- **Two changes on one step can leave a gap.** Five classmates give a minimum of two or four, never three. See page 9.

The calculation keeps the same classmates across all three quizzes and always leaves at least one with me. It allows every pairing at the exact same middle mark. I check separately whether any matching makes the task impossible. The [method notes](METHODS.md) explain the assumptions.

## Try it

From the repository root, with Python 3.10 or newer, run

```sh
python3 research/when-80/check.py
```

The command prints the two endings above, tries all 72 matchings in the eight-classmate example and runs the tests. It works offline with the Python standard library. [Reproduce the larger calculations or rebuild the PDF](REPRODUCE.md).

For the smaller rise-and-fall example on page 3, open [the interactive puzzle](https://rafidabd.github.io/Rafidabd/when-80/two-quiz-lists.html) or open [the local file](../../docs/when-80/two-quiz-lists.html) after downloading the repository. Leave out A, then B too.

## Where the original question went

In the [October pilot](RESULTS.md), marks and standing moved in opposite directions in **148 of 814** comparisons where both changed. The pilot used 20 histories, with 14 to 18 students in each matched group. The public files let you check the arithmetic of that table. Reconstructing it from marks would require [private records](DATA.md).

My [tracker](../../projects/bangladesh-academic-analytics-system/README.md) could show two rising arrows with the same group size beside each. I'd want it to tell me whether the people changed. The [classroom exercise](CLASSROOM.md) lets two readers find the problem for themselves using only invented marks.

## How I worked on this

I built the Bangladesh Academic Analytics System (BAAS) to keep track of my own marks. For the pilot I collected and transcribed 20 quiz histories. Reading my own report cards helped me spot a problem with using the totals. At Notre Dame College, a Sent Up result carries earlier marks forward. Comparing those totals as separate exams would count some work twice. I went back to the individual quizzes and matched the students present at both ends of each comparison.

The [research notes](PROGRESS.md) show how the question changed and where a proof needed correcting. The formula gave the right minimum, but its instructions could ask for more rows than the example contained. The [test](code/test_manuscript.py) now removes the rows and recalculates the percentiles for all 72 matchings in that example.

I used ChatGPT to help develop the proofs, construct examples, write and test code, compare sources and draft the paper.
