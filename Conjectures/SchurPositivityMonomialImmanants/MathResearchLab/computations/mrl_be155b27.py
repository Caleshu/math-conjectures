# MathResearchLab experiment be155b27-5823-4be4-9fd4-dd688eefeefd
# Unsigned lower KL traces, independent word certificates, and exact rook-cone membership
# sha256(code) = c3b5dd3eca2231dbacea29add040694eb0cf96b9ace6cc1ea43de35aa3f0b9d6
# parameters: {"n_max": 7, "seconds": 104, "negative_list": []}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import permutations, combinations
from math import lcm
from ortools.linear_solver import pywraplp

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
limit = min(106, float(params.get('seconds', 104)))
def clock():
    if time.monotonic() - start > limit:
        raise TimeoutError

def name(w):
    return ''.join(map(str, w))

def parts(n, cap=None):
    if n == 0:
        yield ()
        return
    for a in range(min(n, n if cap is None else cap), 0, -1):
        for tail in parts(n-a, a):
            yield (a,) + tail

def merged(a, b):
    return tuple(sorted(a+b, reverse=True))

@lru_cache(None)
def power(r):
    # Newton's identity, with the answer stored in the h basis.
    out = Counter({(r,): r})
    for i in range(1, r):
        for a, t in power(i).items():
            out[merged(a, (r-i,))] -= t
    return dict(out)

@lru_cache(None)
def character_column(rho):
    col = {(): 1}
    for r in rho:
        new = Counter()
        for a, t in col.items():
            for b, s in power(r).items():
                new[merged(a, b)] += t*s
        col = new
    return col

def swap(w, i):
    return w[:i] + (w[i+1], w[i]) + w[i+2:]

def cycles(w):
    seen = set()
    lengths = []
    for i in range(len(w)):
        if i not in seen:
            j, k = i, 0
            while j not in seen:
                seen.add(j)
                k += 1
                j = w[j]-1
            lengths.append(k)
    return tuple(sorted(lengths, reverse=True))

def parity(w):
    return (-1)**(len(w)-len(cycles(w)))

def below(u, z):
    return all(all(a <= b for a,b in zip(sorted(u[:k]), sorted(z[:k]))) for k in range(1,len(z)))

def patterns(w):
    p = q = False
    for a,b,c,d in combinations(w, 4):
        p |= c < d < a < b
        q |= d < b < c < a
    return p,q

class KL:
    def __init__(self, n):
        self.e = tuple(range(1,n+1))
        self.cache = {self.e: {self.e: (1,)}}

    def column(self, z):
        if z in self.cache:
            return self.cache[z]
        clock()
        i = next(i for i in range(len(z)-1) if z[i] > z[i+1])
        old = self.column(swap(z,i))
        col = defaultdict(list)
        def add(x, poly, shift, scale=1):
            if shift == -1:
                assert poly[0] == 0
                poly, shift = poly[1:], 0
            row = col[x]
            size = len(poly)+shift
            if len(row) < size:
                row.extend([0]*(size-len(row)))
            for j,t in enumerate(poly, shift):
                row[j] += scale*t
        for x,poly in old.items():
            add(swap(x,i), poly, 0)
            add(x, poly, -1 if x[i] > x[i+1] else 1)
        corrections = [(x,p[0]) for x,p in col.items() if x != z and p and p[0]]
        for x,m in corrections:
            assert x[i] > x[i+1] and m > 0
            for y,poly in self.column(x).items():
                add(y, poly, 0, -m)
        ans = {}
        for x,p in col.items():
            while p and p[-1] == 0:
                p.pop()
            if p:
                assert min(p) >= 0 and p[0] == int(x == z)
                ans[x] = tuple(p)
        assert ans[z] == (1,)
        self.cache[z] = ans
        return ans

def word(z):
    if len(z) < 2:
        return [],1
    k = z.index(1)
    b = tuple(a-1 for a in z if a != 1)
    ops, den = word(b)
    ops = [(g,i+1) for g,i in ops]
    if k == 1:
        ops.append(('X',1))
    elif k == 2:
        if b[0] > b[1]:
            ops.append(('E',1))
            den *= 2
        else:
            ops.extend([('X',1),('X',2)])
    else:
        assert k == 0
    return ops, den

def word_counts(e, ops):
    group = {e: 1}
    for g,i in ops:
        a = i-1
        width = 2 if g == 'X' else 3
        out = Counter()
        for x,m in group.items():
            for t in permutations(x[a:a+width]):
                out[x[:a]+t+x[a+width:]] += m
        group = out
    return group

def audit(item, engines):
    z = tuple(map(int,item['w']))
    n = len(z)
    assert 1 <= n <= 7 and set(z) == set(range(1,n+1))
    lam = tuple(item['lambda'])
    assert lam in set(parts(n))
    engine = engines.setdefault(n,KL(n))
    lower = engine.column(z)
    val = lambda u: character_column(cycles(u)).get(lam,0)
    vals = Counter({s:0 for s in ['lower_unsigned','lower_signed','lower_forgotten','lower_unit_weights','upper_P_z_u','upper_P_z_u_signed','upper_dual_P','upper_dual_P_signed','upper_unit_weights','rook_suffix_min']})
    for u,p in lower.items():
        a = val(u)
        vals['lower_unsigned'] += sum(p)*a
        vals['lower_signed'] += parity(z)*parity(u)*sum(p)*a
        vals['lower_forgotten'] += parity(u)*sum(p)*a
        vals['lower_unit_weights'] += a
    rev = lambda x: tuple(n+1-i for i in x)
    dual = engine.column(rev(z))
    flag = tuple(min(z[i:]) for i in range(n))
    for u in permutations(range(1,n+1)):
        clock()
        a = val(u)
        if all(i >= j for i,j in zip(u,flag)):
            vals['rook_suffix_min'] += a
        if a and below(z,u):
            p = sum(engine.column(u)[z])
            q = sum(dual[rev(u)])
            sign = parity(z)*parity(u)
            vals['upper_P_z_u'] += a*p
            vals['upper_P_z_u_signed'] += a*p*sign
            vals['upper_dual_P'] += a*q
            vals['upper_dual_P_signed'] += a*q*sign
            vals['upper_unit_weights'] += a
    return {'input':item,'values':dict(vals),'matching_reported_value':[k for k,v in vals.items() if v == item.get('value')], 'negative_under':[k for k,v in vals.items() if v < 0]}

def flags(n, prefix=()):
    if len(prefix) == n:
        yield prefix
        return
    for a in range(prefix[-1] if prefix else 1, len(prefix)+2):
        yield from flags(n,prefix+(a,))

def exact_solve(matrix, rhs):
    m = len(rhs)
    A = [list(map(F,row))+[F(b)] for row,b in zip(matrix,rhs)]
    for j in range(m):
        k = next(k for k in range(j,m) if A[k][j])
        A[k],A[j] = A[j],A[k]
        d = A[j][j]
        A[j] = [v/d for v in A[j]]
        for i in range(m):
            if i != j and A[i][j]:
                d = A[i][j]
                A[i] = [v-d*w for v,w in zip(A[i],A[j])]
    return [r[-1] for r in A]

class RookCone:
    def __init__(self,n,pt,all_perms,types):
        m = len(pt)
        distinct = {}
        for c in flags(n):
            clock()
            v = [0]*m
            for w in all_perms:
                if all(x>=y for x,y in zip(w,c)):
                    v[types[w]] += 1
            distinct.setdefault(tuple(v),c)
        self.A = list(distinct)
        self.labels = [name(distinct[col]) for col in self.A]
        self.unit = [tuple(int(i==j) for i in range(m)) for j in range(m)]
        self.cols = self.A + self.unit
        self.s = pywraplp.Solver.CreateSolver('GLOP')
        self.rows = [self.s.Constraint(0,0) for _ in pt]
        self.var = []
        for k,col in enumerate(self.cols):
            x = self.s.NumVar(0,self.s.infinity(),'')
            self.var.append(x)
            for r,a in zip(self.rows,col):
                if a:
                    r.SetCoefficient(x,a)
            self.s.Objective().SetCoefficient(x,int(k>=len(self.A)))
        self.s.Objective().SetMinimization()

    def test(self,b):
        clock()
        for r,t in zip(self.rows,b):
            r.SetBounds(t,t)
        self.s.SetTimeLimit(max(1,min(3000,int(1000*(limit-(time.monotonic()-start))))))
        status = self.s.Solve()
        names = {getattr(pywraplp.Solver,k):k for k in ('OPTIMAL','FEASIBLE','INFEASIBLE','UNBOUNDED','ABNORMAL','NOT_SOLVED','MODEL_INVALID') if hasattr(pywraplp.Solver,k)}
        out = {'phase_one_status':names.get(status,str(status)),'membership':'UNKNOWN'}
        if status != self.s.OPTIMAL:
            return out
        L = len(self.A)
        def primal(weights):
            terms = [(j,t) for j,t in weights if t]
            if any(t<0 for j,t in terms):
                return False
            if any(sum(t*self.A[j][i] for j,t in terms)!=b[i] for i in range(len(b))):
                return False
            out.update(membership='YES',combination={self.labels[j]:str(t) for j,t in terms})
            return True
        def dual(y):
            d = lcm(*(t.denominator for t in y))
            sep = [int(t*d) for t in y]
            dot = lambda a: sum(x*t for x,t in zip(a,sep))
            if dot(b)<=0 or any(dot(col)>0 for col in self.A):
                return False
            out.update(membership='NO',separator=sep)
            return True
        if self.s.Objective().Value() < 1e-7:
            weights = [(j,F(x.solution_value()).limit_denominator(1000000)) for j,x in enumerate(self.var[:L]) if x.solution_value()>1e-10]
            if primal(weights):
                return out
        elif dual([F(r.dual_value()).limit_denominator(1000000) for r in self.rows]):
            return out
        # Reconstruct exactly from the simplex basis if rational rounding failed.
        ids = [j for j,x in enumerate(self.var) if x.basis_status()==self.s.BASIC]
        slack = [i for i,r in enumerate(self.rows) if r.basis_status()==self.s.BASIC]
        basis = [self.cols[j] for j in ids]+[self.unit[i] for i in slack]
        assert len(basis)==len(b)
        x = exact_solve(list(zip(*basis)),b)
        if primal([(j,t) for j,t in zip(ids,x) if j<L]):
            return out
        cost = [int(j>=L) for j in ids]+[0]*len(slack)
        assert dual(exact_solve(basis,cost))
        return out

max_n = int(params.get('n_max',7))
assert 1 <= max_n <= 7
historical = params.get('negative_list',[])
result = {'summary':'', 'historical_input_count':len(historical), 'historical_audit':[], 'degrees':{}, 'encoding':'Permutations and rook flags use one-based digits. Each KL exceptions map specifies all P(1): unlisted lower-interval entries are 1, entries outside the lower interval are 0. The partition order indexes trace vectors, cycle vectors, and dual separators. Word entries multiply on the right in listed order. Divide the word by its denominator. Cone certificates use cycle-type coordinates. An integer separator is nonpositive on every rook column and positive on the target.', 'claim_labels':{'word_factorization':{'author_support':'proved_here','justification':'See the recursive Hecke-algebra proof in the response summary.'}}}
try:
    # Validate normalization before using any historical diagnostics.
    e4 = KL(4)
    z4 = (3,4,1,2)
    hand = e4.column(z4)
    assert {u:sum(p) for u,p in hand.items() if sum(p)!=1} == {(1,2,3,4):2,(1,3,2,4):2}
    assert [sum(sum(p)*character_column(cycles(u)).get(lam,0) for u,p in hand.items()) for lam in parts(4)] == [8,4,4,0,0]
    result['3412_normalization_passed'] = True
    engines = {4:e4}
    for item in historical:
        result['historical_audit'].append(audit(item,engines))
    engines.clear()
    for n in range(1,max_n+1):
        clock()
        engine = KL(n)
        pt = list(parts(n))
        ix = {a:i for i,a in enumerate(pt)}
        all_perms = list(permutations(range(1,n+1)))
        types = {w:ix[cycles(w)] for w in all_perms}
        B = [w for w in all_perms if all(a>=i-2 for i,a in enumerate(w,1))]
        assert len(B)==(1 if n==1 else 2*3**(n-2))
        rec = {'partitions':pt,'expected':len(B),'rows':{},'singular':[],'minimum':None,'minimum_witness':None,'negative_traces':[],'word_failures':[],'checksum_failures':[],'cone_certificates':{},'complete':False}
        result['degrees'][n] = rec
        cone = RookCone(n,pt,all_perms,types)
        rec['distinct_rook_columns'] = len(cone.A)
        identity_vector = [0]*len(pt)
        identity_vector[-1] = 1
        assert cone.test(identity_vector)['membership']=='YES'
        if n>=2:
            impossible = [0]*len(pt)
            impossible[0] = 1
            assert cone.test(impossible)['membership']=='NO'
        transform = [[character_column(rho).get(lam,0) for rho in pt] for lam in pt]
        for z in B:
            clock()
            key = name(z)
            col = {u:sum(p) for u,p in engine.column(z).items()}
            # Any u <= z also lies in B: positions of letters <= j in z are all <= j+2, and the prefix rank inequalities preserve this property downwards.
            assert set(col)=={u for u in B if below(u,z)}
            counts = [0]*len(pt)
            for u,a in col.items():
                counts[types[u]] += a
            trace = [sum(a*b for a,b in zip(row,counts)) for row in transform]
            if trace[-1]!=int(z==engine.e) or sum(trace)!=sum(col.values()):
                rec['checksum_failures'].append(key)
                raise AssertionError('trace checksums at '+key)
            ops,den = word(z)
            if word_counts(engine.e,ops)!={u:a*den for u,a in col.items()}:
                rec['word_failures'].append(key)
                raise AssertionError('word mismatch at '+key)
            p,q = patterns(z)
            ex = {name(u):a for u,a in col.items() if a!=1}
            assert not q and bool(ex)==p
            if p:
                rec['singular'].append(key)
            val = min(trace)
            if rec['minimum'] is None or val<rec['minimum']:
                rec['minimum'] = val
                rec['minimum_witness'] = [key,pt[trace.index(val)]]
            rec['negative_traces'].extend([key,pt[j],a] for j,a in enumerate(trace) if a<0)
            ck = ','.join(map(str,counts))
            if ck not in rec['cone_certificates']:
                rec['cone_certificates'][ck] = cone.test(counts)
            rec['rows'][key] = {'P_exceptions':ex,'interval_size':len(col),'lambda_vector':trace,'word':ops,'denominator':den,'cycle_vector_key':ck}
        if n==5:
            assert set(rec['singular'])=={'34125','14523','35124','41523','45123'}
        rec['cone_counts_by_permutation'] = dict(Counter(rec['cone_certificates'][r['cycle_vector_key']]['membership'] for r in rec['rows'].values()))
        rec['complete'] = True
    result['summary'] = 'Completed all requested degrees. Per-degree minima, singular indices and their vectors, exact word tests, checksum tests, and rook-cone certificates are in degrees.'
except TimeoutError:
    result['summary'] = 'Stopped at the internal time limit. Only stored rows are reported. Inspect complete and expected for coverage.'
finally:
    recorded = [d['minimum'] for d in result['degrees'].values() if d['minimum'] is not None]
    result['minimum_over_stored_degrees_and_rows_evaluated'] = min(recorded,default=None)
    result['historical_input_note'] = 'No historical tuples supplied.' if not historical else 'Matches are numerical and can occur for multiple conventions.'
    with open('result.json','w') as f:
        json.dump(result,f,separators=(',',':'))