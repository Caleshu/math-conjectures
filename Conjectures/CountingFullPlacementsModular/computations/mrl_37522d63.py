# MathResearchLab experiment 37522d63-9a27-4aa8-99af-98e91927bc9e
# Normalized power-sum certificates at order 23
# sha256(code) = 5b8e1a81816d651fe0c7895e66fdd2010a3f02d17238cc7c9187c6531dd4c942
# parameters: {"b_values": [3, 4], "seconds": 92}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from math import comb
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
p = 23
clock = time.monotonic
end = clock() + min(102, float(params.get('seconds', 92)))
K = np.arange(p, dtype=np.int32)
degrees = [9,12,13,14,15,16,17,18,19]
B = list(params.get('b_values', [3,4]))
assert all(b in (3,4) for b in B)
report = {'summary':'Pending', 'cases':[], 'low_order':{}, 'pending':[]}

def check_time():
    if clock() >= end:
        raise TimeoutError

def null_basis(A):
    A = A.copy() % p
    r, piv = 0, []
    for j in range(A.shape[1]):
        hits = np.flatnonzero(A[r:,j])
        if not len(hits):
            continue
        h = r + int(hits[0])
        A[[r,h]] = A[[h,r]]
        A[r] = A[r] * pow(int(A[r,j]), -1, p) % p
        fac = A[:,j].copy()
        fac[r] = 0
        A = (A - fac[:,None]*A[r]) % p
        piv.append(j)
        r += 1
    for j in range(A.shape[1]):
        if j not in piv:
            v = np.zeros(A.shape[1], dtype=np.int32)
            v[j] = 1
            v[piv] = -A[:r,j] % p
            yield j,v

# Board index is 23*x+y. Start with separate degrees <=19.
# Within each total degree h, the coefficient of t^k c^(h-k)
# on y=c+m*t is a separate constraint, k=20,21,22.
# No t exponent reaches 42, so none folds back to 20,21,22.
# For these k, h-k<=18, so distinct intercept powers are independent.
x = np.repeat(K,p)
y = np.tile(K,p)
P = np.array([[pow(t,i,p) for t in range(p)] for i in range(23)], dtype=np.int32)
labels, vectors = [], []
for h in range(39):
    ij = [(i,h-i) for i in range(20) if 0 <= h-i <= 19]
    A = np.array([[comb(j,k-i)*m**(k-i) % p if 0 <= k-i <= j else 0 for i,j in ij] for m in (-1,1) for k in (20,21,22)], dtype=np.int32)
    values = np.column_stack([P[i,x]*P[j,y] % p for i,j in ij])
    for ix,v in null_basis(A):
        labels.append(ij[ix])
        vectors.append(values @ v % p)
assert len(vectors) == 307
keep = [i for i,a in enumerate(labels) if a not in ((0,0),(1,0))]
E = np.column_stack([v-v[0]-(v[p]-v[0])*x for v in (vectors[i] for i in keep)]) % p
labels = [labels[i] for i in keep]
assert E.shape == (529,305) and not E[[0,p]].any()
for i,a in enumerate(labels):
    expected = (P[a[0]]-K) % p if a[1] == 0 else np.zeros(p,dtype=np.int32)
    assert np.array_equal(E[::p,i],expected)
for c in range(p):
    lines = [c*p+K] + [p*K+(c+m*K)%p for m in (0,1,-1)]
    for line in lines:
        assert not ((P[:3] @ E[line]) % p).any()
report['dimensions'] = [307,305]

def slope_d(b):
    return next(d for d in range(2,p-1) if all((b+m*d-s)%p for m in (-1,0,1) for s in (-1,0,1)))

def low_check(b,d):
    # The coefficient-of-u functional in the reduced power basis.
    w = -P[21] % p
    q = (K*K-K) % p
    for m in (-1,0,1):
        H = ((b+m*d)*K + K[:,None]*q) % p
        for s in (-1,0,1):
            Z = (H-s*K) % p
            for k in range(1,21):
                g = P[k,Z].sum(axis=1) % p
                assert not (((P[:23-k]*g) @ w) % p).any()
                if k == 11:
                    assert np.array_equal(g, -P[11] % p)
        for j in range(3):
            g = (P[2,H] @ P[j]) % p
            assert not (((P[:21]*g) @ w) % p).any()
    assert int(w @ (2*K)) % p == 2
    return {'plane_y_slope':d,'status':'excluded_bounded_span','target_pairing':2,'dual':'weight -u^21 at bx+dy+u(x^2-x)'}

# Solve A*c=t or return a left-null witness. Row operations are
# recorded so the witness is an explicit combination of grid points.
def solve(A,t):
    M = np.column_stack((A,t)).astype(np.int16)
    rows,n = A.shape
    log = []
    for j in range(n):
        r = len(log)
        if r == rows:
            break
        if j % 12 == 0:
            check_time()
        h = np.flatnonzero(M[r:,j])
        if not len(h):
            continue
        h = r + int(h[0])
        M[[r,h],j:] = M[[h,r],j:]
        inv = pow(int(M[r,j]),-1,p)
        M[r,j:] = M[r,j:]*inv % p
        f = M[r+1:,j].copy()
        nz = np.flatnonzero(f)+r+1
        M[nz,j:] = (M[nz,j:]-M[nz,j,None]*M[r,j:]) % p
        log.append((j,h,inv,f))
    r = len(log)
    bad = np.flatnonzero(M[r:,-1])
    if len(bad):
        w = np.zeros(rows,dtype=np.int32)
        w[r+int(bad[0])] = 1
        for i in reversed(range(r)):
            j,h,inv,f = log[i]
            w[i] = (int(w[i])-int(w[i+1:] @ f))*inv % p
            w[i],w[h] = int(w[h]),int(w[i])
        assert not ((w @ A)%p).any() and int(w @ t)%p
        return r,None,w
    a = np.zeros(n,dtype=np.int32)
    for i in reversed(range(r)):
        j = log[i][0]
        a[j] = (int(M[i,-1])-int(M[i,j+1:n] @ a[j+1:])) % p
    assert np.array_equal(A @ a % p,t)
    return r,a,None

def case(b,e):
    d = slope_d(b)
    i,j = (2,3) if e is None else (e,2)
    I,J = labels.index((i,0)),labels.index((j,0))
    active = [k for k,a in enumerate(labels) if k not in (I,J) and (e is None or a[1] != 0 or a[0] <= e)]
    U,V = x,y  # 529 distinct coefficient pairs in lexicographic order
    plane = (b*x+d*y)%p
    vals = (plane + U[:,None]*E[:,I] + V[:,None]*E[:,J]) % p
    ids, cols = [],[]
    for m in (-1,0,1):
        line = p*K+(m*K)%p
        H = vals[:,line]
        for s in (-1,0,1):
            Z = (H-s*K) % p
            for k in range(1,23):
                ids.append(('moment',m,s,k))
                cols.append((P[k,Z].sum(axis=1)+int(k==22))%p)
        for k in range(3):
            ids.append(('square',m,k))
            cols.append((P[2,H] @ P[k]) % p)
    if e is not None:
        ids.append(('unit',e))
        cols.append((P[22,U]-1)%p)
    # On this slice, shifting a nonvertical intercept adds a constant
    # to H. Its moments are binomial combinations of the listed moments.
    # For square checks, the extra terms vanish by the linear line checks.
    # Vertical equations vanish identically. Every shared coefficient is
    # constant, U, or V on the slice. Thus the projected column span is exact.
    G = np.column_stack(cols).astype(np.int32)
    A = np.column_stack((G,G*U[:,None]%p,G*V[:,None]%p))
    target = (vals[:,2*p]-2*b)%p
    rank,a,w = solve(A,target)
    out = {'b':b,'degree':e,'u_label':[i,0],'v_label':[j,0],'plane_y_slope':d,'projected_rank':rank}
    if w is not None:
        out.update(status='excluded_constant_and_linear_multipliers',dual=[[int(k)//p,int(k)%p,int(w[k])] for k in np.flatnonzero(w)],target_pairing=int(w@target)%p)
        return out
    # Attempt to lift this particular representation. Hold U,V fixed,
    # retain all other shared variables, and combine terms by board cell.
    # A cellwise affine remainder can be checked using the actual matrix E.
    # Failure of this sufficient lifting test decides nothing about membership.
    W = a.reshape(3,len(ids)).T
    used = np.flatnonzero(W.any(axis=1))
    sites = sorted({int(p*t+(m*t)%p) for m in (-1,0,1) for t in K})
    addr = {v:k for k,v in enumerate(sites)}
    tables = np.zeros((len(used),len(sites),p),dtype=np.int32)
    constants = np.zeros(len(used),dtype=np.int32)
    units = np.zeros(len(used),dtype=np.int32)
    for h,l in enumerate(used):
        g = ids[l]
        if g[0] == 'unit':
            units[h] = 1
            continue
        loc = [addr[int(v)] for v in p*K+(g[1]*K)%p]
        if g[0] == 'moment':
            _,m,s,k = g
            tables[h,loc] = P[k,(K[None,:]-s*K[:,None])%p]
            constants[h] = int(k==22)
        else:
            tables[h,loc] = P[g[2],:,None]*P[2][None,:]%p
    F = E[sites][:,active]
    variable = F.any(axis=1)
    flat = tables.reshape(len(used),-1)
    for n,(u,v) in enumerate(zip(U,V)):
        if n%8 == 0:
            check_time()
        weights = (W[used] @ np.array([1,u,v]))%p
        T = (weights @ flat).reshape(len(sites),p)%p
        slopes = (T[:,1]-T[:,0])%p
        mid = vals[n,sites]
        scalar = int(T[np.arange(len(sites)),mid].sum() + weights @ (constants+units*(P[22,u]-1)))%p
        assert scalar == int(target[n])
        if ((T-T[:,0,None]-slopes[:,None]*K)[variable]%p).any() or ((slopes @ F-E[2*p,active])%p).any():
            out.update(status='open_projected_solution_did_not_pass_lift',lift_stopped_at=[int(u),int(v)])
            return out
    mult = ['1',[i,0],[j,0]]
    terms = [{'generator':list(ids[l]),'multiplier':mult[k],'coefficient':int(W[l,k])} for l in used for k in range(3) if W[l,k]]
    out.update(status='verified_identity',certificate=terms)
    return out

for b in B:
    report['low_order'][str(b)] = low_check(b,slope_d(b))
# Set degrees explicitly to run independent split cases without a joint rerun.
if 'degrees' in params:
    assert all(e in degrees or e is None for e in params['degrees'])
    queue = [(b,e) for e in params['degrees'] for b in B]
else:
    queue = [(b,None) for b in B]+[(b,e) for e in degrees for b in B]
proved = set()
for n,(b,e) in enumerate(queue):
    if b in proved:
        continue
    try:
        check_time()
        item = case(b,e)
    except TimeoutError:
        report['pending'] = [[bb,ee] for bb,ee in queue[n:] if bb not in proved]
        break
    report['cases'].append(item)
    if e is None and item['status']=='verified_identity':
        proved.add(b)
report['summary'] = 'Bounded-span checks over F_23. Only verified_identity certifies the target. A dual excludes the specified multiplier span. Open and pending cases give no placement exclusion.'
with open('result.json','w') as fp:
    json.dump(report,fp)
