"""Check the reader examples and the arithmetic of the published subject table.

Only the table in RESULTS.md is used for the pilot. No student records are read.
"""
from collections import Counter
import json
from pathlib import Path
import re
import unittest

from examples import (BLOCKS, CASE_I, CASE_II, ME, TWO_QUIZZES, adjacent,
                      labelled_counts, midpoint)
from three_quizzes import analyze, pair_bounds, percentiles
from tie_interval import possible, Interval

ROOT = Path(__file__).resolve().parents[1]


class PublicExamples(unittest.TestCase):
    def test_two_quizzes(self):
        self.assertEqual([len(c) for c in TWO_QUIZZES], [5, 5])
        self.assertEqual([c[0] for c in TWO_QUIZZES], [70, 60])
        self.assertEqual(list(map(midpoint, TWO_QUIZZES)), [30, 70])
        self.assertEqual(midpoint((75, 75, 60, 80)), 50)

    def test_two_possible_histories(self):
        for p in (slice(0, 2), slice(1, 3)):
            self.assertEqual(Counter(r[p] for r in CASE_I), Counter(r[p] for r in CASE_II))
        for rows, cost in [(CASE_I, 3), (CASE_II, 1)]:
            self.assertEqual(percentiles(ME, rows), (80, 70, 60))
            self.assertEqual(analyze(ME, rows)["erase"]["linked"], cost)

    def test_which_call_answers_which_question(self):
        left, right = adjacent()
        self.assertEqual(sum(len(t[1]) for t in BLOCKS), 8)
        self.assertEqual(possible(ME, left, right), Interval(2, 4, False))
        self.assertEqual(possible(ME, left, right, strict=True), Interval(4, 4, True))
        strict = pair_bounds(ME, left, right)["reverse"]
        self.assertEqual((strict["best"], strict["worst"]), (4, None))

    def test_labelled_matches(self):
        weak, strict = labelled_counts()
        self.assertEqual(dict(weak), {2: 24, 3: 36, 4: 12})
        self.assertEqual(dict(strict), {4: 16, None: 56})

    def test_results_table_arithmetic(self):
        text = (ROOT / "RESULTS.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| ([A-Za-z]+) \| (\d+) \| (\d+) \| (\d+\.\d%) \|$", text, re.M)
        self.assertEqual(len(rows), 7)
        self.assertEqual(len({r[0] for r in rows}), 7)
        for name, count, total, pct in rows:
            self.assertEqual(f"{int(count) / int(total):.1%}", pct, name)
        opposite = sum(int(r[1]) for r in rows)
        changed = sum(int(r[2]) for r in rows)
        self.assertEqual((opposite, changed), (148, 814))
        self.assertEqual(f"{opposite / changed:.1%}", "18.2%")

    def test_table_four_units(self):
        data = json.loads((ROOT / "expected" / "examples.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data), 2)
        for grid in data.values():
            self.assertEqual(grid["table_rule_checks"], 2*grid["eligible_table_pairs"])
        self.assertEqual(sum(g["table_rule_checks"] for g in data.values()), 443984)
        self.assertEqual(sum(g["checks_on_pairs_with_a_focal_tie"] for g in data.values()), 422196)


if __name__ == "__main__":
    unittest.main()
