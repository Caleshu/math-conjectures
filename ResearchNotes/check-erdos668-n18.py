# Exact certificate for Erdős #668 at n=18.
# AMP, arXiv:2412.11914v2, Appendix A Table 2 supplies the graph6 input.
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(k,a): return tuple(k*x for x in a)
def minus(a,b): return plus(a,sc(-1,b))
def direction(v): return v if next(x for x in v if x) > 0 else sc(-1,v)
def edges(g):
    n=ord(g[0])-63
    bits=[(ord(c)-63 >> i)&1 for c in g[1:] for i in range(5,-1,-1)]
    return {(i,j) for (i,j),bit in zip(((i,j) for j in range(n) for i in range(j)),bits) if bit}
def eliminate(E,n):
    N=[{u for u in range(n) if tuple(sorted((u,v))) in E} for v in range(n)]
    M=[]
    for i,j in combinations(range(n),2):
        C=N[i]&N[j]
        assert len(C)<=2
        if len(C)==2:
            M.append([F(int(k in (i,j))-int(k in C)) for k in range(n)])
    piv=[]
    for k in range(n):
        r=len(piv)
        j=next((j for j in range(r,len(M)) if M[j][k]),None)
        if j is None: continue
        M[r],M[j]=M[j],M[r]
        a=M[r][k]
        M[r]=[x/a for x in M[r]]
        for j in range(len(M)):
            if j!=r and M[j][k]:
                M[j]=list(minus(M[j],sc(M[j][k],M[r])))
        piv.append(k)
    free=[i for i in range(n) if i not in piv]
    V=[tuple(-M[piv.index(i)][j] if i in piv else F(i==j) for j in free) for i in range(n)]
    return free,V
def q(a=0,b=0,c=0,d=0): return (F(a),F(b),F(c),F(d))
def mul(a,b):
    out=[F(0)]*4
    for i,j in product(range(4),repeat=2):
        out[i^j]+=a[i]*b[j]*(3 if i&j&1 else 1)*(rad if i&j&2 else 1)
    return tuple(out)
def ps(k,a): return tuple(sc(k,x) for x in a)
def pa(a,b): return tuple(plus(x,y) for x,y in zip(a,b))
def pd(a,b): return pa(a,ps(-1,b))
def cj(a): return a[0],sc(-1,a[1])
def cm(a,b):
    x,y=a; u,v=b
    return minus(mul(x,u),mul(y,v)),plus(mul(x,v),mul(y,u))
def sq(a): return plus(mul(a[0],a[0]),mul(a[1],a[1]))
def w(e): return q(F(1,2)),q(0,F(e,2))
zero=q(),q()
one=q(1),q()
WM=w(1)
from math import isqrt
def generic_rref(M):
    M=[list(map(F,r)) for r in M]
    piv=[]
    for k in range(len(M[0])):
        r=len(piv)
        j=next((j for j in range(r,len(M)) if M[j][k]),None)
        if j is None: continue
        M[r],M[j]=M[j],M[r]
        M[r]=list(sc(1/M[r][k],M[r]))
        for j in range(len(M)):
            if j!=r and M[j][k]: M[j]=list(minus(M[j],sc(M[j][k],M[r])))
        piv.append(k)
    return piv,M
def cand(n,E):
    free,L=eliminate(E,n)
    assert len(free)==5
    U=sorted({direction(minus(L[i],L[j]))[:4] for i,j in E})
    T=[(u,sc(s,v)) for u,v in combinations(U,2) for s in [-1,1] if minus(u,sc(s,v))!= (0,)*4 and direction(minus(u,sc(s,v))) in U]
    for B1,B2 in combinations(T,2):
        B=B1+B2
        p,M=generic_rref([B[i]+tuple(int(j==i) for j in range(4)) for i in range(4)])
        if p==[0,1,2,3]: break
    else: raise ValueError('no triangular basis')
    L2=[tuple(sum(l[i]*M[i][j+4] for i in range(4)) for j in range(4)) for l in L]
    U2=sorted({direction(minus(L2[i],L2[j])) for i,j in E})
    global rad
    rad=1
    ans=[]
    stale=[]
    for e in (-1,1):
        pairs=[(pa(ps(a,one),ps(b,WM)),pa(ps(c,one),ps(d,w(e)))) for a,b,c,d in U2]
        sqs=[(sq(a)[0],sq(b)[0]) for a,b in pairs]
        use=next(((a,b,A,B) for (a,b),(A,B) in zip(pairs,sqs) if A and B),None)
        if not use: stale.append(e);continue
        a,b,A,B=use
        xi=1-A-B
        dis=4*A*B-xi*xi
        if dis<0: continue
        # No square-free factorization needed unless testing equality for square or rad=3;
        # remove all square factors from the radicand.
        d=dis.numerator*dis.denominator
        f=1
        for p in range(2,isqrt(d)+1):
            while d%(p*p)==0 and d: d//=p*p;f*=p
        rad=d
        assert rad == 11  # checked before exact distance comparisons
        for sig in set((-1,1) if rad else (0,)):
            imag=F(f*sig,dis.denominator)
            v=q(imag) if rad==1 else q(0,imag) if rad==3 else q(0,0,imag)
            C=cm(ps(1/(2*A*B),cm(a,cj(b))), (q(xi),v))
            P=[]
            for l1,l2,l3,l4 in L2:
                P.append(pa(pa(ps(l1,one),ps(l2,WM)),cm(C,pa(ps(l3,one),ps(l4,w(e))))))
            if rad in [0,1,3]: assert all(not v[2] and not v[3] for p in P for v in p)
            D=[[sq(pd(x,y)) for y in P] for x in P]
            if any(D[i][j]==q() for i,j in combinations(range(n),2)):continue
            if {ij for ij in combinations(range(n),2) if D[ij[0]][ij[1]]==q(1)}!=E:continue
            # Keep all distances in a canonical square-free field and use dimension
            # agnostic fingerprints. Cross-rad comparisons below also detect issues.
            ans.append((e,sig,rad,D))
    return ans,stale
def iso(n, A, B):
    da=[tuple(sorted(r)) for r in A]; db=[tuple(sorted(r)) for r in B]
    assigned={}
    def bt(U):
        if not U:return True
        i,X=min(((i,[j for j in range(n) if j not in assigned.values() and da[i]==db[j] and all(A[i][k]==B[j][l] for k,l in assigned.items())]) for i in U), key=lambda t:len(t[1]))
        for j in X:
            assigned[i]=j
            if bt(U-{i}):return True
            del assigned[i]
        return False
    return bt(set(range(n)))

GS=["Q_HG_gT_`?cB?q?hiQ?QTAH^kB?","Q`G@O?oDII@YAWD_OHiGs@wqWBo","Q?CX@C_CAXOYAg@W`QOIbwINOV?","Q_GP@COCGC_LBeBXgwCP`iBDSK_","Q?GP?aHP_K?hAaAPtDbCidCpPi?","Q_GP?ggC?ZIA@KApSOQCx?{qKF_","Q_?oq?`APgPIWW?e_cas@?M]EF_","Q_?HGoSDHKBG?J?Ft?ROB_whBPW","Q_?HPGdI_oA_?N?oQ_ioQ_ix@VO","Q_?P@CgE?oi_?d?R_uOJRiGrNC?","Q_?Oh?`E?o_i?t@J?TZOIi?nN_?","QGCCIGdX?oq?c@?r?T[K_QPSgaw","Q??OP_g?WI_U@bdDHRBaKiIbE@_","Qw?G@_K?gDoOO`EBA`XbKaTPDQg","QKc?G_HW?G_b`_GqCSkFcSQpGeg","QwC?H?W@gA``Ab_XGKXAod@TQAw"]
total=0
expected=(2,4,2,1,2,4,4,2,1,2,1,2,2,2,2,2)
for i,g in enumerate(GS):
    E=edges(g)
    assert len(E)==46
    routes,stale=cand(18,E)
    assert routes and not stale and all(R==11 for _,_,R,_ in routes)
    reps=[]
    for e,sig,R,D in routes:
        if not any((R==S or {R,S}<={0,1,3}) and iso(18,D,C) for S,C in reps):
            reps.append((R,D))
    print(i+1,[(e,s,r) for e,s,r,d in routes],len(reps),stale)
    assert len(reps)==expected[i]
    total+=len(reps)
assert total==35
print('C(18) =',total)
