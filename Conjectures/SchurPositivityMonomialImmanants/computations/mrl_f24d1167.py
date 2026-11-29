# MathResearchLab experiment f24d1167-3571-43a4-882f-85617d28a724
# All rectangle-free Jacobi–Trudi specializations in the six-column box
# sha256(code) = 595af6297b469b16ac8d638928a2f6e908f1cfc3c789e7e11f0ce3258f66d481
# parameters: {"n_max": 6, "width": 6, "seconds": 105}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time, itertools, math
from collections import Counter
from functools import cache
import numpy as np
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(109,params.get('seconds',105))
def guard():
    if time.monotonic()>=deadline:
        raise TimeoutError
@cache
def parts(n,cap=100):
    if n==0:
        return ((),)
    return tuple((i,)+q for i in range(min(n,cap),0,-1) for q in parts(n-i,i))
@cache
def comps(n):
    return ((),) if n==0 else tuple((i,)+q for i in range(1,n+1) for q in comps(n-i))
def ordered(q):
    return tuple(sorted(q,reverse=True))
@cache
def pchar(r):
    result = Counter({(r,):r})
    for i in range(1,r):
        for q,c in pchar(i).items():
            result[ordered(q+(r-i,))] -= c
    return result
@cache
def character(rho):
    result = {():1}
    for r in rho:
        nxt = Counter()
        for p,a in result.items():
            for q,b in pchar(r).items():
                nxt[ordered(p+q)] += a*b
        result = nxt
    return result
def cycle_type(w):
    seen = set()
    q = []
    for i in range(len(w)):
        if i not in seen:
            j,r = i,0
            while j not in seen:
                seen.add(j)
                j,r = w[j],r+1
            q.append(r)
    return ordered(q)
@cache
def kostka(t,q):
    if not q:
        return int(t==())
    return sum(kostka(u,q[1:]) for u in parts(sum(t)-q[0]) if len(u)<=len(t) and all(a >= (u[i] if i<len(u) else 0) >= (t[i+1] if i+1<len(t) else 0) for i,a in enumerate(t)))

def minor_terms(g):
    # Leibniz expansion of the product of the principal group determinants.
    m = len(g)
    terms = Counter()
    for mask in range(1<<(m-1)):
        cuts = [j for j in range(1,m) if mask>>(j-1)&1]
        factor = g[0]*math.prod(g[j]-1 for j in cuts)
        if not factor:
            continue
        endpoints = [0]+cuts+[m]
        groups = [itertools.permutations(range(a,b)) for a,b in zip(endpoints,endpoints[1:])]
        for choice in itertools.product(*groups):
            v = sum(choice,())
            if all(x>=i-1 for i,x in enumerate(v)):
                terms[v] += factor*(-1)**(m-len(cycle_type(v)))
    return [(v,c) for v,c in terms.items() if c]

def template(n):
    items = []
    for g in comps(n):
        e = np.cumsum(g)-1
        b = e-np.array(g)+1
        internal = [i for i in range(1,n) if i not in b]
        records = []
        for v,c in minor_terms(g):
            w = list(range(-1,n-1))
            for k,x in enumerate(v):
                w[b[k]] = int(e[x])
            records.append((np.array(v),tuple(w),c))
        items.append((ordered(g),b,e,internal,records))
    return items

# Four bits count each positive degree. At most six factors occur. Negative
# degrees poison a product. Every valid entry has degree at most 11.
poison = -(1<<52)
def encoded(d):
    return np.where(d<0,poison,np.where(d==0,0,np.left_shift(np.int64(1),4*np.maximum(d.astype(np.int64)-1,0))))
def normalize(x):
    return np.maximum(np.minimum(x,0),-1) + np.maximum(x,0)
def code(q):
    return sum(1<<(4*(r-1)) for r in q)

def check_area(n,area,mu,nu,perms,lams,templates,out):
    guard()
    count = len(mu)
    ix = np.arange(n)
    degrees = (mu-ix)[:,:,None]-(nu-ix)[:,None,:]
    raw = encoded(degrees)
    signatures = np.column_stack([normalize(raw[:,ix,w].sum(axis=1)) for w in perms])
    sig,first,mults = np.unique(signatures,axis=0,return_index=True,return_counts=True)
    weights = sorted((code(q),q) for q in parts(area) if len(q)<=n)
    codes = np.array([-1]+[c for c,q in weights],dtype=np.int64)
    wi = np.searchsorted(codes,sig)
    assert np.array_equal(codes[wi],sig)
    rows = np.arange(len(sig))
    shape = (len(sig),len(lams),len(codes))
    left = np.zeros(shape,dtype=np.int64)
    right = np.zeros_like(left)
    permutation_index = {w:i for i,w in enumerate(perms)}
    for j,w in enumerate(perms):
        for lam,c in character(cycle_type(w)).items():
            if c:
                left[rows,lams.index(lam),wi[:,j]] += c
    for lam,b,e,internal,records in templates:
        # Absolute fine-interval indices may replace local indices in a
        # consecutive group because the simultaneous translation cancels.
        m = len(b)
        local = np.arange(m)
        M = mu[:,b]-b+local+n
        N = nu[:,e]-e+local+n
        assert (M>=N).all() and (N>=0).all() and (np.diff(M,axis=1)<=0).all() and (np.diff(N,axis=1)<=0).all()
        d = (M-local)[:,:,None]-(N-local)[:,None,:]
        assert (d[:,local[:,None]>=local+2]<0).all()
        if m>1:
            assert np.array_equal(d[:,local[1:],local[:-1]],mu[:,e[:-1]+1]-nu[:,e[:-1]]-1)
        A = encoded(d)
        internal_code = encoded(mu[:,internal]-nu[:,[i-1 for i in internal]]-1).sum(axis=1)
        for v,w,c in records:
            j = permutation_index[w]
            actual = normalize(internal_code+A[:,local,v].sum(axis=1))
            bad = np.flatnonzero(actual!=signatures[:,j])
            if bad.size:
                t = int(bad[0])
                out['term_discrepancy'] = {'mu':mu[t].tolist(),'nu':nu[t].tolist(),'lambda':lam,'starts_zero_based':b.tolist(),'ends_zero_based':e.tolist(),'minor_permutation_zero_based':v.tolist(),'direct_code':int(signatures[t,j]),'minor_code':int(actual[t])}
                raise ArithmeticError('contracted determinant term mismatch')
            right[rows,lams.index(lam),np.searchsorted(codes,actual[first])] += c
    theta = parts(area)
    K = np.array([[kostka(t,q) for t in theta] for c,q in weights],dtype=np.int64)
    # Remove the null-product bucket before applying Pieri. The coefficients
    # before conversion are bounded by the small finite character sums.
    left,right = left[:,:,1:],right[:,:,1:]
    for arr in (left,right):
        assert int(np.max(np.abs(arr)))*len(weights)*int(K.max()) < 2**63
    a,z = left@K,right@K
    mismatch = a!=z
    neg = (a<0)|(z<0)
    for mask,name in ((mismatch,'discrepancy'),(neg,'negative')):
        if mask.any() and name not in out['first_witness']:
            i,j,k = map(int,np.argwhere(mask)[0])
            t = int(first[i])
            out['first_witness'][name] = {'mu':mu[t].tolist(),'nu':nu[t].tolist(),'lambda':lams[j],'theta':theta[k],'direct':int(a[i,j,k]),'C3':int(z[i,j,k])}
    def weighted(mask):
        return int(mults @ mask.sum(axis=(1,2)))
    return {'n':n,'area':area,'padded_pairs':count,'signatures':len(sig),'schur_coefficients':count*len(lams)*len(theta),'discrepancies':weighted(mismatch),'negative_in_either':weighted(neg),'direct_zeros':weighted(a==0),'direct_min':int(a.min()),'C3_min':int(z.min())}

out = {'complete':False,'by_dimension_and_area':[],'first_witness':{}}
try:
    end,width = params.get('n_max',6),params.get('width',6)
    assert 1<=end<=6 and 0<=width<=6
    assert kostka((2,1),(1,1,1))==2 and kostka((1,1),(2,))==0
    assert character((2,))=={(2,):2,(1,1):-1}
    for n in range(1,end+1):
        guard()
        P = np.array([q[::-1] for q in itertools.combinations_with_replacement(range(width+1),n)],dtype=np.int16)
        outer,inner = [],[]
        for u in P:
            ok = np.all(P<=u,axis=1) & np.all(u[2:]-P[:,:-2]<=1,axis=1)
            inner.append(P[ok])
            outer.append(np.broadcast_to(u,(int(ok.sum()),n)))
        mu,nu = np.concatenate(outer),np.concatenate(inner)
        areas = (mu-nu).sum(axis=1)
        assert int((areas==0).sum())==math.comb(n+width,n)
        if n<=2:
            assert len(mu)==math.comb(n+width,n)*math.comb(n+width+1,n)//(n+1)
        perms = [w for w in itertools.permutations(range(n)) if all(j>=i-1 for i,j in enumerate(w))]
        lams,templates = parts(n),template(n)
        for area in sorted(set(areas.tolist())):
            indices = np.flatnonzero(areas==area)
            record = check_area(n,area,mu[indices],nu[indices],perms,lams,templates,out)
            out['by_dimension_and_area'].append(record)
        assert sum(x['padded_pairs'] for x in out['by_dimension_and_area'] if x['n']==n)==len(mu)
    out['complete'] = True
except TimeoutError:
    out['stop_reason'] = 'time guard'
except ArithmeticError as exc:
    out['stop_reason'] = str(exc)
out['summary'] = 'Exhaustive through the configured bounds.' if out['complete'] else 'Partial. Only listed dimension and area groups have completed coefficient counts.'
out['elapsed_seconds'] = time.monotonic()-start
with open('result.json','w') as f:
    json.dump(out,f,separators=(',',':'))