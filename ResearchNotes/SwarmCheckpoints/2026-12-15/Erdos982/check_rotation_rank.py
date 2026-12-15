"""Small independent exact tests for rotation-rank-20261215.md. Python 3 stdlib."""
import math, itertools, random
from fractions import Fraction as F

def plus(B, C, n):
    return {(a+b)%n for a in B for b in C}

def group_test():
    count=0
    for d in range(1,30):
        for mask in range(1<<(d//2)):
            B={0}
            for i in range(1,1+d//2):
                if (mask>>(i-1))&1:
                    B.update([i,d-i])
            if math.gcd(d,*B)!=1: continue
            if any((2*(a+b))%d not in B for a in B for b in B): continue
            assert {(2*a)%d for a in range(d)}<=B
            assert len(plus(B,B,d))==d
            count+=1
    return count

def reflection(loss, n):
    A={i:x for i,x in enumerate(loss) if x}
    t=len(A)
    if not t: return None
    M=max(t-sum(A.get((2*i-j)%n)==v for j,v in A.items()) for i in A)
    if M==0 or 5*M>=t: return None
    T={2*a%n for a in A}
    B=plus(T,{-a for a in T},n)
    step=math.gcd(n,*B)
    H=set(range(0,n,step))
    assert plus(B,B,n)==H
    assert {(2*a)%n for a in H}<=B
    R={u:sum(A.get((j+u)%n)==v for j,v in A.items()) for u in H}
    assert min(R.values())>=t-4*M and min(R[u] for u in B)>=t-2*M
    d=len(H)
    grids={}
    base=min(A)
    for j,r in A.items():
        assert (2*(j-base))%step==0
        grid=(2*(j-base)//step)%(2*d)
        grids.setdefault((grid%2,r),set()).add(grid)
    sizes=[len(g) for g in grids.values()]
    s=max(sizes)
    assert 2*len(B)>=d+s
    e=sum(z*(d-z) for z in sizes)
    assert e==sum(t-w for w in R.values())<=(3*d-s)*M
    large=[(r,g) for (_,r),g in grids.items() if 2*len(g)>d]
    assert 1<=len(large)<=2
    if len(large)==1:
        assert t-s<=4*M
        return "one"
    assert B==H and e<=2*M*d
    (U,G),(V,L)=sorted(large,reverse=True)
    if any((x-1)%(2*d) in G and (x+1)%(2*d) in G for x in L):
        assert t-len(G)-len(L)<=4*M
        return "two"
    assert t-s<=4*M
    return "discard"

def grid_test():
    from collections import Counter
    cnt=Counter()
    for n in range(3,10):
        for A in itertools.product(range(3),repeat=n):
            if A[0]: cnt[reflection(A,n)]+=1
    rng=random.Random(98215)
    for n in range(11,71):
        for _ in range(22):
            palette=rng.choice([(1,1),(2,1),(0,1)]) if n%2==0 else (1,1)
            A=[palette[i%2] for i in range(n)]
            for i in rng.sample(range(n),rng.randrange(1,n//5+1)):
                A[i]=rng.choice([0,1,2,3])
            cnt[reflection(A,n)]+=1
    cnt.pop(None,None)
    assert cnt["one"]>0 and cnt["two"]>0
    return cnt

def vrank(rows,p=101):
    basis={}
    for row in rows:
        v=row[:]
        for j in range(len(v)):
            x=v[j]
            if not x: continue
            if j not in basis:
                f=pow(x,-1,p)
                basis[j]=[(z*f)%p for z in v]
                break
            v=[(a-x*b)%p for a,b in zip(v,basis[j])]
    return len(basis)

def interpolation_test():
    # Rank of the formal equality system over F_101. Argument labels
    # need only be nonzero and distinct within a vertex, independently assigned.
    assert vrank([[1,1],[1,1]])==1 and vrank([[1,1],[1,0]])==2
    rng=random.Random(982)
    count=0
    for n in range(4,17):
        for _ in range(25):
            E=[(i,j) for j in range(n) for i in range(j) if rng.random()<.8]
            arguments=[rng.sample(range(1,101),n) for i in range(n)]
            rows=[]
            deg=[0]*n
            for i,j in E:
                row=[0]*(3*n)
                for k,sign in ((i,1),(j,-1)):
                    x=arguments[k].pop()
                    deg[k]+=1
                    row[3*k:3*k+3]=[sign%101,-sign*x%101,-sign*pow(x,-1,101)%101]
                rows.append(row)
            dim=3*n-vrank(rows)
            expected=sum(F(sum(max(0,3-u) for u in range(d+1)),d+1) for d in deg)
            assert dim<=expected<=sum(F(6,d+1) for d in deg)
            count+=1
    return count

def fractions_test():
    count=0
    for d in range(1,101):
        for a in range((d+1)//2):
            for b in range((d+1)//2):
                if 2*a+b>=d:
                    assert d*(d-max(a,b))<=2*(a*(d-a)+b*(d-b))
                    count+=1
    return count

if __name__=="__main__":
    print("finite groups",group_test())
    print("approximate reflections",dict(grid_test()))
    print("fractions",fractions_test())
    print("interpolation",interpolation_test())
