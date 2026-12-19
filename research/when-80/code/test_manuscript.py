"""Check the worked tables in the manuscript by rescoring retained sets.

The reference calculation below uses exact rational ranks. It has no
dependence on the sign formulas, the rounding argument or the overlap bounds.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import ceil, floor
import unittest
from tie_interval import possible, Interval
from three_quizzes import pair_bounds

# Each tuple gives the middle mark, first marks and last marks. The
# positions on the left and right are separate before choosing a matching.
BLOCKS = ((70, (70,70,80), (70,80,80)),
          (75, (70,75),    (75,80)),
          (80, (70,70,80), (70,70,80)))
FOCAL = (75,75,75)


def scores(values, my_mark=75):
    return sum((Fraction(1) if z < my_mark else Fraction(1,2)
                if z == my_mark else Fraction(0)) for z in values)


def pct(values):
    return 100 * (Fraction(1,2) + scores(values)) / (1 + len(values))


def report(rows):
    """Try every proper subset. Return minima under erasure and reversal."""
    def shifts(chosen):
        a,b,c = [pct(col) for col in zip(*chosen)]
        return b-a,c-b
    d,e = shifts(rows)
    if d == 0 or e == 0:
        raise ValueError('Undefined direction')
    best = [None,None]
    for k in range(1,len(rows)):
        for retained in combinations(rows, len(rows)-k):
            f,g = shifts(retained)
            if f*d <= 0 and g*e <= 0:
                if best[0] is None:
                    best[0] = k
                if f*d < 0 and g*e < 0 and best[1] is None:
                    best[1] = k
    return tuple(best)


def matchings():
    # Duplicate marks at different positions still represent distinct peers.
    for arrangement in product(*(permutations(last) for _,_,last in BLOCKS)):
        yield tuple((a,b,c) for (b,first,_),last in zip(BLOCKS,arrangement)
                    for a,c in zip(first,last))


def observed(rows):
    return tuple((a,b) for a,b,c in rows), tuple((b,c) for a,b,c in rows)


def parameters(rows, strict):
    # The worked example always falls twice. Use credit differences directly.
    rd = floor if strict else ceil
    vectors = []
    for row in rows:
        a,b,c = (scores((v,)) for v in row)
        vectors.append((rd(a-b),rd(b-c)))
    return (sum(x == 1 and y >= 0 for x,y in vectors),
            sum(y == 1 and x >= 0 for x,y in vectors),
            vectors.count((1,1)))


class Manuscript(unittest.TestCase):
    def test_middle_dot(self):
        self.assertEqual([pct(v) for v in ((70,82,90),(75,83,60))],
                         [Fraction(75,2),50])
        self.assertEqual([pct(v) for v in ((75,83,90),(80,85,60))],
                         [25,Fraction(75,2)])
        self.assertEqual(pct((75,83,60,90)),40)
        self.assertEqual([pct(v) for v in ((70,82),(75,83),(80,85))],
                         [50,Fraction(100,3),Fraction(50,3)])

    def test_tables_do_not_change(self):
        left,right = observed(next(matchings()))
        counts = Counter()
        for rows in matchings():
            l,r = observed(rows)
            self.assertEqual(Counter(l),Counter(left))
            self.assertEqual(Counter(r),Counter(right))
            self.assertEqual(tuple(map(scores,zip(*rows))),
                             (Fraction(11,2),4,Fraction(7,2)))
            counts[tuple(sorted(rows))] += 1
        self.assertEqual((sum(counts.values()),len(counts)),(72,8))

    def test_all_joint_values_and_omissions(self):
        seen = defaultdict(set)
        outcomes = Counter()
        for rows in matchings():
            direct = report(rows)
            outcomes[direct] += 1
            u,v,d = parameters(rows,False)
            self.assertEqual(parameters(rows,True),(u-1,v-1,0))
            seen[u,v,d].add(direct)
        self.assertEqual(set(seen),set(product((1,2),(2,3),(0,1))))
        for (u,v,d),answers in seen.items():
            self.assertEqual(answers,{(3-d+max(0,2-u),4 if (u,v)==(2,3) else None)})
        self.assertEqual(outcomes,Counter({(2,None):16,(2,4):8,
                          (3,None):28,(3,4):8,(4,None):12}))

    def test_construct_omissions_from_the_proof(self):
        # Count the actual rows selected in each block. Verify the retained
        # percentiles independently, including cases with a double and U<A.
        exercised = set()
        for rows in matchings():
            for strict, optimum in enumerate(report(rows)):
                rd = floor if strict else ceil
                types = defaultdict(list)
                for index, row in enumerate(rows):
                    a,b,c = (scores((v,)) for v in row)
                    types[rd(a-b),rd(b-c)].append(index)
                u,v,d = parameters(rows,strict)
                A,B = 2,1
                if u+v < A+B:
                    self.assertIsNone(optimum)
                    continue
                self.assertIsNotNone(optimum)
                exercised.add((strict, u<A, d))
                # g is the number of (1,-1) swaps, negative for (-1,1).
                g = max(A-u,0)-max(B-v,0)
                requested = {(1,1):d,(1,0):A-d-g,(0,1):B-d+g,
                             (1,-1):max(0,g), (-1,1):max(0,-g)}
                omit = set()
                for kind, count in requested.items():
                    self.assertTrue(0 <= count <= len(types[kind]))
                    omit.update(types[kind][:count])
                self.assertEqual(len(omit),optimum)
                kept = [row for i,row in enumerate(rows) if i not in omit]
                a,b,c = (pct(col) for col in zip(*kept))
                self.assertTrue(a < b < c if strict else a <= b <= c)
        self.assertIn((0,True,1),exercised)
        self.assertIn((1,True,0),exercised)

    def test_general_and_interval_code(self):
        pair = observed(next(matchings()))
        self.assertEqual(possible(FOCAL,*pair),Interval(2,4,False))
        self.assertEqual(possible(FOCAL,*pair,strict=True),Interval(4,4,True))
        both = pair_bounds(FOCAL,*pair,counts=True)
        self.assertEqual((both['erase']['best'],both['erase']['worst']),(2,4))
        self.assertEqual((both['reverse']['best'],both['reverse']['worst']),(4,None))

    def test_rounding_boundary(self):
        # Two classmates once tied with the student now score below them.
        self.assertEqual(ceil(Fraction(-1,2)+Fraction(-1,2)),-1)
        self.assertEqual(ceil(Fraction(-1,2))+ceil(Fraction(-1,2)),0)
        # Opposite half contributions can cancel in the retained sum.
        self.assertEqual(ceil(Fraction(-1,2)+Fraction(1,2)),0)
        self.assertEqual(ceil(Fraction(-1,2))+ceil(Fraction(1,2)),1)

if __name__ == '__main__':
    unittest.main()
