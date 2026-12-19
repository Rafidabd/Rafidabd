"""Small, independently scored examples. No private records are used."""
from collections import defaultdict
from itertools import permutations, product, combinations
import unittest
from enumerate_examples import FOCAL, direct, pairs, directions, tie_changes, check_result
from tie_interval import possible, Interval

# The five-classmate example in the note. There are two distinct classes
# after ignoring permutations of peers with the same score history.
TWO_CHANGES = ((70,70,70), (70,80,70), (70,80,80), (75,70,80), (75,70,80))
ONE_CHANGE = ((70,70,70), (70,75,75), (75,75,80))
ONE_EACH_QUIZ = ((70,70,75),(70,70,80),(70,75,70),(70,80,80),(75,70,70))


def relink(rows):
    """Try all compatible bijections of actual marks within exact middle groups."""
    start, end = defaultdict(list), defaultdict(list)
    for a, b, c in rows:
        start[b].append(a)
        end[b].append(c)
    options = []
    for k in sorted(start):
        options.append({tuple(sorted((a,k,c) for a,c in zip(start[k],order)))
                        for order in permutations(end[k])})
    for groups in product(*options):
        yield tuple(sorted(r for block in groups for r in block))


def minima(rows, focal=FOCAL):
    values = [set(),set()]
    for linked in relink(rows):
        scores = direct(linked, focal)
        for i,v in enumerate(scores):
            values[i].add(v)
    return values


class Ties(unittest.TestCase):
    def check_pair(self, rows, focal=FOCAL):
        expected = minima(rows,focal)
        for i in (0,1):
            check_result(focal,pairs(rows),expected[i],bool(i))
        return expected

    def test_first_step_only_two_changes_suffice_for_a_gap(self):
        self.assertEqual(tie_changes(TWO_CHANGES), (2,0))
        self.assertEqual(len(list(relink(TWO_CHANGES))), 2)
        self.assertEqual(minima(TWO_CHANGES), [{2,4}, {None}])
        with self.assertRaises(ValueError):
            possible(FOCAL,*pairs(TWO_CHANGES))

    def test_illustrated_counts_and_only_successful_sets(self):
        a,b,c,d,e=TWO_CHANGES
        for rows, winners in [(TWO_CHANGES,{(1,2,3,4)}),
                              (((70,70,80),b,c,(75,70,70),e),{(0,2),(0,1,2,4)})]:
            scores = [sum(1 if v<75 else .5 if v==75 else 0 for v in column)
                      for column in zip(*rows)]
            self.assertEqual(scores,[4,3,2])
            actual=set()
            for n in range(1,5):
                for omit in combinations(range(5),n):
                    keep=tuple(row for j,row in enumerate(rows) if j not in omit)
                    if min(directions(keep,FOCAL))>=0:
                        actual.add(omit)
            self.assertEqual(actual,winners)

    def test_one_entrant_and_one_departure(self):
        self.assertEqual(tie_changes(ONE_CHANGE), (1,1))
        self.assertEqual(self.check_pair(ONE_CHANGE),[{1,2},{None}])

    def test_one_tied_peer_per_quiz_is_not_the_hypothesis(self):
        self.assertEqual([col.count(75) for col in zip(*ONE_EACH_QUIZ)], [1,1,1])
        self.assertEqual(tie_changes(ONE_EACH_QUIZ),(2,2))
        self.assertEqual(minima(ONE_EACH_QUIZ)[0], {2,4})

    def test_persistent_ties_do_not_use_up_the_allowance(self):
        rows = ONE_CHANGE + ((75,75,75),)*7
        self.assertEqual(tie_changes(rows), (1,1))
        self.assertEqual(possible(FOCAL,*pairs(rows)),Interval(1,2,False))

    def test_nonconstant_student_and_exact_middle_marks(self):
        rows = ((80,69,81),(79,70,63),(51,70,83),(68,69,60),(51,70,60),(83,90,90))
        self.check_pair(rows, (79,74,76))

    def test_keeping_a_peer_matters(self):
        rows=((80,70,70),(70,70,80))
        self.assertEqual(possible(FOCAL,*pairs(rows)), Interval(1,1,True))
        self.assertEqual(self.check_pair(rows)[0],{1,None})

    def test_no_permitted_omission(self):
        self.assertEqual(possible(FOCAL,[(70,80)],[(80,70)]),Interval(None,None,True))

    def test_rounding_strictly_and_weakly(self):
        # A fractional change on the retained side must never become an
        # allowable equality in a strict-reversal test.
        rows=((70,70,70),(70,75,70),(80,70,80))
        # The linked version needs one removal. The other pairing of
        # final marks at a middle mark of 70 needs two under both rules.
        self.assertEqual(self.check_pair(rows),[{1,2},{1,2}])
        self.assertEqual(self.check_pair(rows[:2]),[{1},{None}])

    def test_flat_step_rejected(self):
        with self.assertRaises(ValueError):
            possible(FOCAL, [(70,70)], [(70,80)])

    def test_mismatched_middle_marks_rejected(self):
        with self.assertRaises(ValueError):
            possible(FOCAL, [(70,80)], [(81,70)])

    def test_nonfinite_rejected(self):
        with self.assertRaises(ValueError):
            possible(FOCAL, [(70,float('nan'))],[(80,70)])


if __name__ == '__main__':
    unittest.main()
