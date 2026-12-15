"""Exact checks for rational-directions-20261215.md.

Python 3.10 or later. Run with python3 -B check_rational_directions.py.
All trigonometric comparisons are reduced to affine rational angle tests
or to arithmetic in cyclotomic rings. Keep assertions enabled.
"""
if not __debug__:
    raise RuntimeError("Run without -O")

from math import isqrt, lcm
from fractions import Fraction as F
from itertools import combinations,product,permutations
from collections import Counter,defaultdict
from functools import lru_cache

half=F(1,2)
third=F(1,3)
sixth=F(1,6)

def fold(x):
    return min(x,1-x)

def family(t):
    return (fold(2*t),t),(half-t,sixth)

# Finite-field reductions of cyclotomic integers. Exponentiating to
# every proper divisor certifies the required multiplicative order.

def primitive(order,p):
    divisors=[i for i in range(2,isqrt(order)+1) if order%i==0]
    forbid=set(divisors+[order//i for i in divisors]+[1])
    for a in range(2,min(p,1000)):
        z=pow(a,(p-1)//order,p)
        if pow(z,order,p)==1 and all(pow(z,i,p)!=1 for i in forbid):
            return z
    raise ValueError(order,p)


def primes(order):
    for k in range(1,10000):
        p=k*order+1
        if all(p%i for i in range(2,isqrt(p)+1)):
            yield p,primitive(order,p)

# Mobius function on divisors of 840 and the Ramanujan sums.

def mu(n):
    out=1
    for p in (2,3,5,7):
        if n%p==0:
            if n%(p*p)==0:return 0
            out=-out
    return out
ram=[sum(d*mu(840//d) for d in range(1,841) if 840%d==j%d==0) for j in range(840)]
# Sum the squared modulus of the eight-term relation over the Galois orbit.

def same(r,s):
    x,y=r
    z,w=s
    terms=[(a*x+b*w,a*b) for a,b in product([-1,1],repeat=2)]+[(a*z+b*y,-a*b) for a,b in product([-1,1],repeat=2)]
    return sum(i*j*ram[(u-v)%840] for u,i in terms for v,j in terms)==0
# Filter 43890 ordered angle pairs by four prime fields, then certify
# each collision in characteristic zero by the preceding exact function.

def all_grid():
    gen=primes(840)
    test=[next(gen) for _ in range(4)]
    table={}
    for p,z in test:
        table[p]=[0]+[(pow(z,i,p)-pow(z,-i,p))%p for i in range(1,211)]
    classes=defaultdict(list)
    for i,j in product(range(1,211),repeat=2):
        if i==j:continue
        key=tuple(t[i]*pow(t[j],-1,p)%p for p,t in table.items())
        classes[key].append((i,j))
    for group in classes.values():
        if len(group)<2:continue
        assert all(same(group[0],item) for item in group[1:])
        yield tuple((F(x,420),F(y,420)) for x,y in group)

def reps(t,inv):
    out=family(t)
    return tuple(sorted(set(pair[::-1] if inv else pair for pair in out)))
grid=tuple(all_grid())
assert Counter(map(len,grid))=={2:436,3:10}
groups_grid={node:cl for cl in grid for node in cl}
# For a family pair, return the entire class of its sine quotient.

def closure(nodes):
    u,v=nodes[0]
    if (u,v) in groups_grid:
        return groups_grid[u,v]
    for t in (u,v,half-u,half-v):
        for inv in (0,1):
            if not 0<t<half:continue
            out=reps(t,inv)
            if (u,v) in out:return out
    raise ValueError(nodes)

def is_family_class(cl):
    if len(cl)!=2:return False
    u,v=cl[0]
    return any(reps(t,inv)==cl for t in (u,v,half-u,half-v) for inv in (0,1) if 0<t<half)
radii=[cl for cl in grid if not is_family_class(cl)]
# For each positive acute x,y in units of pi with x unequal y,
# return signed offset of a unit target at p relative to a nonunit q,
# and the actual angle at q in that triangle.

def target_options(ratio):
    for x,y in ratio:
        for k in [-1,1]:
            yield k*(1-x-y),y
            yield k*abs(x-y), (1-y if y>x else y)

def valid_pair(i,j):
    x,b=i
    y,c=j
    if x*y<0:return b+c<1 and abs(x-y)<1
    return (abs(x)-abs(y))*(b-c)<0

def compatible(opts):
    return all(valid_pair(i,j) for i,j in combinations(opts,2))

def triples(ratio):
    opts=sorted(set(target_options(ratio)))
    for o in combinations(opts,3):
        if compatible(o):
            a,b,c=[x[0] for x in o]
            yield (b-a,c-a),-a

def typed_options(t,inverse):
    fam=family(t)
    rep=tuple(x[::-1] for x in fam) if inverse else fam
    return tuple(target_options(rep))
# Every sign used by test_generic stays constant between the cuts.

def comparisons(t,inv):
    z=typed_options(t,inv)
    signed_at_unit=[(-x,1-abs(x)-b) for x,b in z]
    for points in [z,signed_at_unit]:
        for x,y in points:yield x
        for (x,y),(u,v) in combinations(points,2):
            yield x-u
            yield x-u+1
            yield x-u-1
            yield y-v
            yield y+v-1
            yield x+u
    # Two translated signed triples can agree only when oriented gaps agree
    gaps=[x[0]-y[0] for x in z for y in z]
    for x,y in combinations(gaps,2):yield x-y
    for x in gaps:
        yield x-third
        yield x-2*third
    for x,y in z:
        yield x-t
        yield x+t

def all_cuts():
    simple=sorted({F(0),sixth,F(1,4),third,half})
    out=set(simple)
    for a,b in zip(simple,simple[1:]):
        for inv in (0,1):
            p=(2*a+b)/3
            q=(a+2*b)/3
            for x,y in zip(comparisons(p,inv),comparisons(q,inv)):
                if x!=y:
                    t=p-x*(q-p)/(y-x)
                    if a<t<b:out.add(t)
    return sorted(out)
cuts=all_cuts()
eq=(third,2*third)
# Three tests on open parameter cells, detailed in section 4.

def test_generic(t,inv):
    z=tuple(set(typed_options(t,inv)))
    ok=True
    for points in combinations(z,4):
        if compatible(points) and len({abs(x) for x,y in points})<4:ok=False
    pairs=defaultdict(list)
    for points in combinations(z,3):
        if not compatible(points):continue
        o=sorted(points)
        u,v,w=[x for x,y in o]
        pairs[v-u,w-u].append(o)
        if (v-u,w-u)==eq and (inv!=0 or abs(v)!=t):ok=False
    for shape,opts in pairs.items():
        if shape==eq:continue
        for one,two in combinations(opts,2):
            if one[0][0]==two[0][0]:continue
            if all(valid_pair((-x,1-abs(x)-y),(-u,1-abs(u)-v)) for (x,y),(u,v) in zip(one,two)):
                ok=False
    return ok
for lo,hi in zip(cuts,cuts[1:]):
    for inv in (0,1):
        assert test_generic((lo+hi)/2,inv)
# Put every cut into the exceptional set. t=1/6 only one representation.
special=set(radii)
for t in cuts[1:-1]:
    if t==third:continue
    for inv in (0,1):
        rep=closure(reps(t,inv))
        assert set(reps(t,inv))<=set(rep)
        if len(rep)>=2:special.add(rep)
finite=defaultdict(set)
for cl in sorted(special):
    for m,v in triples(cl):
        if m==eq:
            delta=abs(v-third)
            assert 0<delta<half and (half-delta,sixth) in cl
        else:
            finite[m].add((v,cl))
# All signed offsets are a+b*t for these eight coefficient pairs.
choices=[(sgn*c,sgn*b) for c,b in [(F(0),1),(F(1),-3),(third,1),(third,-1)] for sgn in (-1,1)]

def get_extra_ts(m):
    ans=set()
    for (a,b),(c,d),(e,f) in permutations(choices,3):
        if d!=b:
            t=(m[0]-c+a)/(d-b)
        elif f!=b:
            t=(m[1]-e+a)/(f-b)
        else:
            assert (c-a,e-a)!=m
            continue
        if 0<t<half and t!=third and c-a+(d-b)*t==m[0] and e-a+(f-b)*t==m[1]:
            ans.add(t)
    return ans

def complete(m):
    assert m!=eq
    out=set(finite[m])
    for t in get_extra_ts(m):
        for inv in (0,1):
            cl=closure(reps(t,inv))
            assert set(reps(t,inv))<=set(cl)
            if cl in special:continue
            for shape,v in triples(cl):
                if shape==m:out.add((v,cl))
    return sorted(out)

@lru_cache(None)
def at_C(m,q,z):
    v,r=q
    u=v-z
    opts=set(target_options([pair[::-1] for pair in r]))
    bs=[b for x,b in opts if x==u]
    assert len(bs)==1,(m,q,z,opts)
    return u,bs[0]

def pair_works(m,q,f):
    return all(valid_pair(at_C(m,q,x),at_C(m,f,x)) for x in (0,)+m)

def root(order):
    return next(primes(order))

def unit_extra(m,q):
    v,r=q
    opts=set(target_options(r))
    used=sorted(set(q0 for q0 in opts if v+q0[0] in (0,)+m))
    assert len(used)==3
    return {v+q0[0] for q0 in opts if all(valid_pair(q0,n) for n in used)}

def all_cliques(vertices,adj):
    vertices=list(vertices)
    while vertices:
        a=vertices.pop()
        yield (a,)
        for rest in all_cliques([b for b in vertices if b in adj[a]],adj):
            yield (a,)+rest
# Every real candidate contains p, the three fixed targets, some nonunit
# clique and up to three extra unit targets compatible with those vertices.
# A modular distinct-distance count is a lower bound on the true count.

def finite_check(m):
    qs=complete(m)
    fixed=(0,)+m
    # Represent points by integer indices
    extras=[unit_extra(m,q) for q in qs]
    opt=sorted(set().union(*extras))
    denums=[getattr(k,"denominator",1) for k in list(fixed)+opt]
    for v,r in qs:
        denums.append(v.denominator)
        denums.extend(i.denominator for pair in r for i in pair)
    D=lcm(*denums)
    mod,root1=root(2*D)
    def omega(q):
        assert D*q==int(D*q)
        return pow(root1,int(D*q),mod)
    def sine(q):
        return (omega(q)-omega(-q))%mod
    def ratio(r):
        return sine(r[0][0])*pow(sine(r[0][1]),-1,mod)%mod
    def point(phi,r):
        return (r*omega(phi)%mod,r*omega(-phi)%mod)
    pts=[(0,0)]+[point(phi,1) for phi in fixed]
    pts.extend(point(v,ratio(r)) for v,r in qs)
    baseidx=len(pts)
    pts.extend(point(phi,1) for phi in opt)
    dist=[[((x-u)*(y-v))%mod for (x,y) in pts] for (u,v) in pts]
    adj={i:set() for i in range(len(pts))}
    for i,j in combinations(range(len(qs)),2):
        if pair_works(m,qs[i],qs[j]):
            adj[i+4].add(j+4)
            adj[j+4].add(i+4)
    for i,j in combinations(range(len(opt)),2):
        if opt[j]-opt[i]<1:
            adj[i+baseidx].add(j+baseidx)
            adj[j+baseidx].add(i+baseidx)
    for i,vals in enumerate(extras):
        for v in vals:
            adj[i+4].add(baseidx+opt.index(v))
    count=Counter()
    for cs in all_cliques(range(4,baseidx),adj):
        opts=set(range(baseidx,len(pts)))
        for a in cs:
            opts &=adj[a]
        for uu in [()]+list(all_cliques(opts,adj)):
            if len(uu)>3:continue  # at most 3 representations and 2 targets each
            ids=(0,1,2,3)+cs+uu
            n=len(ids)
            count['all']+=1
            count['n'+str(n)]+=1
            cnt=[len({dist[p][x] for x in ids if x!=p}) for p in ids]
            if max(cnt)<n//2:
                count['failure']+=1
                if count['failure']==1:print("max fail",m,[qs[x-4] for x in cs],[opt[u-baseidx] for u in uu],cnt)
            if sum(cnt)<n*(n-1)//2:count['sumfail']+=1
    return count

assert len(cuts)==18 and len(special)==72 and len(finite)==258
print("Grid, exceptional classes and marks",Counter(map(len,grid)),len(special),len(finite))
totals=Counter()
for m in sorted(finite):totals.update(finite_check(m))
print("Candidate checks",totals)
assert totals['sumfail']==totals['failure']==0 and totals['all']==12094
