"""Deliberately small, inspectable cases. No third-party libraries needed."""
from itertools import permutations, combinations
from itertools import product
from random import Random
import unittest

import three_quizzes as t
from check_small import direct,tables,as_cost,arrows


class Tests(unittest.TestCase):
    def test_paper(self):
        first,second=t.CLASS_I,t.CLASS_II
        self.assertEqual(tables(first),tables(second))
        for group,k in [(first,1),(second,2)]:
            self.assertEqual(t.percentiles(t.FOCAL,group),(37.5,62.5,37.5))
            r=t.analyze(t.FOCAL,group)['erase']
            self.assertEqual(r['separate'],[1,1])
            self.assertEqual([r['best'],r['linked'],r['worst']],[1,k,2])
        self.assertNotIn('linked',t.pair_bounds(t.FOCAL,*tables(first))['erase'])

    def test_scaling(self):
        for r in [1,2,3,5,9]:
            groups=[g[:2]*r+g[2:] for g in (t.CLASS_I,t.CLASS_II)]
            self.assertEqual(tables(groups[0]),tables(groups[1]))
            self.assertEqual([t.analyze(t.FOCAL,g)['erase']['linked'] for g in groups],
                             [r,2*r])

    def test_same_minimum_different_counts(self):
        rows=[(70,75,70),(70,75,70),(80,75,80)]
        r=t.pair_bounds(t.FOCAL,*tables(rows),counts=True)['erase']
        self.assertEqual((r['best'],r['worst']),(1,1))
        self.assertEqual((r['counts']['worst'][1],r['counts']['best'][1]),(1,2))

    def test_flat_both_counterexample(self):
        first=[(80,70,75),(75,70,70),(70,80,80)]
        second=[(80,70,70),(75,70,75),(70,80,80)]
        self.assertEqual(tables(first),tables(second))
        counts=[]
        for g in (first,second):
            self.assertEqual(arrows(t.FOCAL,g),(1,-1))
            counts.append(sum(arrows(t.FOCAL,p)==(0,0) for p in combinations(g,2)))
            self.assertEqual(t.analyze(t.FOCAL,g)['erase']['linked'],1)
        self.assertEqual(counts,[0,1])

    def test_mismatch(self):
        with self.assertRaises(ValueError):
            t.pair_bounds(t.FOCAL,[(70,60)],[(65,80)])

    def test_flat(self):
        with self.assertRaises(ValueError):
            t.analyze(t.FOCAL,[(75,75,80)])

    def test_empty_and_nonnumeric(self):
        for peers in [[],[(90,90)],[(True,90,90)],[(0,None,1)],[(1,float('nan'),1)]]:
            with self.assertRaises(ValueError):
                t.analyze(t.FOCAL,peers)

    def test_keep_a_peer(self):
        r=t.pair_bounds(t.FOCAL,*tables(t.CLASS_I[:2]))['erase']
        self.assertEqual(r['best'],1)
        self.assertIsNone(r['worst'])

    def test_joint_can_exceed_sum(self):
        group=[(80,70,80),(80,80,70),(85,85,65),(90,90,90)]
        r=t.analyze(t.FOCAL,group)['erase']
        self.assertEqual(r['separate'],[1,1])
        self.assertEqual(r['linked'],3)

    def test_half_tie(self):
        group=[(80,75,70),(90,90,90)]
        r=t.analyze(t.FOCAL,group)
        self.assertEqual(r['delta_half_places'],(1,1))
        self.assertEqual(r['erase']['linked'],1)
        self.assertIsNone(r['reverse']['linked'])

    def test_flip_both(self):
        group=[(80,70,80),(75,80,75),(90,90,90)]
        self.assertEqual(t.analyze(t.FOCAL,group)['reverse']['linked'],1)

    def test_richer_scale(self):
        # Vary focal marks, use repeated and distinct middle marks, enumerate all
        # within-score links, and brute force every kept group for each linkage.
        rng=Random(175)
        tested=0
        for _ in range(150):
            f=tuple(rng.choice([1,2,3]) for _ in range(3))
            group=[(rng.randrange(5),rng.randrange(3)+1,rng.randrange(5))
                   for _ in range(rng.randrange(3,7))]
            if direct(f,group) is None:
                continue
            tested+=1
            left,right=tables(group)
            bounds=t.pair_bounds(f,reversed(left),right)
            blocks={m:[z for y,z in right if y==m] for m in sorted({p[1] for p in group})}
            order=[x for m in blocks for x in left if x[1]==m]
            outcomes=[]
            for cols in product(*(set(permutations(v)) for v in blocks.values())):
                rows=[(x,y,z) for (x,y),z in zip(order,[v for c in cols for v in c])]
                outcomes.append(direct(f,rows))
            for key,k in [('erase',2),('reverse',5)]:
                costs=[a[k] for a in outcomes]
                self.assertEqual((min(costs),max(costs)),
                                 tuple(as_cost(bounds[key][s]) for s in ('best','worst')))
        self.assertGreater(tested,60)

    def test_distinct_middle_determines_links(self):
        rows=[(80,70,80),(70,71,70),(90,90,90)]
        r=t.pair_bounds(t.FOCAL,*tables(rows))['erase']
        self.assertEqual(r['best'],r['worst'])


if __name__=='__main__':
    unittest.main()
