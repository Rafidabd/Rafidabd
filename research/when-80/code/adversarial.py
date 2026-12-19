"""Adversarial tests using only constructed marks. Run with Python 3.10+.

Compute the best *retained* roster for each of four sign pairs and both rules.
Retain the roster itself when it meets a rule. Otherwise any smaller qualifying
roster omits at least one peer, so its best size is the largest child answer.
Build from singleton rosters up. This verifier never uses the signed-weight
reduction, its overlap formulas, or a search in order of increasing cost.
"""
from collections import Counter, defaultdict
from itertools import product, combinations_with_replacement, combinations
from math import comb
from pathlib import Path
import json

from interval import possible_minima
from three_quizzes import pair_bounds

DIRS = tuple(product((-1, 1),repeat=2))
OWN = (47.5, 63, 35.5)
BINARY = ((23, 76), (59, 77), (22.5, 81))
SPLIT = (BINARY[0], (43, 59, 72, 77), BINARY[2])
TERNARY = tuple((a,f,b) for (a,b),f in zip(BINARY,OWN))


def classes(types, n):
    return combinations_with_replacement(range(len(types)),n)


def signature(rows):
    return (tuple(sorted(row[:2] for row in rows)),
            tuple(sorted(row[1:] for row in rows)))


def order(rows):
    # Find first and last position of my score on each paper by sorting
    # the whole retained group. Twice the average position differs from
    # the midrank numerator by a constant. Signs are unchanged.
    levels = []
    for v,col in zip(OWN,zip(*rows)):
        a=sorted((v,*col))
        levels.append(a.index(v)+len(a)-a[::-1].index(v))
    return tuple((v>u)-(v<u) for u,v in zip(levels,levels[1:]))


def check_interval(grid, limit):
    types = list(product(*grid))
    prev = {}
    tallies = Counter()
    for n in range(1, limit+1):
        layer = {}
        groups = defaultdict(lambda:[set(),set()])
        for key in classes(types,n):
            rows = tuple(types[i] for i in key)
            tallies['classes'] += 1
            a,b=order(rows)
            # Two rules per directed source. 0 represents no nonempty winner.
            best = [0]*8
            if n>1:
                for i in range(n):
                    if i and key[i]==key[i-1]:
                        continue
                    child = prev[key[:i]+key[i+1:]]
                    for j,z in enumerate(child):
                        if z>best[j]: best[j]=z
            for j,(s,t) in enumerate(DIRS):
                if a*s<=0 and b*t<=0:
                    best[2*j] = n
                    if a*b: best[2*j+1] = n
            layer[key]=tuple(best)
            if not a*b:
                continue
            tallies['eligible'] += 1
            bucket=groups[signature(rows)]
            j=2*DIRS.index((a,b))
            for i in (0,1):
                kept=best[j+i]
                bucket[i].add(n-kept if kept else None)
        prev=layer
        tallies['table_pairs']+=len(groups)
        for (left,right),sets in groups.items():
            for i,observed in enumerate(sets):
                # Right-hand rows are deliberately passed in reverse order.
                ans=possible_minima(OWN,left,reversed(right),strict=bool(i))
                claimed=set() if ans.low is None else set(range(ans.low,ans.high+1))
                if ans.impossible_possible: claimed.add(None)
                if observed!=claimed:
                    raise AssertionError((left,right,i,observed,ans))
                tallies['checks']+=1
                tallies['only_impossible']+=observed=={None}
                tallies['mixed_feasibility']+=None in observed and len(observed)>1
                tallies['variable_finite_minima']+=len(observed-{None})>1
    if tallies['classes']!=comb(len(types)+limit,limit)-1:
        raise AssertionError('Incomplete roster grid')
    return dict(tallies)


def check_ties(n=5):
    # Distinct test of the 2 count extrema, including ties. Labelled choices
    # of identical rows count separately. Sum over all nonempty subrosters.
    types=list(product(*TERNARY))
    signs={k:order(tuple(types[i] for i in k)) for m in range(1,n+1) for k in classes(types,m)}
    tally=Counter()
    extrema={}
    for key in classes(types,n):
        tally['classes']+=1
        a,b=signs[key]
        if not a*b:continue
        tally['eligible']+=1
        curve=[0]*(2*n)
        for kept in range(1,n):
            for sub in combinations(key,kept):
                f,g=signs[sub]
                if a*f<=0 and b*g<=0:
                    curve[n-kept]+=1
                    curve[2*n-kept]+=int(f*g!=0)
        pair=signature(tuple(types[i] for i in key))
        if pair in extrema:
            lo,hi=extrema[pair]
            for j,v in enumerate(curve):
                if v<lo[j]:lo[j]=v
                if v>hi[j]:hi[j]=v
        else:extrema[pair]=curve,curve[:]
    tally['table_pairs']=len(extrema)
    for (l,r),(lo,hi) in extrema.items():
        got=pair_bounds(OWN,l,reversed(r),counts=True)
        for i,t in enumerate(('erase','reverse')):
            for label,seq in [('worst',lo),('best',hi)]:
                if got[t]['counts'][label]!=seq[i*n:(i+1)*n]:
                    raise AssertionError((l,r,i,label))
            tally['size_rule_checks']+=n
    return dict(tally)


if __name__=='__main__':
    result={'two_levels_1_to_14':check_interval(BINARY,14),
            'four_middle_levels_1_to_6':check_interval(SPLIT,6),
            'ties_permitted_exactly_5':check_ties()}
    print(json.dumps(result,indent=2,sort_keys=True))
