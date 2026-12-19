"""Independent checks from fictional marks, with no solver dependencies.

For every generated class, rank actual retained rows and try deletion sizes in
order. Group by adjacent tables only AFTER computing the two optima. Do not
assume every integer between the least and greatest answers occurs.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json
from tie_interval import possible

FOCAL = (75, 75, 75)
EDGE = (70, 75, 80)
SPLIT = (60, 70, 75, 80, 90)


def pairs(rows):
    return (tuple(sorted(a[:2] for a in rows)),
            tuple(sorted(a[1:] for a in rows)))


def tie_changes(rows, focal=FOCAL):
    return tuple(sum((r[j] == focal[j]) != (r[j+1] == focal[j+1])
                     for r in rows) for j in (0,1))


@lru_cache(maxsize=250000)
def directions(rows, focal):
    levels = []
    for me, other in zip(focal, zip(*rows)):
        sorted_marks = sorted((me, *other))
        start = sorted_marks.index(me)
        levels.append(2 * start + sorted_marks.count(me))
    return tuple((y > x) - (y < x) for x, y in zip(levels, levels[1:]))


def direct(rows, focal=FOCAL):
    a, b = directions(rows, focal)
    if not (a and b):
        return None
    erase = None
    for omitted in range(1, len(rows)):
        for keep in combinations(rows, len(rows) - omitted):
            f, g = directions(keep, focal)
            if a*f <= 0 and b*g <= 0:
                if erase is None:
                    erase = omitted
                if a*f < 0 and b*g < 0:
                    return erase, omitted
    return erase, None


def check_result(focal, pair, expected, strict):
    left, right = pair
    answer = possible(focal, left, reversed(right), strict=strict)
    actual = set()
    if answer.low is not None:
        actual.update(range(answer.low, answer.high + 1))
    elif answer.high is not None:
        raise AssertionError(answer)
    if answer.can_fail:
        actual.add(None)
    if actual != expected:
        raise AssertionError((pair, strict, expected, answer))


def grid(middle, limit):
    types = list(product(EDGE, middle, EDGE))
    stats = Counter()
    for n in range(1, limit + 1):
        groups = defaultdict(lambda: [set(),set()])
        for rows in combinations_with_replacement(types, n):
            stats['all_classes'] += 1
            if max(tie_changes(rows)) > 1:
                continue
            stats['at_most_one_change_per_step'] += 1
            got = direct(rows)
            if got is None:
                continue
            stats['two_nonzero_steps'] += 1
            target = groups[pairs(rows)]
            for i, opt in enumerate(got):
                target[i].add(opt)
        stats['eligible_table_pairs'] += len(groups)
        for pair, costs in groups.items():
            tie = any(75 in row for half in pair for row in half)
            stats['pairs_with_a_focal_tie'] += int(tie)
            for i, expected in enumerate(costs):
                check_result(FOCAL, pair, expected, bool(i))
                stats['table_rule_checks'] += 1
                stats['checks_with_both_finite_and_impossible'] += int(
                    len(expected) > 1 and None in expected)
                stats['checks_with_several_finite_minima'] += int(
                    len(expected - {None}) > 1)
                stats['checks_on_pairs_with_a_focal_tie'] += int(tie)
        directions.cache_clear()
    return dict(stats)


if __name__ == '__main__':
    print(json.dumps({'three_levels_up_to_six_peers': grid(EDGE,6),
                      'split_middle_up_to_five_peers': grid(SPLIT,5)},
                     sort_keys=True, indent=2))
