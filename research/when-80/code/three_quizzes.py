"""Exact whole-history omission bounds for three quizzes (Python 3.10+).

The target is to erase BOTH observed directions with the SAME set of peers.
All input histories must be complete. No names or file I/O are needed.
"""
from collections import Counter, defaultdict
from math import isfinite, comb
from numbers import Real


def validate(row):
    if len(row) != 3 or any(not isinstance(v, Real) or isinstance(v,bool)
                            or not isfinite(v) for v in row):
        raise ValueError("Supply three finite numeric marks per student.")


def credit(mark, peer):
    """Twice the rank credit. A tie contributes a half place."""
    return 2 * (peer < mark) + (peer == mark)


def differences(focal, peers):
    validate(focal)
    moves = []
    for row in peers:
        validate(row)
        a,b,c = [credit(x,y) for x,y in zip(focal,row)]
        moves.append((row[1], b-a, c-b))
    if not moves:
        raise ValueError('At least one peer is required.')
    return moves


def orient(moves):
    """A positive contribution helps the observed direction on that step."""
    d1,d2 = sum(x for _,x,_ in moves),sum(y for _,_,y in moves)
    if not d1 or not d2:
        raise ValueError("An initially flat step is outside the two-arrow question.")
    s1,s2 = (1 if d1>0 else -1), (1 if d2>0 else -1)
    return (d1,d2), [(mid,s1*x,s2*y) for mid,x,y in moves]


def match(oriented, aligned):
    """Extremal compatible linkages, conditioning on the exact middle mark."""
    blocks=defaultdict(list)
    for middle,x,y in oriented:
        blocks[middle].append((x,y))
    result=[]
    for block in blocks.values():
        xs,ys=zip(*block)
        result.extend(zip(sorted(xs),sorted(ys,reverse=not aligned)))
    return result


def min_one(values,target):
    """Keep at least one peer. None denotes no admissible set."""
    total=0
    for k,value in enumerate(sorted(values,reverse=True)[:-1],1):
        if value<=0:
            break
        total+=value
        if total>=target:
            return k
    return None


def frontier(vectors):
    """For each exact count k, map achievable x totals to maximal y totals.

    Retain negative sums, since a compromise may be necessary. A (0,0)
    peer may remain in the group, but never improves a minimum. This
    generic recurrence includes all peers, even those with zero influence.
    """
    m=len(vectors)
    rows=[{} for _ in range(m)]
    rows[0][0]=0
    for seen,(x,y) in enumerate(vectors,1):
        for k in range(min(seen,m-1),0,-1):
            dest=rows[k]
            for a,b in rows[k-1].items():
                if a+x not in dest or dest[a+x]<b+y:
                    dest[a+x]=b+y
    return rows


def smallest(rows, a, b):
    for k,row in enumerate(rows):
        if any(x>=a and y>=b for x,y in row.items()):
            return k
    return None


def costs(rows, target):
    a,b=target
    return smallest(rows,a,b),smallest(rows,a+1,b+1)


def analyze(focal, peers, *, counts=False):
    """Return exact omission costs (None = impossible with one peer left).

    Rows describe other pupils only. The focal student is supplied separately.
    'erase' allows a flat or opposite sign on each step. 'reverse' requires
    strict opposites on both. The independent baseline is only a lower bound.
    Set counts=True for counts by exact size. 'best' yields the most successes
    and the smallest cost. 'worst' yields the fewest and the largest cost.
    """
    return _analyze(differences(focal,peers),linked=True,counts=counts)


def pair_bounds(focal, left, right, *, counts=False):
    """Compute sharp endpoints from two multisets of adjacent score pairs.

    Both must be from the SAME complete roster with the focal row removed.
    Equal middle multisets are necessary. The caller must know that the
    rosters coincide. All permutations inside each middle mark are allowed.
    """
    validate(focal)
    def unpack(rows, start):
        blocks=defaultdict(list)
        for a,b in rows:
            validate((a,b,0))
            diff=credit(focal[start+1],b)-credit(focal[start],a)
            blocks[b if start==0 else a].append(diff)
        return blocks
    L,R=unpack(left,0),unpack(right,1)
    if not L or {t:len(v) for t,v in L.items()}!={t:len(v) for t,v in R.items()}:
        raise ValueError('Need nonempty lists with identical middle-score counts.')
    # A temporary join inside each block supplies the two margins only.
    moves=[(t,x,y) for t in L for x,y in zip(L[t],R[t])]
    return _analyze(moves,linked=False,counts=counts)


def count_subsets(vectors,target):
    """Exact numbers of successful omissions for every k, with multiplicities.

    A person counts once even when several rows have the same scores. Index
    k of a returned list is an exact size, not a cumulative budget.
    """
    m=len(vectors)
    states=[Counter() for _ in range(m)]
    states[0][0,0]=1
    for seen,(x,y) in enumerate(vectors,1):
        for k in range(min(seen,m-1),0,-1):
            row=states[k]
            for (a,b),n in states[k-1].items():
                row[a+x,b+y]+=n
    first,second=target
    weak,strict=[],[]
    for k,row in enumerate(states):
        if sum(row.values())!=comb(m,k):
            raise ArithmeticError('Subset count mismatch')
        weak.append(sum(n for (x,y),n in row.items() if x>=first and y>=second))
        strict.append(sum(n for (x,y),n in row.items() if x>first and y>second))
    return weak,strict


def _analyze(moves,linked,counts):
    delta,oriented=orient(moves)
    actual=[(x,y) for _,x,y in oriented]
    target=tuple(map(abs,delta))
    cache={}
    ways={}
    result={'delta_half_places': delta, 'peers':len(actual)}
    for j,name in enumerate(('erase','reverse')):
        solo=[min_one(col,t+j) for col,t in zip(zip(*actual),target)]
        result[name]={'separate':solo,'independent_max':None if None in solo else max(solo)}
    for key,vectors in [('best',match(oriented,True)),('linked',actual),
                        ('worst',match(oriented,False))]:
        if key=='linked' and not linked:
            continue
        signature=tuple(sorted(Counter(vectors).items()))
        if signature not in cache:
            cache[signature]=costs(frontier(vectors),target)
        if counts and signature not in ways:
            ways[signature]=count_subsets(vectors,target)
        for j,name in enumerate(('erase','reverse')):
            value=cache[signature][j]
            result[name][key]=value
            if counts:
                curve=ways[signature][j]
                if next((k for k,n in enumerate(curve) if n),None)!=value:
                    raise ArithmeticError('Count and minimum disagree')
                result[name].setdefault('counts',{})[key]=curve
    if counts:
        result['subsets_at_size']=[comb(len(actual),k) for k in range(len(actual))]

    return result


def percentiles(focal, peers):
    """Mid-distribution percentile. The focal mark contributes its own tie."""
    validate(focal)
    peers=list(peers)
    for p in peers:
        validate(p)
    return tuple(50*(1+sum(credit(focal[i],p[i]) for p in peers))/(len(peers)+1)
                 for i in range(3))


FOCAL=(75,75,75)
CLASS_I=((80,70,80),(70,70,70),(90,90,90))
CLASS_II=((80,70,70),(70,70,80),(90,90,90))

if __name__=='__main__':
    left=[row[:2] for row in CLASS_I]
    right=[row[1:] for row in CLASS_I]
    print('Bounds using only the adjacent tables',pair_bounds(FOCAL,left,right)['erase'])
    for label,group in [('I',CLASS_I),('II',CLASS_II)]:
        r=analyze(FOCAL,group)
        print('Class',label,'percentiles',percentiles(FOCAL,group))
        print('Erase both', r['erase'])
        print('Reverse both',r['reverse'])
        stats=analyze(FOCAL,group,counts=True)
        print('Successful deletions by size k',stats['erase']['counts']['linked'])
        print('All subsets by size k',stats['subsets_at_size'])
