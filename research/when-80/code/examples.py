"""Walk through the public examples. All scores here are fictional.

This file needs only Python 3.10+ and the other modules in this directory.
It reads no personal files. It is safe to run from outside this folder.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product

from three_quizzes import analyze, percentiles
from tie_interval import possible

# In each column the first student is the one whose percentile we follow.
TWO_QUIZZES = ((70, 60, 80, 90, 100), (60, 40, 50, 55, 80))

# Table 1. Only the last marks of C and D are swapped.
ME = (75, 75, 75)
CASE_I = ((70, 70, 70), (70, 70, 75), (70, 75, 70), (75, 75, 80))
CASE_II = ((70, 70, 70), (70, 70, 75), (70, 75, 80), (75, 75, 70))

# Table 2. Each row gives a middle mark, first marks and last marks.
# The lists have no known links within a middle mark.
BLOCKS = (
    (70, (70, 70, 80), (70, 80, 80)),
    (75, (70, 75),     (75, 80)),
    (80, (70, 70, 80), (70, 70, 80)),
)


def midpoint(column):
    """Mid-percentile for the first student, including their self-tie."""
    mark = column[0]
    below = sum(score < mark for score in column)
    return Fraction(50 * (2 * below + column.count(mark)), len(column))


def adjacent():
    left = [(a, b) for b, first, _ in BLOCKS for a in first]
    right = [(b, c) for b, _, last in BLOCKS for c in last]
    return left, right


def labelled_counts():
    """Enumerate all labelled links and solve each known roster by dynamic programming."""
    erased, reversed_ = Counter(), Counter()
    # Repeated marks correspond to distinct classmates, so keep duplicate permutations.
    choices = [permutations(last) for _, _, last in BLOCKS]
    for arrangement in product(*choices):
        rows = [(a, b, c) for (b, first, _), order in zip(BLOCKS, arrangement)
                for a, c in zip(first, order)]
        answer = analyze(ME, rows)
        erased[answer["erase"]["linked"]] += 1
        reversed_[answer["reverse"]["linked"]] += 1
    return erased, reversed_


def describe():
    first, second = TWO_QUIZZES
    print("Five fictional students")
    print(f"  Mark {first[0]} -> {second[0]}. Mid-percentile {midpoint(first)} -> {midpoint(second)}.")
    print("Table 1 | Same lists, different classmates")
    for name, rows in (("I", CASE_I), ("II", CASE_II)):
        ranks = " -> ".join(f"{p:g}" for p in percentiles(ME, rows))
        cost = analyze(ME, rows)["erase"]["linked"]
        print(f"  Case {name}: {ranks}. Minimum to stop both drops = {cost}.")
    left, right = adjacent()
    counts, strict = labelled_counts()
    lo, hi, erase_fail = possible(ME, left, right)
    slo, shi, strict_fail = possible(ME, left, right, strict=True)
    print(f"Table 2 | {sum(counts.values())} labelled matchings")
    for rule, data, low, high, can_fail in (
        ("Erase", counts, lo, hi, erase_fail),
        ("Reverse", strict, slo, shi, strict_fail),
    ):
        expected = set(range(low, high + 1)) if low is not None else set()
        if can_fail:
            expected.add(None)
        if set(data) != expected:
            raise ArithmeticError(f"{rule} formula and enumeration disagree")
        for k in sorted(expected - {None}):
            print(f"  {rule}: minimum {k} in {data[k]} matchings")
        print(f"  {rule}: impossible in {data[None]} matchings")


if __name__ == "__main__":
    describe()
