# When 80 Doesn't Mean the Same

**Rafid Abdullah** · Notre Dame College, Dhaka · Working paper, 19 December 2026

[Read the paper (PDF)](manuscript/When80.pdf) · [Run the examples](REPRODUCE.md) · [October pilot](RESULTS.md) · [Research notes](PROGRESS.md)

My program predicted at least 80 on my next maths quiz. I got 65. It was the highest mark in my group.

I could fix the prediction and still miss that last part. I wanted to draw a second line on the graph for my standing. Then I got stuck on something I thought would be easy. If different people showed up for each quiz, where should I put the middle dot?

## A puzzle you can check on paper

Say I get **75 on all three quizzes**. Here are four fictional classmates. The last two columns are two possible endings.

| Classmate | Quiz 1 | Quiz 2 | Quiz 3, case I | Quiz 3, case II |
| :--- | ---: | ---: | ---: | ---: |
| A | 70 | 70 | 70 | 70 |
| B | 70 | 70 | 75 | 75 |
| C | 70 | 75 | **70** | **80** |
| D | 75 | 75 | **80** | **70** |

Cover the names. List the pairs for quizzes 1 and 2. Do the same for quizzes 2 and 3. Both endings give the same two lists. My percentile falls from **80 to 70 to 60** either way.

Now leave out C on every quiz. In case II, my percentile stays at 75 throughout. In case I, I still lose ground to B and D on the last quiz. I'd have to leave them out too.

**How few classmates can I leave out to stop both drops?** The answer can be one or three. Two can work, but it can never be the minimum for these lists.

## What the paper shows

- **With any number of ties**, matching the two lists in two particular orders gives sharp lower and upper bounds on how many sets of each size will work. See page 4.
- **If at most one classmate enters or leaves a tie with me on each step**, every integer between the smallest and largest finite minima occurs. A classmate who stays tied doesn't count as a change. See pages 5–7.
- **Two changes on one step can leave a gap.** Five classmates give a minimum of two or four, never three. See page 9.

The calculation keeps the same classmates across all three quizzes and always leaves at least one with me. It allows every pairing at the exact same middle mark. I check separately whether any matching makes the task impossible. The [method notes](METHODS.md) explain the assumptions.

## Try it

From the repository root, with Python 3.10 or newer, run

```sh
python3 research/when-80/check.py
```

The command prints the two endings above, tries all 72 matchings in the eight-classmate example and runs the tests. It works offline with the Python standard library. [Reproduce the larger calculations or rebuild the PDF](REPRODUCE.md).

For the smaller rise-and-fall example on page 3, open [two-quiz-lists.html](../../docs/when-80/two-quiz-lists.html) in a browser after downloading the repository. Try leaving out A, then B too.

## Where the original question went

In the [October pilot](RESULTS.md), marks and standing moved in opposite directions in **148 of 814** comparisons where both changed. The pilot used 20 histories, with 14 to 18 students in each matched group. The public files let you check the arithmetic of that table. Reconstructing it from marks would require [private records](DATA.md).

The December paper studies what can be inferred when the links between two lists are missing. All its worked examples are fictional. The paper grew out of my [academic analytics project](../../projects/bangladesh-academic-analytics-system/README.md). The proposed display hasn't been evaluated with students.

## Status and contributions

The tracker, the quiz experience and the original question are mine. I used ChatGPT to help develop the arguments, construct examples, write and test code, compare sources and draft the paper and documentation. The proofs await independent mathematical review. I haven't established priority for the interval result.
