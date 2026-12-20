"""Independent exact integer-geometry replay of the octagonal proof.
Random testing supplements, not replaces, the analytic argument.
"""
import itertools as I, random, math, collections
rng=random.Random(19062026)
O=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def hull(q):
    q=sorted(q)
    def part(q):
        a=[]
        for p in q:
            while len(a)>1 and O(a[-2],a[-1],p)<=0:a.pop()
            a.append(p)
        return a
    return part(q)[:-1]+part(q[::-1])[:-1]
def gen():
    a=[2*math.pi*i/8+rng.uniform(-.24,.24) for i in range(8)]
    Q=[(round(10000*math.cos(t)*rng.uniform(.9,1.1)),round(10000*math.sin(t)*rng.uniform(.9,1.1))) for t in a]
    P=hull(Q)
    if len(P)!=8:return
    for j in range(rng.choice([2,2,3,4,5])):
        for _ in range(100):
            v=(rng.randrange(-9000,9001),rng.randrange(-9000,9001)) if rng.random()<.3 else (rng.randrange(-1500,1501),rng.randrange(-1500,1501))
            if all(O(P[i],P[(i+1)%8],v)>0 for i in range(8)) and all(O(a,b,v)!=0 for a,b in I.combinations(P,2)):
                P.append(v);break
        else:return
    if all(O(a,b,c)!=0 for a,b,c in I.combinations(P,3)):return P
def replay(P):
    n=len(P); E=list(I.combinations(range(n),2)); ix={e:i for i,e in enumerate(E)}
    def e(a,b):return ix[tuple(sorted((a,b)))]
    def meet(aa,bb):
        a,b=E[aa];c,d=E[bb]
        if len({a,b,c,d})<4:return True
        a,b,c,d=map(P.__getitem__,(a,b,c,d))
        return O(a,b,c)*O(a,b,d)<0 and O(c,d,a)*O(c,d,b)<0
    dis=[sum(1<<f for f in range(len(E)) if not meet(s,f)) for s in range(len(E))]
    pairs=[(1<<a)|(1<<b)|(dis[a]&dis[b]) for a,b in I.combinations(range(len(E)),2) if meet(a,b)]
    def mask(S):return sum(1<<s for s in S)
    def check(S):
        m=mask(S)
        assert len(S) in (8,9) and all(m&p for p in pairs), ("bad state",P,[E[i] for i in S])
    def edge(A,B):
        check(A);check(B)
        assert len(A)==len(B)==9
        x=A-B;y=B-A
        assert len(x)==len(y)==1 and not meet(next(iter(x)),next(iter(y))),("bad move", P,[E[i] for i in A],[E[i] for i in B])
        graph[frozenset(A)].add(frozenset(B));graph[frozenset(B)].add(frozenset(A))
    graph=collections.defaultdict(set)
    def h(i):return e((i-1)%8,i%8)
    def d(i):return e(i%8,(i+4)%8)
    def t(i):return e((i+1)%8,(i+4)%8)
    def z(x,i):return e(x,i%8)
    Hs={h(i) for i in range(8)}
    def H(j,a,b):return (Hs-{h(j)}) | {a,b}
    def w(x,i):return int(O(P[i%8],P[(i+4)%8],P[x])<0)
    def rotate_type(x):
        word=tuple(w(x,i) for i in range(8))
        for i in range(8):
            W=word[i:]+word[:i]
            if W==(0,0,0,0,1,1,1,1):return 1,i
            if W==(0,0,1,0,1,1,0,1):return 2,i
        raise AssertionError(word)
    def transition(x,i):
        A=H(i,z(x,i),d(i+2));B=H(i+1,z(x,i),d(i+2))
        X=(A&B)|{e((i+3)%8,(i+5)%8)}
        edge(A,X);edge(X,B)
    def samepar(A,j,k):
        if d(k+2) in A: X=(A-{h(k)})|{t(k+2)}
        elif d(k+1) in A:X=(A-{h(k)})|{t(k)}
        else:raise AssertionError("no diameter")
        edge(A,X)
    def type1(x,i):
        transition(x,i)
        for j in [i,i+1]:
            A=H(j,z(x,i),d(i+2));B=H(j,z(x,i),z(x,i+7));C=H(j,z(x,i),d(i))
            edge(A,B);edge(B,C)
            for k in range(j+2,j+8,2):
                if d(k+2) in A or d(k+1) in A:samepar(A,j,k)
                else:samepar(C,j,k)
        edge(H(i,z(x,i),z(x,i+7)),H(i,z(x,i+7),d(i+1)))
        return H(i,z(x,i),d(i+2))
    def type2(x,i):
        transition(x,i)
        A=H(i,z(x,i),d(i+2));B=H(i,z(x,i),z(x,i+5));C=H(i+6,z(x,i),z(x,i+5));D=H(i+6,z(x,i+5),d(i+7))
        edge(A,B);edge(B,C);edge(C,D);transition(x,i+5)
        samepar(A,i,i+4);samepar(D,i+6,i+2)
        return A
    def connected(A):
        seen={frozenset(A)};q=list(seen)
        for x in q:
            for y in graph[x]-seen:seen.add(y);q.append(y)
        assert not set.intersection(*map(set,seen)),("failed coverage",P,[E[i] for i in set.intersection(*map(set,seen))])
    types=[(rotate_type(x),x) for x in range(8,n)]
    for (tp,i),x in types:
        if tp==1:
            A=type1(x,i);connected(A);return "type1"
    ((_,i),x),((_,j),y)=types[:2];r=(j-i)%8
    assert r in [0,2,3,5,6],(P,i,j)
    if r in [5,6]:x,y=y,x;i,j=j,i;r=(j-i)%8
    A=type2(x,i)
    if r==0:
        B=H(i+1,z(x,i),d(i+2))
        for k in [i+3,i+7]:edge(B,(B-{h(k)})|{e(x,y)})
    elif r==2:
        type2(y,j)
        B=H(i,z(x,i),z(x,i+5));C=H(i,z(x,i),z(y,i+7));D=H(i,z(y,i+2),z(y,i+7))
        edge(B,C);edge(C,D)
    elif r==3:
        type2(y,j)
        B=H(i+1,z(x,i),d(i+2));C=H(i+1,z(y,i),d(i+2));ch=e((i+3)%8,(i+5)%8)
        U=(B-{h(i)})|{ch};V=(U-{ch})|{z(y,i)};W=(V-{z(x,i)})|{ch}
        edge(B,U);edge(U,V);edge(V,W);edge(W,C)
    connected(A);return "type2-r"+str(r)
if __name__=="__main__":
    counts=collections.Counter()
    for _ in range(1600):
        P=gen()
        if P:counts[replay(P)]+=1
    print(dict(counts), "total",sum(counts.values()))
