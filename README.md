![Rafid Abdullah, Rangpur, Bangladesh. A knight follows an L-shaped path across the board.](assets/rafid.svg)

I'm Rafid, from Rangpur, Bangladesh. At Notre Dame College in Dhaka, I kept score in two places. I ran the chess club and wrote a [Python program](projects/bangladesh-academic-analytics-system/README.md) to track my marks.

It predicted **at least 80** on my next maths quiz. I got **65**.

Then I asked around. Nobody in my group had scored higher. Even a perfect prediction would have missed that part.

[Try the graph](https://rafidabd.github.io/Rafidabd/when-80/#context) · [Read the 11-page paper](research/when-80/manuscript/When80.pdf) · [Run the checks](research/when-80/REPRODUCE.md) · [Open the tracker demo](https://aas-admissions-demo-rfd.onrender.com)

## Where would you put the middle dot?

Suppose I score **75, 75, 75**. I plot my percentile against everyone who took each pair of quizzes. Both lines go up. Four people count each time. So why do I have two dots for Quiz 2?

![Fictional example. My percentile rises from 37.5 to 50 for the first pair and from 25 to 37.5 for the second.](assets/quiz-pairs.svg)

<details>
<summary><strong>Keep only the people who took all three. Which way does the line go?</strong></summary>

![With the same three people, my percentile falls from 50 to 33.3 to 16.7.](assets/same-group.svg)

**Down. Twice.** Call the four classmates A, B, C and D. C missed the last quiz. D missed the first. On the middle quiz, C scored below me and D scored above me. Swapping them changed my percentile by 25 points without changing the group size.

Of the two classmates who took all three, one caught up with me and then passed me. The other was ahead the whole time. [Check the five fictional score histories](research/when-80/CLASSROOM.md).

</details>

## [When 80 Doesn't Mean the Same](research/when-80/README.md)

I compared consecutive quiz marks from 20 students who shared their report cards. In [148 of 814 comparisons](research/when-80/RESULTS.md) where both the mark and the student's standing changed, they moved in opposite directions.

Then I tried covering the names. In a [fictional example on page 2](research/when-80/manuscript/When80.pdf), my percentile falls from 80 to 70 to 60. Swap two classmates' last marks and all three numbers stay put. But in one version, leaving out **one** classmate stops both drops. In the other, it takes **three**.

[Try the swap](https://rafidabd.github.io/Rafidabd/when-80/two-quiz-lists.html#two-drops) · [Data and limits](research/when-80/DATA.md) · [How I worked on this](research/when-80/README.md#how-i-worked-on-this)

<details>
<summary><strong>The formula said three. The instructions asked for a row that didn’t exist.</strong></summary>

On page 8, the minimum really is three. But an earlier draft of the proof told me to cross out two rows of one kind. There was only one. A classmate who helped on both steps had been counted twice.

That changed what needed testing. For all 72 ways to match the rows in that example, the [test](research/when-80/code/test_manuscript.py) now checks which rows can actually be removed and recalculates the percentiles. [The correction](research/when-80/PROGRESS.md)

</details>

## A few things I've built

**[Bangladesh Academic Analytics System](projects/bangladesh-academic-analytics-system/README.md)** started in the terminal. The [forecast](projects/bangladesh-academic-analytics-system/modules/intelligence/prediction.py) gives [50% of the weight](projects/bangladesh-academic-analytics-system/config/config.json) to the latest result, 30% to the average and 20% to a trend estimate. The public Flask code is an earlier snapshot. The [newer demo](https://aas-admissions-demo-rfd.onrender.com) uses fictional records.

**[Apartment Ledger](https://github.com/Rafidabd/apartment-ledger)** grew out of one question in our flat. When the caretaker gave someone cash, did it come from our shared fund or his pocket? The Flask and SQLite app keeps those debts separate. I can type groceries in বাংলা or English.

**[NIRAPOD](projects/nirapod/README.md)** is a Bangla-first prototype for suspicious messages. If a text asks for a one-time password, I want to show the exact request that raised the warning. The code is private for now.

**[unwind.](https://rafidabd.github.io/unwind-playground/)** started while I was waiting for the tracker and NIRAPOD to load. You can build a marble run or put things under a hydraulic press. [Source](https://github.com/Rafidabd/unwind-playground)

<details>
<summary>My first Python projects</summary>

[Student Performance Tracker](https://github.com/Rafidabd/student-performance-tracker) handles marks, rankings, charts and CSV reports. [Expense Tracker CLI](https://github.com/Rafidabd/expense-tracker-cli) saves purchases to JSON. I kept both here because they're the first versions of problems I still work on.

</details>

## Away from the screen

I joined the Notre Dame Chess Club as a volunteer and became its president. At our 10th National Chess Carnival, I led 23 organizers across campus. We set up one room with a laptop, walkie-talkies and a running log. Every half hour, each area checked in. If something couldn't wait, volunteers could act first and write it down afterward.
