"""Minimum omissions over unknown links, for at most one tie change per step.

Python 3.10+. Input consists of the focal scores and two lists of score pairs,
with the focal row already removed from both lists. A common complete peer
roster and all bijections within each exact middle mark are assumed.
"""
from collections import Counter, defaultdict
from math import isfinite
from typing import NamedTuple


class Interval(NamedTuple):
    low: int | None
    high: int | None
    can_fail: bool   # At least one matching has no permissible removal.


def _number(v):
    if type(v) not in (int, float) or (type(v) is float and not isfinite(v)):
        raise ValueError("Use finite numeric marks.")
    return v


def _credit(peer, focal):
    """Twice the student's credit against this peer."""
    return 2 * (_number(peer) < focal) + (peer == focal)


def _column(edges, a, b, middle_index):
    raw = []
    for x, y in edges:
        delta = _credit(y, b) - _credit(x, a)
        raw.append(((x, y)[middle_index], delta))
    if not raw:
        raise ValueError("At least one classmate is required.")
    total = sum(d for _, d in raw)
    if not total:
        raise ValueError("Each original change in rank must be nonzero.")
    if sum(abs(d) == 1 for _, d in raw) > 1:
        raise ValueError("More than one peer enters or leaves a tie on a step.")
    sign = 1 if total > 0 else -1
    return sign, [(v, sign * d) for v, d in raw]


def _round_column(column, strict):
    blocks = defaultdict(Counter)
    threshold = int(strict)
    for v, d in column:
        # Round the oriented contribution. This works because every retained
        # set has at most one half-integer contribution in each coordinate.
        z = d // 2 if strict else (d + 1) // 2
        blocks[v][z] += 1
        threshold += z
    return threshold, blocks


def _overlap(n, r, u):
    return max(0, r + u - n), min(r, u)


def _retain_peer(n, low, high, failure=False):
    if low >= n:
        return Interval(None, None, True)
    return Interval(low, min(n - 1, high), failure or high >= n)


def possible(focal, left, right, *, strict=False):
    """Return the full finite interval and whether some matching is impossible.

    With strict=False, each step may become level or reverse. With strict=True,
    both must reverse. The student and at least one peer stay. The two lists
    alone cannot certify that the same people occur in both.
    """
    a, b, c = map(_number, focal)
    s, first = _column(left, a, b, 1)
    t, last = _column(right, b, c, 0)
    A, L = _round_column(first, strict)
    B, R = _round_column(last, strict)
    if L.keys() != R.keys() or any(L[k].total() != R[k].total() for k in L):
        raise ValueError("The two lists have different middle marks or counts.")
    m = len(first)
    P = sum(x[1] for x in L.values())
    Q = sum(y[1] for y in R.values())
    if P < A or Q < B:
        return Interval(None, None, True)

    # D counts (1,1), U counts (1,0) or (1,1), V counts (0,1) or (1,1).
    d0 = d1 = u0 = u1 = v0 = v1 = 0
    for k, x in L.items():
        y = R[k]
        n = x.total()
        lo, hi = _overlap(n, x[1], y[1])
        d0, d1 = d0 + lo, d1 + hi
        if s == t:
            lo, hi = _overlap(n, x[1], y[0] + y[1])
            u0, u1 = u0 + lo, u1 + hi
            lo, hi = _overlap(n, x[0] + x[1], y[1])
            v0, v1 = v0 + lo, v1 + hi

    F = A + B
    if s != t:
        return _retain_peer(m, max(A, B, F - d1), max(A, B, F - d0))

    # U, V and D vary in independent blocks. The cut U+V >= F is the
    # only additional test before enforcing the last-peer rule.
    if u1 + v1 < F:
        return Interval(None, None, True)
    least_u = max(u0, F - v1)
    least_v = max(v0, F - u1)
    low = F - d1 + max(0, A - u1, B - v1)
    # The worst deficit only needs one of U and V at its feasible minimum.
    high = F - d0 + max(0, A - least_u, B - least_v)
    return _retain_peer(m, low, high, u0 + v0 < F)


if __name__ == "__main__":
    print(possible((75, 75, 75), [(80,70), (70,70), (90,90)],
                   [(70,80), (70,70), (90,90)]))
