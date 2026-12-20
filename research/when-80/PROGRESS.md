# Research notes

[Paper](manuscript/When80.pdf) · [Reproduce the calculations](REPRODUCE.md) · [Pilot results](RESULTS.md)

These notes summarize the work by date. The dates refer to the analysis and drafts. Git records when the files were added.

## 19 December 2026 · Which rows do I actually remove?

The short proof had the right minimum but one wrong instruction. It said to take $F-U$ extra rows of type $(0,1)$. That counted a row twice whenever it helped on both steps. The number needed is $F-U-D$.

Page 8 has a case where the old instruction asks for two such rows and only one exists. The [new check](code/test_manuscript.py) actually selects the rows and recalculates the percentiles for all 72 matchings. Comparing just the final minimum wouldn't have caught that mistake.

On page 3 the same two lists give minima of r and 2r. Any one estimate has to miss by at least r/2 in one of those cases. That gives me a concrete reason to show the possible answers in the tracker.

## 18 December 2026 · Staying tied

I was counting how many classmates tied me. The more useful count was how many *started or stopped* tying me. A classmate tied on every quiz contributes zero change. When two leave a tie at once, the minimum can jump straight from two to four. The five-classmate example is on page 9.

## 17 December 2026 · Two middle dots

In one invented example, my mark of 75 on the middle quiz gave me a percentile of 50 against one group and 25 against another. Both comparisons showed a rise. Keeping only the classmates present on all three quizzes gave me two drops.

Even after fixing the roster, I still needed to know which marks belonged together. Swapping two last marks can leave both lists unchanged and change how many classmates I need to leave out.

## 14 November 2026 · Additional histories

I reported checking eleven additional histories that began as handwritten entries. The [December data note](DATA.md) explains why the public results still use the original 20 histories. The four software test histories were always separate from the pilot.

## 31 October 2026 · First count

One thing I had to sort out early was how NDC calculates report card totals. The Sent Up results include marks from earlier assessments, so they aren't three independent exams.

Across 814 comparisons where both raw marks and standing changed, the two moved in opposite directions 148 times. The [original counts](RESULTS.md) describe repeated comparisons in a volunteer group. They don't tell me how difficult a particular paper was.

## Questions for a reader

The paper is a working draft and hasn't been peer reviewed.

On page 7, varying a count inside one middle-mark block has to leave the other two counts fixed. Can you find a permitted matching where that fails?

Chen, Dinwoodie and Sullivant discuss moving a cell count one step at a time. Here the quantity is a minimum over possible omissions. Does a known result about tables with fixed margins already give the interval property for that minimum?

[Overview](README.md) · [Methods](METHODS.md)
