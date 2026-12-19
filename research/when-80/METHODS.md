# How I count a change in standing

[Working paper](manuscript/When80.pdf) · [Run the code](REPRODUCE.md) · [Pilot results](RESULTS.md)

A mark of 75 in a group of five could put me at the top, the bottom or right in the middle. To plot one point I need to know who else is on that paper. To connect two points I need to know who stayed.

## The October pilot used pairs

For each pair of consecutive quizzes I kept students with numerical marks on both. Each comparison stayed within a subject, paper and report period. I used the individual marks because the weighted totals on later reports can count earlier work again. A missing mark did not become a zero.

I calculated each student's midpoint percentile using the same people at both ends. With $L$ lower marks, $T$ tied marks **including the student's own**, and $n$ people in the matched group, the percentile is

$$
p=100\frac{L+T/2}{n}.
$$

For each student I took the later value minus the earlier one, once for marks and once for percentiles. If either change was zero, the comparison stayed out of the directional count. Opposite signs meant disagreement. The published calculation treated stored numerical marks on a common 100-point scale. Checking the original scale and paper comparability remains important before extending it.

I repeated the count using two alternatives.

- Require absolute changes of at least five marks and ten percentile points.
- Replace the percentile with a standardized score for each quiz in that matched group. Subtract the mean and divide by the group's standard deviation. A quiz with no spread gives no usable standardized score. Count only comparisons where both raw and standardized scores move.

The pilot had 20 histories, 57 pairs and 936 student comparisons. The group sizes of 14–18 describe the pairs actually used. A different set of classmates can qualify for the next pair. That's why simply drawing a line through three pairwise results can give the middle quiz two different points.

## The paper uses a common group for all three quizzes

The question now is how many of the **same classmates** would have to be left out on all three quizzes to change both directions. I stay, and at least one classmate stays. A proposed omission is a sensitivity check. Nobody's record is changed.

1. Start with my three marks and one complete roster of classmates. Both initial changes must be nonzero.
2. Give me one unit for each classmate below me, half for a tie and zero for each above me. On a fixed roster, a change in the sum has the same sign as a change in percentile. The fixed self-tie cancels.
3. To **erase** both directions, each step must become flat or go the other way. To **reverse** both, each must go strictly the other way. Solve those two questions separately.
4. For a known matching, minimize the size of the omitted group. If no permitted group works, report that separately. With unknown links, ask which finite minima can occur and whether any matching fails.

### What is missing from the two lists?

One list gives each classmate's first and middle marks. The other gives their middle and last marks. My own row has already been taken out. Only identical middle marks may be matched. Every bijection inside each such block must be allowed, independently of the other blocks. Equal middle-mark counts alone cannot tell us whether the lists came from the same students.

### Which result applies?

**Any number of ties.** Orient the two changes for each classmate so that a positive contribution supports the original direction. Within each block, sorting those two columns in the same order maximizes the number of successful sets at each size. Opposite order minimizes it. The two extremes needn't reveal all possible minima. See [the general algorithm](code/three_quizzes.py) and Proposition 1, page 4.

**At most one tie change per step.** A classmate changes tie status if they tie me on exactly one quiz in that pair. One peer can enter and a different peer can leave on the next step. If one enters while another leaves on the *same* step, that counts as two. Under the one-change condition, every integer between the smallest and largest finite minima occurs. The finite set can also be empty. See [the interval algorithm](code/tie_interval.py) and Proposition 2, pages 5–7.

The general implementation counts half-places as integer units. Doubling both a contribution and its threshold preserves the comparison. The interval implementation rounds only under the tie-change condition. With more changes, use the general bounds or enumerate the possible links.

### A check on the proof

In the construction on page 6, the $U$ selected rows already include $D$ rows helping both steps. When $U<A$, take $F-U-D$ further rows of type $(0,1)$. The worked example on page 8 has just one such row available. [The test](code/test_manuscript.py) selects actual classmates, recomputes the retained percentiles using fractions and compares the result with exhaustive search.

## What the calculations leave open

No comparison establishes learning, exam difficulty or anyone's official position at NDC. The quiz pairs overlap and students recur. I have no basis for treating the possible links as equally likely. The [data note](DATA.md) explains what readers can verify. The [discussion on page 11](manuscript/When80.pdf) lists the related work and the question of priority.
