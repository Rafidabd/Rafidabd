"""Test what fails when a condition of the result is dropped."""
from itertools import permutations, combinations
import unittest

from interval import possible_minima, Result
from three_quizzes import pair_bounds, analyze
from verify import direct, margins, signs, OWN
from adversarial import order, OWN as ALT, check_interval, BINARY, check_ties


def exact_counts(rows):
    """Rescore each retained class for every permitted omission size."""
    d, e = signs(rows)
    def ok(s):
        a, b = signs(s)
        return a*d<=0 and b*e<=0
    return [sum(ok(s) for s in combinations(rows,len(rows)-k)) for k in range(len(rows))]


def ring():
    # A fifth peer above the focal student stays outside the four-way join.
    # Differing outer marks make every row distinguishable.
    first = (80,60,81,61)
    last = (82,62,83,63)
    for sigma in permutations(range(4)):
        rows = tuple((a,70,last[j]) for a,j in zip(first,sigma)) + ((90,90,90),)
        allowed = all(j in (i,(i+1)%4) for i,j in enumerate(sigma))
        yield rows,allowed


class Limits(unittest.TestCase):
    def test_partial_linkage_breaks_gap_free_claim(self):
        all_costs,limited = set(),[]
        for rows,allowed in ring():
            self.assertEqual(signs(rows),(1,-1))
            k = direct(rows)[0]
            all_costs.add(k)
            if allowed:
                limited.append(k)
        self.assertEqual(all_costs,{2,3,4})
        self.assertEqual(sorted(limited),[2,4])
        self.assertEqual(possible_minima(OWN,*margins(rows)),Result(2,4,False))

    def test_success_counts_can_skip_integers_even_without_ties(self):
        # One high first mark and one high last mark share a middle block.
        counts,mins=set(),set()
        for high in range(4):
            rows=tuple((80 if i==0 else 70,70,80 if i==high else 70) for i in range(4))
            counts.add(exact_counts(rows)[2])
            mins.add(direct(rows)[0])
        self.assertEqual(counts,{1,3})
        self.assertEqual(mins,{1,2})

    def test_switching_identical_rows_keeps_multiplicity(self):
        rows=((80,70,80),)*2+((70,70,70),)*2+((90,90,90),)
        ans=analyze(OWN,rows,counts=True)['erase']['counts']
        self.assertEqual(ans['linked'],exact_counts(rows))
        self.assertEqual(ans['linked'][3],3)

    def test_full_omission_never_qualifies(self):
        rows=((80,70,70),(70,70,80))
        ans=analyze(OWN,rows)
        self.assertIsNone(ans['erase']['linked'])
        # Another matching is feasible. Endpoints alone would lose this detail.
        self.assertEqual(possible_minima(OWN,*margins(rows)),Result(1,1,True))

    def test_equal_middle_counts_do_not_validate_identifiers(self):
        # A caller could have two distinct sets of people. Input pairs alone
        # contain no identities. Both real-world stories give the same output.
        first = {'a':(80,70),'b':(70,70),'c':(90,90)}
        last = {'a':(70,80),'b':(70,70),'c':(90,90)}
        other = dict(zip(('d','e','f'),last.values()))
        self.assertTrue(first.keys().isdisjoint(other))
        self.assertEqual(pair_bounds(OWN,first.values(),last.values()),
                         pair_bounds(OWN,first.values(),other.values()))

    def test_smoke_check_independent_recurrence(self):
        small=check_interval(BINARY,4)
        self.assertEqual(small['classes'],494)
        self.assertEqual(check_ties(3)['classes'],3654)

    def test_rank_orders_with_ties(self):
        for r in (((10,63,35.5),(65,58,42)),((47.5,65,36),),((45,61,32),(49,66,44))):
            self.assertEqual(order(r),signs(r,ALT))


if __name__=='__main__':
    unittest.main()
