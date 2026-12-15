"""Exact local distance-class certificates. Python 3.10 or newer, no packages for replay."""
from fractions import Fraction as Fr
from collections import Counter,defaultdict
from functools import cache,lru_cache,cmp_to_key
from itertools import combinations, product
from math import cos,pi
import sys

def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))

def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))

def scale(n,a):
    return tuple(n*x for x in a)

@cache
def cyclo(h):
    # monic polynomials, constant term first
    f=[-1]+[0]*(h-1)+[1]
    for j in range(1,h):
        if h%j: continue
        g=cyclo(j)
        q=[0]*(len(f)-len(g)+1)
        for k in reversed(range(len(q))):
            q[k]=f[k+len(g)-1]
            for i,c in enumerate(g):
                f[i+k]-=c*q[k]
        assert not any(f)
        f=q
    return tuple(f)

def sine_bounds(h,d):
    # Isolate all h-1 roots of sin(h*a)/sin(a) in x=2*cos(a).
    # Floats only propose brackets. Strict sign changes certify all of them.
    B=2**40
    def U(t,D):
        u,v=0,1
        for k in range(1,h):
            u,v=v,t*v-D*D*u
        return v
    br=[]
    for j in range(1,h):
        c=round(B*2*cos(j*pi/h))
        lo,hi=c-3,c+3
        assert -2*B<lo<hi<2*B and (not br or hi<br[-1][0])
        assert U(lo,B)*U(hi,B)<0
        br.append((lo,hi))
    lo,hi=br[1]
    for k in range(60):
        mid=lo+hi
        side=U(mid,B*2)*U(lo,B)
        B*=2
        if side<0:lo,hi=lo*2,mid
        elif side>0:lo,hi=mid,hi*2
        else:
            lo=hi=mid
            break
    # interval sin(j*a)/sin(a), all endpoints in units of 1/B
    L=[(0,0),(B,B)]
    while len(L)<d:
        v=[x*y for x in (lo,hi) for y in L[-1]]
        a,b=L[-2]
        L.append((min(v)//B-b,-((-max(v))//B)-a))
    return B,L[:d]

class Ring:
    def __init__(self,h):
        self.h=h
        f=cyclo(h)
        self.d=d=len(f)-1
        self.zero=(0,)*d
        self.one=(1,)+(0,)*(d-1)
        self.unit=scale(h,self.one)
        self.f=f
        self.w=[self.one]
        for i in range(1,2*h+1):
            v=self.w[-1]
            self.w.append(minus((0,)+v[:-1],scale(v[-1],f)))
        assert self.w[h]==self.one
        self.B,self.I=sine_bounds(h,d)
        self.P=[scale(h,self.w[j]) for j in range(h)]
        self.Q=[minus(self.unit,z) for z in self.P]
        self.A=[None]
        for j in range(1,h):
            z=self.zero
            for k in range(h):
                z=plus(z,scale(h-1-k,self.w[(j*k)%h]))
            assert minus(z,self.rot(z,j))==self.unit
            self.A.append(z)
        self.J={z:i for i,z in enumerate(self.A) if i}
        self.cmp=cmp_to_key(self.compare)
    def lin(self,terms):
        v=[0]*self.d
        for n,w in terms:
            if n:
                for j,c in enumerate(w):
                    if c:v[j]+=n*c
        return tuple(v)
    @lru_cache(60000)
    def rot(self,u,i):
        i%=self.h
        return self.lin((a,self.w[j+i]) for j,a in enumerate(u))
    @lru_cache(60000)
    def bar(self,u):
        return self.lin((a,self.w[self.h-j]) for j,a in enumerate(u))
    @lru_cache(80000)
    def norm(self,z):
        # squared norm = sum_i z_i w^i bar(z)
        u=self.bar(z)
        return self.lin((a,self.rot(u,j)) for j,a in enumerate(z) if a)
    @lru_cache(120000)
    def d2(self,u,v):
        return self.norm(minus(u,v))
    @lru_cache(80000)
    def xy(self,z):
        # approximate both signs by interval arithmetic
        # axes Im(w*z)-cos(a)*Im(z) and Im(z), with a common positive factor.
        a=self.rot(z,1)
        b=self.rot(z,-1)
        def iv(v):
            lo=hi=0
            for k,(x,y) in zip(v,self.I):
                if k>=0:lo+=k*x;hi+=k*y
                else:lo+=k*y;hi+=k*x
            return (lo+hi,hi-lo)
        return iv(minus(a,b)),iv(z)
    def compare(self,u,v):
        for i,((a,b),(x,y)) in enumerate(zip(self.xy(u),self.xy(v))):
            if a-x>b+y:return 1
            if x-a>b+y:return -1
            z=minus(u,v)
            assert self.bar(z)==(scale(-1,z) if i==0 else z)
        assert u==v
        return 0
    @lru_cache(160000)
    def ori(self,p,q,r):
        # exact sign of oriented area from two independently rescaled axes
        ((x,a),(y,b)),((u,c),(v,d)),((s,e),(t,f))=self.xy(p),self.xy(q),self.xy(r)
        u-=x;v-=y;s-=x;t-=y
        c+=a;d+=b;e+=a;f+=b
        val=u*t-v*s
        err=abs(u)*f+abs(t)*c+c*f+abs(v)*e+abs(s)*d+d*e
        if abs(val)>err:return 1 if val>0 else -1
        z=minus(q,p);w=self.bar(minus(r,p))
        prod=self.lin((k,self.rot(w,j)) for j,k in enumerate(z) if k)
        assert prod==self.bar(prod)
        return 0
    def convex(self,F):
        if len(F)<=2:return True
        def half(L):
            H=[]
            for p in L:
                while len(H)>1 and self.ori(H[-2],H[-1],p)<=0:H.pop()
                H.append(p)
            return len(H)
        P=sorted(F,key=self.cmp)
        return half(P)+half(reversed(P))==len(F)+2
    @lru_cache(40000)
    def index(self,u,v):
        for i in range(self.h):
            if self.rot(u,i)==v:return i
        return None
    def allowed(self,F):
        for p in F:
            r={}
            for q in F:
                if p==q:continue
                d=self.d2(p,q)
                if d in r and self.index(minus(r[d],p),minus(q,p)) is None:
                    return False
                r[d]=q
        return True
    def good(self,F):
        return self.convex(F) and self.allowed(F)
    def canonical(self,F):
        G=tuple(sorted(self.bar(x) for x in F))
        return min(tuple(sorted(F)),G,tuple(sorted(minus(self.unit,x) for x in F)),
                   tuple(sorted(minus(self.unit,x) for x in G)))

def catalog(R):
    h=R.h
    p,q=R.zero,R.unit
    K=(h-1)//2
    idx=set()
    for mask in range(1<<K):
        t=[0]+[j+1 for j in range(K) if (mask>>j)&1]
        for b in t:
            idx.add(tuple(sorted((j-b)%h for j in t)))
    # A class at p or q contains the other endpoint.
    left=sorted({frozenset(R.P[i] for i in t) for t in idx},key=lambda S:tuple(sorted(S)))
    right=sorted({frozenset(R.Q[i] for i in t) for t in idx},key=lambda S:tuple(sorted(S)))
    PS,QS=set(R.P),set(R.Q)
    ap=[R.A[1:1+K],R.A[-K:]]
    AS=set(ap[0]+ap[1])
    dom=PS|QS|AS
    # An off-edge class with p,q among its targets.
    supp={None:[frozenset()]}
    for j,z in enumerate(R.A):
        if z not in AS:continue
        supp[z]=[frozenset(minus(z,R.rot(z,i)) for i in t) for t in sorted(idx) if j in t]
        assert all({p,q}<=T for T in supp[z])
    found=set()
    @lru_cache(40000)
    def possible(z,F):
        if z is None:return supp[None]
        d=R.d2(z,p)
        present={u for u in F if R.d2(u,z)==d}
        return [T for T in supp[z] if present<=T and not (T & (dom-F)) and R.good(T|F)]
    for L in left:
        for U in right:
            if L & QS != U & PS:continue
            B=L|U
            if not R.good(B):continue
            cand=[]
            for group in ap:
                known=B.intersection(group)
                if known:
                    assert len(known)==1
                    cand.append(list(known))
                else:
                    cand.append([None]+[z for z in group if z not in PS|QS and R.good(B|{z})])
            for x,y in product(*cand):
                F=B|({x,y}-{None})
                if not R.good(F):continue
                for T,V in product(possible(x,F),possible(y,F)):
                    S=F|T|V
                    if not R.good(S):continue
                    # Extra stars would only weaken the certificate.
                    # Drop impossible apex extensions.
                    if any(z is not None and any(R.d2(z,u)==R.d2(z,p) for u in S-G)
                           for z,G in ((x,T),(y,V))):continue
                    found.add(R.canonical(S))
    return sorted(found)

def appearances(R,F):
    h=R.h
    p,q=R.zero,R.unit
    for v in F:
        if v not in (p,q) and R.d2(v,p)!=R.d2(v,q):continue
        base=q if v==p else p
        D=R.d2(v,base)
        T=[i for i in F if R.d2(i,v)==D]
        if len(T)<2:continue
        idx={R.index(minus(base,v),minus(i,v)):i for i in T}
        assert None not in idx and len(idx)==len(T)
        for sign in (1,-1):
            for j in idx:
                t=tuple(sorted(((u-j)*sign)%h for u in idx))
                if max(t)*2<h:break
            else:raise AssertionError()
            if t>tuple(t[-1]-i for i in reversed(t)):continue
            def norm(z):
                w=minus(z,v)
                if v==q:w=scale(-1,w)
                elif v!=p:w=minus(R.rot(w,R.J[v]),w)
                w=R.rot(w,-j)
                return w if sign>0 else R.bar(w)
            L=[v]+[idx[(j+sign*u)%h] for u in t]
            assert [norm(i) for i in L]==[p]+[R.P[a] for a in t]
            role=tuple(i for i,u in enumerate(L) if u in (p,q))
            assert len(role)==2
            yield t,role,frozenset(norm(i) for i in F)

def visible(R,F,a,b,x):
    d=R.d2(a,b)
    if R.d2(x,a)==d or R.d2(x,b)==d or R.d2(x,a)==R.d2(x,b):return True
    return any(R.d2(z,a)==R.d2(z,b)==R.d2(z,x) for z in F)

def compatible(R,t,r,F,b,G):
    U=F|G
    if not R.convex(U):return False
    L=[R.zero]+[R.P[j] for j in t]
    def conflict(r,F,G):
        a,c=(L[j] for j in r)
        return any(visible(R,F,a,c,x) for x in G-F)
    return not conflict(r,F,G) and not conflict(b,G,F) and R.allowed(U)

def row(L):
    return Counter(i for i,s in L)
def diff(c,d):
    g=c.copy();g.subtract(d)
    return Counter({i:v for i,v in g.items() if v})

def assemble(R):
    E=catalog(R)
    S=defaultdict(lambda:defaultdict(list))
    d=[]
    for i,F in enumerate(E):
        for t,r,V in appearances(R,F):
            S[t][r].append((i,V))
        m,n=(sum(R.d2(z,a)==R.d2(R.zero,R.unit) for z in F) for a in (R.zero,R.unit))
        d.append(1-Fr(1,m)-Fr(1,n))
    eq=[]
    # A role occurs once per oriented class, with both orientations for a symmetric class.
    for t,P in sorted(S.items()):
        ref=row(P[min(P)])
        assert len(P)==(len(t)+1)*len(t)//2
        for r,L in sorted(P.items()):
            g=diff(row(L),ref)
            if g:eq.append(g)
    return E,S,d,eq

def cut(R,S,mark):
    t,r,sel,b=mark
    assert len(set(sel))==len(sel)
    U=[S[t][r][j] for j in sel]
    V=[(j,G) for j,G in S[t][b] if any(compatible(R,t,r,F,b,G) for i,F in U)]
    return diff(row(U),row(V))

def replay(h,cert):
    assert __debug__, "run without -O"
    R=Ring(h)
    E,S,d,eq=assemble(R)
    multiplicities=[Fr(0)]*len(E)
    ncuts=0
    for code,num,den in cert:
        a=Fr(num,den)
        if isinstance(code,int):
            g=eq[code]
        else:
            assert a>=0
            g=cut(R,S,code)
            ncuts+=1
        for i,c in g.items():
            multiplicities[i]+=a*c
    slack=[a-b for a,b in zip(multiplicities,d)]
    assert min(slack)>=0
    print("h",h,"types",len(E),"classes",len(S),"equations",len(eq),
          "terms",len(cert)-ncuts,"cuts",ncuts,"min slack",min(slack),
          "strict",sum(a>0 for a in slack),flush=True)

if __name__=="__main__":
    from local_class_weights import certificates
    for h in map(int,sys.argv[1:] or sorted(certificates)):
        replay(h,certificates[h])
