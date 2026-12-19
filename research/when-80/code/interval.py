"""Minimum joint omissions over all unknown links when nobody ties the focal person.

Only the two adjacent tables are required. Both tables must have the same
complete roster of m >= 1 peers, excluding the focal student. Exact middle
marks define the allowed blocks and every within-block matching is permitted.
One or more peers must stay. Python 3.10+, standard library only.
"""
from collections import Counter, defaultdict
from math import isfinite
from typing import NamedTuple


class Result(NamedTuple):
    # Every integer from low through high occurs as the MINIMUM for some linkage.
    # None in both fields means no finite minimum is possible.
    low: int | None
    high: int | None
    impossible_possible: bool  # Some linkage admits no successful removal.


def _number(a):
    if type(a) not in (int, float) or (type(a) is float and not isfinite(a)):
        raise ValueError("Marks must be finite numbers.")
    return a


def _below(score, own):
    if _number(score) == own:
        raise ValueError("Use the general method if any peer ties the focal student.")
    return int(score < own)


def _intersection(n, a, b):
    return max(0, a + b - n), min(a, b)


def _limited(m, low, high, failure):
    if low > m - 1:
        return Result(None, None, True)
    return Result(low, min(high, m - 1), failure or high > m - 1)


def possible_minima(focal, left, right, *, strict=False):
    """Return all finite minimum costs as an interval plus an infeasibility flag.

    Left and right are iterables of (q1,q2) and (q2,q3) rows. Input order
    is immaterial. A matching set of middle marks cannot certify a common
    roster. The caller must verify this separately. Time O(m) on average
    with hash tables, storage O(number of distinct middle marks).
    """
    u, v, w = map(_number, focal)
    L, R = defaultdict(Counter), defaultdict(Counter)
    for a, b in left:
        L[b][_below(b, v) - _below(a, u)] += 1
    for b, c in right:
        R[b][_below(c, w) - _below(b, v)] += 1
    if not L or L.keys() != R.keys() or any(L[b].total() != R[b].total() for b in L):
        raise ValueError("Need the same nonempty middle-mark multiset.")
    m = sum(t.total() for t in L.values())
    d, e = [sum(t[1] - t[-1] for t in table.values()) for table in (L, R)]
    if not d or not e:
        raise ValueError("Both directions must start nonzero.")
    s, t = (1 if d > 0 else -1), (1 if e > 0 else -1)
    A, B = abs(d) + int(bool(strict)), abs(e) + int(bool(strict))
    P, Q = sum(a[s] for a in L.values()), sum(b[t] for b in R.values())
    if P < A or Q < B:
        return Result(None, None, True)
    if s != t:
        lo = hi = 0
        for b in L:
            l, h = _intersection(L[b].total(), L[b][s], R[b][t])
            lo += l
            hi += h
        def cost(c):
            return max(A, B, A+B-c)
        return _limited(m, cost(hi), cost(lo), False)
    p0 = p1 = q0 = q1 = 0
    for b in L:
        n = L[b].total()
        l, h = _intersection(n, L[b][s], R[b][0])
        p0 += l
        p1 += h
        l, h = _intersection(n, L[b][0], R[b][t])
        q0 += l
        q1 += h
    F = A + B
    if p1 + q1 < F:
        return Result(None, None, True)
    # p and q vary independently in different blocks. Before enforcing
    # the one-peer rule, feasible points satisfy p + q >= F.
    pmin = max(p0, F - q1)
    qmin = max(q0, F - p1)
    lo = F + max(0, A - p1, B - q1)
    hi = F + max(0, A - pmin, B - qmin)
    return _limited(m, lo, hi, p0 + q0 < F)


if __name__ == "__main__":
    print(possible_minima((75,75,75), [(80,70),(70,70),(90,90)],
                          [(70,80),(70,70),(90,90)]))
