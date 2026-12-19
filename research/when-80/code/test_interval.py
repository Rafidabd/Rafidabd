"""Corner cases for the claims in the companion note. Fictional marks only."""
import unittest
from itertools import permutations, product
from collections import defaultdict
from random import Random
from verify import direct, margins, OWN, GAP
from interval import possible_minima, Result
from three_quizzes import pair_bounds, percentiles


def complete(left, right):
    first, last = defaultdict(list), defaultdict(list)
    for a,b in left:
        first[b].append(a)
    for b,c in right:
        last[b].append(c)
    blocks = []
    for b,starts in first.items():
        blocks.append([tuple((u,b,w) for u,w in zip(starts,ends))
                       for ends in set(permutations(last[b]))])
    for linked in product(*blocks):
        yield tuple(row for block in linked for row in block)


def attainable(focal, tables, mode):
    return {direct(rows, focal)[mode] for rows in complete(*tables)}


class Check(unittest.TestCase):
    def test_gap(self):
        t = margins(GAP[0])
        self.assertEqual(t, margins(GAP[1]))
        self.assertEqual(attainable(OWN,t,0), {1,3})
        for rows in GAP:
            self.assertEqual(percentiles(OWN,rows), (80.,70.,60.))
        self.assertEqual([direct(r)[0] for r in GAP],[3,1])
        self.assertEqual(percentiles(OWN,GAP[1][:2]+GAP[1][-1:]),(75.,75.,75.))
        # Two peers can be omitted successfully without 2 being minimal.
        self.assertEqual(percentiles(OWN,(GAP[1][1],GAP[1][3])),(200/3,200/3,200/3))
        with self.assertRaises(ValueError):
            possible_minima(OWN,*t)

    def test_reverse_gap(self):
        rows=((70,70,75),(70,75,70),(70,80,80),(75,70,80),(80,75,70))
        self.assertEqual(attainable(OWN,margins(rows),1),{2,4})

    def test_leave_one(self):
        self.assertEqual(possible_minima(OWN,*margins([(80,70,80)])),Result(None,None,True))
        t = margins([(80,70,80),(70,70,70)])
        self.assertEqual(possible_minima(OWN,*t), Result(1,1,True))
        self.assertEqual(attainable(OWN,t,0),{1,None})

    def test_exact_middle_mark(self):
        t=margins([(80,70,80),(70,69,70),(90,90,90)])
        self.assertEqual(possible_minima(OWN,*t),Result(1,1,False))
        self.assertEqual(possible_minima(OWN,*margins([(80,70,80),(70,70,70),(90,90,90)])),
                         Result(1,2,False))

    def test_invalid(self):
        for s in [[(70,70,70)],[(70,75,80)],[(70,80,75)],[(75,80,70)],[(70,80,float('inf'))],[]]:
            with self.assertRaises(ValueError):
                possible_minima(OWN,*margins(s))
        with self.assertRaises(ValueError):
            possible_minima(OWN,[(70,80)],[(81,70)])

    def test_varying_focal(self):
        # Compare two implementations to direct relinking and a fresh rank count.
        rng=Random(514)
        focal=(56,78,69)
        for _ in range(200):
            rows = tuple((rng.choice((42.5,57)),rng.choice((74,76,80,81)),rng.choice((66,80)))
                         for j in range(rng.randint(2,7)))
            if direct(rows,focal) is None:
                continue
            t=margins(rows)
            known=pair_bounds(focal,*t,counts=True)
            for i,label in enumerate(('erase','reverse')):
                actual=attainable(focal,t,i)
                out=possible_minima(focal,*t,strict=bool(i))
                support=set() if out.low is None else set(range(out.low,out.high+1))
                if out.impossible_possible:
                    support.add(None)
                self.assertEqual(actual,support)
                self.assertEqual(known[label]['best'],out.low)
                self.assertEqual(known[label]['worst'],None if out.impossible_possible else out.high)


if __name__=='__main__':
    unittest.main()
