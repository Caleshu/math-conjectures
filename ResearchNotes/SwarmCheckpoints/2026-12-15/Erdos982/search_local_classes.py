"""Optional certificate search. Replay uses no solver."""
from check_local_classes import *
from scipy.optimize import linprog
from scipy.sparse import csc_matrix,hstack
import networkx as nx
from time import time

def refine(h,maxrounds=35):
    t0=time()
    R=Ring(h)
    E,S,d,eq=assemble(R)
    print(h,len(E),len(S),len(eq),round(time()-t0,3),flush=True)
    def mat(A):
        ii=[];jj=[];c=[]
        for i,g in enumerate(A):
            for x,v in g.items():
                if v:ii.append(i);jj.append(x);c.append(v)
        return csc_matrix((c,(ii,jj)),shape=(len(A),len(E)))
    M=mat([Counter({i:1 for i in range(len(E))})]+eq)
    cuts=[];marks=[]
    @lru_cache(80000)
    def ok(t,r,i,b,j):
        return compatible(R,t,r,S[t][r][i][1],b,S[t][b][j][1])
    c=[-float(a*420) for a in d]
    for loop in range(maxrounds):
        res=linprog(c,A_ub=mat(cuts) if cuts else None,b_ub=[0]*len(cuts) if cuts else None,
                    A_eq=M,b_eq=[1]+[0]*len(eq),bounds=(0,None),method="highs")
        assert res.success
        x=res.x
        print("round",loop,len(cuts),round(res.fun/420,6),sum(x>1.e-7 for x in x),round(time()-t0,3),flush=True)
        if res.fun>=-1.e-6:break
        ni=len(cuts)
        for t,P in sorted(S.items()):
            active={r:[a for a,(i,s) in enumerate(L) if x[i]>1.e-7] for r,L in sorted(P.items())}
            for r,U in active.items():
                for b,V in active.items():
                    if b==r or not U:continue
                    graph=nx.DiGraph()
                    for a in U:
                        graph.add_edge("s",(0,a),capacity=float(x[P[r][a][0]]))
                        for c0 in V:
                            if ok(t,r,a,b,c0):graph.add_edge((0,a),(1,c0),capacity=10.)
                    for c0 in V:graph.add_edge((1,c0),"t",capacity=float(x[P[b][c0][0]]))
                    val,(L0,L1)=nx.minimum_cut(graph,"s","t",flow_func=nx.algorithms.flow.edmonds_karp)
                    if val+1.e-7<sum(x[P[r][a][0]] for a in U):
                        sel=tuple(a for a in U if (0,a) in L0)
                        if not sel:continue
                        gs=diff(row(P[r][a] for a in sel),
                                row(v for j,v in enumerate(P[b]) if any(ok(t,r,a,b,j) for a in sel)))
                        cuts.append(gs)
                        marks.append((t,r,sel,b))
        if ni==len(cuts):
            print("stalled at",res.fun)
            return
    else:return
    A=mat(eq).T
    res=linprog([1]*len(eq)*2+[4]*len(cuts),A_ub=-hstack((A,-A,mat(cuts).T)),b_ub=c,
                bounds=(0,None),method="highs")
    assert res.success
    L=len(eq)
    coeff=list(res.x[:L]-res.x[L:2*L])+list(res.x[2*L:])
    for D in (30,1000,100000,10000000):
        Q=[Fr(float(v)).limit_denominator(D)/420 for v in coeff]
        nonzero=[(j,a.numerator,a.denominator) for j,a in enumerate(Q) if a]
        print("weights",len(nonzero),"max denominator",max(abs(v[2]) for v in nonzero),flush=True)
        got=[Fr(0)]*len(E)
        for a,g in zip(Q,eq+cuts):
            if a:
                for i,v in g.items():got[i]+=a*v
        if all(a>=b for a,b in zip(got,d)) and min(Q[L:],default=0)>=0:break
    else:raise AssertionError("need exact reconstruction")
    cert=[(i if i<L else marks[i-L],num,den) for i,num,den in nonzero]
    print("CERT",h,repr(cert),flush=True)
    return cert
