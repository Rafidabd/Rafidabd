# Reproducing the calculations

[Research overview](README.md) · [Working paper](manuscript/When80.pdf) · [Assumptions](METHODS.md)

Download the repository and extract it first. The commands below start at its root. If you are already in `research/when-80`, use `python3 check.py` instead of the longer path. On Windows, `py -3` can replace `python3` if it selects Python 3.10 or newer.

## First run

```sh
python3 research/when-80/check.py
```

No account, external data, Flask installation or package download is needed. The scripts use the Python standard library. Run with `-v` to list the tests. The basic and full checks have run in isolated Python 3.12 and 3.13 environments. To print just the examples, run `python3 research/when-80/code/examples.py`.

The short run calculates these results before running the tests.

| Example | Expected result |
| --- | --- |
| [Five fictional students](RESULTS.md#five-fictional-students) | A mark falls from 70 to 60 while the percentile rises from 30 to 70. |
| Table 1, page 2 | Both endings give 80, 70, 60. The minima for erasure are 3 and 1. |
| Table 2, page 8, erasure | The minimum is 2 in 24 matchings, 3 in 36 and 4 in 12. All 72 allow erasure. |
| Table 2, strict reversal | 16 matchings require four omissions. The other 56 make reversal impossible. |

A matching links individual rows. Two rows carrying the same mark can belong to different people. Counting all labelled matchings gives 72 here. These counts say nothing about which matching was more likely.

Expect **50 passing tests**. The paper reports 44. The [six additional checks](code/test_public.py) cover the reader examples, the two ways to call the algorithms, the subject totals and the units in Table 4.

## Rebuild the results from fictional marks

```sh
python3 research/when-80/check.py --full
```

Allow several minutes. The command reruns the quick checks and compares four newly computed JSON objects with the saved results. It leaves the reference files alone. A mismatch stops the run with a nonzero exit code.

| Program | Reference file | What to compare |
| --- | --- | --- |
| [check_small.py](code/check_small.py) | [validation.json](expected/validation.json) | 116,740 checks of both extreme counts by list pair, omission size and rule, with 1–4 peers. |
| [verify.py](code/verify.py) | [verification.json](expected/verification.json) | Table 1 and the no-tie cases. With ties unrestricted, 84,466 eligible list pairs include 982 erasure gaps and 82 reversal gaps. |
| [adversarial.py](code/adversarial.py) | [stress.json](expected/stress.json) | 692,840 count checks with five peers and 245,224 no-tie checks across two further grids. |
| [enumerate_examples.py](code/enumerate_examples.py) | [examples.json](expected/examples.json) | The two grids in Table 4 on page 10. Check every finite minimum and whether failure occurs. |

A Table 4 check is one pair of lists under one rule. There are 32,668 eligible pairs on one grid and 189,324 on the other. Counting both rules gives **443,984 checks**, including 422,196 with a tie involving the focal student. The grids overlap. These are computational checks, not student observations.

To inspect a mismatch, run the named program directly, for example `python3 research/when-80/code/enumerate_examples.py`. Compare the printed values with the corresponding file. The independently scored examples first evaluate complete histories, then group them by their observed pairs of lists.

## Use the functions

From `research/when-80/code`, try the following in Python.

```python
from examples import ME, adjacent
from three_quizzes import pair_bounds
from tie_interval import possible

left, right = adjacent()
print(possible(ME, left, right))
print(possible(ME, left, right, strict=True))
bounds = pair_bounds(ME, left, right)["reverse"]
print(bounds["best"], bounds["worst"])
```

Expected output

```text
Interval(low=2, high=4, can_fail=False)
Interval(low=4, high=4, can_fail=True)
4 None
```

The final two lines describe the same strict reversal problem. Four is the only **finite** minimum. Some matchings fail, so the overall worst case is `None`.

- If you know each complete history, use [three_quizzes.analyze](code/three_quizzes.py) and read the `linked` result.
- For two unlinked lists with arbitrary ties, [three_quizzes.pair_bounds](code/three_quizzes.py) gives extremes. Pass `counts=True` for counts by exact omission size. A gap between finite minima is possible.
- Under the tie-change condition, [tie_interval.possible](code/tie_interval.py) returns all finite minima as an interval and a flag for impossible matchings. Two missing endpoints mean every matching fails. [interval.py](code/interval.py) checks the special case without ties against the student.

## Optional checks

**Arithmetic lemmas.** With the Z3 executable on your PATH, run `python3 research/when-80/check.py --z3`. Each of the 13 queries in [lemmas.smt2](code/lemmas.smt2) seeks a counterexample. The expected answer is `unsat` each time. The queries were checked using Z3 4.13.3. The checks assume the stated premises. They do not establish independence of the blocks or verify the full proof.

**Manuscript.** A current TeX Live installation with XeLaTeX, Latin Modern Math and the packages named in [When80.tex](manuscript/When80.tex) can rebuild the [11-page paper](manuscript/When80.pdf). Lora and IBM Plex Sans are bundled with their licenses. In a fresh copy, run twice for cross-references. This writes the PDF in that copy.

```sh
cd research/when-80/manuscript
xelatex -no-shell-escape -halt-on-error When80.tex
xelatex -no-shell-escape -halt-on-error When80.tex
```

Compare the text, tables and page references. Build dates and font metadata can change the PDF bytes.

## Check the classroom materials

The [classroom pilot](TRIAL_PROTOCOL.md) uses a separate response summary script. These nine tests use invented responses. They run independently of the 50 research tests.

```sh
python3 -m unittest discover -s research/when-80 -p test_trial_summary.py
python3 research/when-80/trial_summary.py research/when-80/TRIAL_RESULTS_TEMPLATE.csv
```

The CSV in this repository contains only a header. The second command should report that no responses are recorded.

## What stays private

The [published subject table](RESULTS.md) contains aggregate counts. The tests add the seven rows and check the printed percentages. They cannot reconstruct the 57 matched quiz pairs, assess whether private records are accurate or establish that the sample represents the college. See [data scope](DATA.md).
