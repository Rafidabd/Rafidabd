"""Recompute ranks after omissions from raw rows. Group only *after* scoring.

The direct solver does not use rank increments, the rearrangement theorem,
the interval formulas or a dynamic program. Caching a roster simply avoids
recalculating identical quiz totals. All examples are invented.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
import json
from interval import possible_minima, Result

OWN = (75, 75, 75)
GAP = (((70,70,70), (70,70,75), (70,75,70), (75,75,80)),
       ((70,70,70), (70,70,75), (70,75,80), (75,75,70)))


@lru_cache(None)
def signs(rows, focal=OWN):
    # Twice the mid-percentile numerator including the student. The common
    # positive denominator is identical across the three quizzes in a roster.
    scores = []
    for own, others in zip(focal, zip(*rows)):
        col = sorted((own, *others))
        scores.append(2 * col.index(own) + col.count(own))
    return tuple((a < b) - (a > b) for a, b in zip(scores, scores[1:]))


def direct(rows, focal=OWN):
    d, e = signs(rows, focal)
    if not d or not e:
        return None
    out = [None, None]
    for k in range(1, len(rows)):
        for keep in combinations(rows, len(rows) - k):
            f, g = signs(keep, focal)
            if d*f <= 0 and e*g <= 0:
                if out[0] is None:
                    out[0] = k
                if d*f < 0 and e*g < 0:
                    out[1] = k
                    return tuple(out)
    return tuple(out)


def margins(rows):
    return tuple(sorted(r[:2] for r in rows)), tuple(sorted(r[1:] for r in rows))


def run(values, limit, no_tie):
    types = list(product(*values))
    totals = Counter()
    for m in range(1,limit+1):
        groups = defaultdict(lambda: [set(),set()])
        for rows in combinations_with_replacement(types, m):
            totals['classes'] += 1
            answers = direct(rows)
            if answers is None:
                continue
            totals['eligible'] += 1
            bucket = groups[margins(rows)]
            for i,cost in enumerate(answers):
                bucket[i].add(cost)
        totals['table_pairs'] += len(groups)
        for (left,right),results in groups.items():
            for i,vals in enumerate(results):
                soluble = sorted(vals - {None})
                failure = None in vals
                key = ('erase','reverse')[i]
                if soluble:
                    a,b = soluble[0],soluble[-1]
                    gap = len(soluble) != b-a+1
                    totals[key+'_gaps'] += int(gap)
                    totals[key+'_variable_finite_minimum'] += int(a!=b)
                    totals[key+'_both_finite_and_impossible'] += int(failure)
                else:
                    a,b,gap = None,None,False
                if no_tie:
                    prediction = possible_minima(OWN,left,right,strict=bool(i))
                    if gap or prediction != Result(a,b,failure):
                        raise ArithmeticError((left,right,vals,prediction))
                    totals['interval_and_flag_checks'] += 1
        signs.cache_clear()
    return dict(totals)


if __name__ == '__main__':
    two = (70,80)
    three = (70,75,80)
    print(json.dumps({
        'no_focal_ties_1_to_8_peers':run([two]*3,8,True),
        'split_middle_marks_1_to_5_peers':run([two,(65,70,80,85),two],5,True),
        'ties_allowed_1_to_5_peers':run([three]*3,5,False),
        'gap_example_erase_minima':[direct(people)[0] for people in GAP]
    },indent=2,sort_keys=True))
