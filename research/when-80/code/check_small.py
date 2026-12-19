"""Exhaustive validation using raw recalculations and no sorting of influences.

All fictional classes with one to four peers and a focal pupil scoring 1 on
every quiz. Each peer mark is in {0,1,2}. Within a class, peer order is ignored.
Group complete classes by both adjacent pair tables and take the actual range.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import inf
import json
import three_quizzes as tq

F=(1,1,1)


def arrows(focal,peers):
    # Recount on each roster, including the focal mark. A common denominator
    # within that roster is irrelevant to the signs of the changes.
    scores=[]
    for i,mark in enumerate(focal):
        col=[mark]+[row[i] for row in peers]
        scores.append(2*sum(x<mark for x in col)+col.count(mark))
    return scores[1]-scores[0], scores[2]-scores[1]


def direct(focal,peers,with_counts=False):
    u,v=arrows(focal,peers)
    if not u or not v:
        return None
    counts=[inf]*6
    profiles=[[0]*len(peers) for _ in range(2)]
    for k in range(1,len(peers)):
        for kept in combinations(peers,len(peers)-k):
            a,b=arrows(focal,kept)
            test=[a*u<=0,b*v<=0,a*u<=0 and b*v<=0,
                  a*u<0,b*v<0,a*u<0 and b*v<0]
            profiles[0][k]+=test[2]
            profiles[1][k]+=test[5]
            for i,ok in enumerate(test):
                if ok:
                    counts[i]=min(counts[i],k)
    return (tuple(counts),profiles) if with_counts else tuple(counts)


def tables(peers):
    return tuple(sorted(p[:2] for p in peers)),tuple(sorted(p[1:] for p in peers))


def as_cost(v):
    return inf if v is None else v


def validate(limit=4):
    totals=Counter()
    types=list(product((0,1,2),repeat=3))
    for n in range(1,limit+1):
        groups=defaultdict(list)
        for peers in combinations_with_replacement(types,n):
            totals['classes']+=1
            data=direct(F,peers,with_counts=True)
            if data is None:
                totals['excluded_flat']+=1
                continue
            totals['two_nonflat']+=1
            actual,profiles=data
            groups[tables(peers)].append(data)
            res=tq.analyze(F,peers,counts=True)
            for i,kind in enumerate(('erase','reverse')):
                if res[kind]['counts']['linked']!=profiles[i]:
                    raise ArithmeticError('Count of linked subsets differs')
            outputs=tuple(as_cost(k) for label in ['erase','reverse']
                          for k in [*res[label]['separate'],res[label]['linked']])
            if outputs!=actual:
                raise ArithmeticError((peers,actual,outputs))
            for name,j in [('erase',2),('reverse',5)]:
                if not as_cost(res[name]['best'])<=actual[j]<=as_cost(res[name]['worst']):
                    raise ArithmeticError('Linked bounds failed')
        for (l,r),observed in groups.items():
            totals['distinct_pairs_of_tables']+=1
            if len(observed)>1:
                totals['tables_with_multiple_completions']+=1
            bounds=tq.pair_bounds(F,l,r,counts=True)
            for key,k in [('erase',2),('reverse',5)]:
                support={a[k] for a,_ in observed}
                for size,events in enumerate(zip(*(c[key=='reverse'] for _,c in observed))):
                    rng=bounds[key]['counts']
                    if (rng['worst'][size],rng['best'][size])!=(min(events),max(events)):
                        raise ArithmeticError('Extreme count mismatch')
                    totals['endpoint_pairs_checked_by_size_and_rule']+=1
                totals[key+'_cost_varies']+=len(support)>1
                expected=(min(support),max(support))
                predicted=tuple(as_cost(bounds[key][t]) for t in ('best','worst'))
                if predicted!=expected:
                    raise ArithmeticError((l,r,key,expected,predicted))
    return dict(totals)


if __name__=='__main__':
    print(json.dumps(validate(),indent=2))
