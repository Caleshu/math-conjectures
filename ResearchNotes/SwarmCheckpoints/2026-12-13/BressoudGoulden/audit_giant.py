#!/usr/bin/env python3
"""Independent evaluation of actual coefficient arrays on the boundary.
No external files or numerical libraries. Not a premise of the theorem."""
from functools import cache
from itertools import combinations
from math import factorial, comb
from random import Random
if not __debug__:
    raise SystemExit("Use Python without -O")
def tour(n,mask):
    row=[0]*n
    for k,(i,j) in enumerate(combinations(range(n),2)):
        if mask>>k&1:i,j=j,i
        row[i]|=1<<j
    return row

class Evaluation:
    def __init__(self,a):
        self.a=a
        self.n=len(a)
        self.full=(1<<len(a))-1
        self.M=a[0]
        self.s=sum(a)-self.M
        self.N=sum(a)
        self.D=sum(x*y for x,y in combinations(a,2))
        self.bound=factorial(self.N)//factorial(a[0])
        self.bytes=self.bound.bit_length()//8+1
        self.k=8*self.bytes
        self.mass=[sum(x for i,x in enumerate(a) if mask>>i&1) for mask in range(1<<self.n)]
        self.count=self.bound
        for x in a[1:]: self.count//=factorial(x)
        @cache
        def gauss(u,v):
            if u>v: return gauss(v,u)
            if not u:return 1
            z=gauss(u-1,v)
            result,rem=divmod((z<<((v+u)*self.k))-z, (1<<(u*self.k))-1)
            assert rem==0
            return result
        self.g=gauss

    def vector(self,z,D):
        b=self.bytes
        raw=z.to_bytes((D+1)*b,'little')
        return [int.from_bytes(raw[i:i+b],'little') for i in range(0,len(raw),b)]

    def evaluate(self,mask,probe=False):
        T=tour(self.n,mask)
        k=self.k
        a=self.a
        @cache
        def F(s):
            if not s:return 1
            ans=0
            for i,x in enumerate(a):
                if s>>i & 1:
                    sub=s^(1<<i)
                    d=self.mass[T[i]&sub]
                    ans+=(self.g(x-1,self.mass[sub])*F(sub))<<(d*k)
            return ans
        root=self.vector(F(self.full),self.D)
        assert sum(root)==self.count
        assert sum((2*i-self.D)*x for i,x in enumerate(root))==0
        mode=root.index(max(root))
        assert root[:mode+1]==sorted(root[:mode+1])
        assert root[mode:]==sorted(root[mode:],reverse=True)
        if self.s==3 and self.n==4:
            d=self.mass[T[0]]
            cyc=all((T[i]&14).bit_count()==1 for i in (1,2,3))
            for t in range((5*self.M+3)//4,7*self.M//4+1):
                assert root[t]-root[t-1]==3*self.M-2*t+(5-(t-d-1)%3 if cyc else 4)
        if not probe:return 1
        checks=0
        def step(s,prod,degree,m,depth):
            nonlocal checks
            D=degree+sum(a[i]*a[j] for i,j in combinations(range(self.n),2) if (s>>i)&(s>>j)&1)
            p=self.vector(prod*F(s),D)
            total=sum(p)
            assert total<=self.bound
            assert sum((2*i-D)*x for i,x in enumerate(p))==0
            # all signed inequalities in the proof, using squared integer tests
            for t in range(0,D+2):
                now=p[t] if t<=D else 0
                prev=p[t-1] if t>0 else 0
                last=p[t-2] if t>1 else 0
                dx=(2*t-1-D)
                if m>=3 and 192*dx**2>=9*self.M**2*m:
                    assert (now-prev)*dx<=0
                if m>=5 and 192*(dx-1)**2<=9*self.M**2*m:
                    assert now-2*prev+last<0
            checks+=1
            if not depth:return
            for i,x in enumerate(a):
                if not (s>>i)&1:continue
                sub=s^(1<<i)
                y=self.mass[sub]
                step(sub,prod*self.g(x-1,y),degree+(x-1)*y,m-int((s&1) and i!=0),depth-1)
        step(self.full,1,0,self.s,2)
        return checks

def main():
    rng=Random(1263)
    instances=0
    states=0
    for tail in [(1,1),(1,1,1),(2,1),(2,2),(3,1),(2,1,1),(1,1,1,1),
                 (3,1,1),(2,2,1),(1,)*5,(3,2,1),(1,)*6,(4,2,1),(1,)*7,(3,3,2),(1,)*8,(4,3,2),(2,)*5,(1,)*10]:
        M=64*sum(tail)
        e=Evaluation((M,)+tail)
        count=1<<comb(e.n,2)
        masks=range(count) if sum(tail)<=4 else [0,count-1]+[rng.randrange(count) for _ in range(6)]
        for i,z in enumerate(masks):
            states+=e.evaluate(z,probe=(i==2))
            instances+=1
        print("minority",tail,"orientations",len(masks),flush=True)
    print("PASS exact profiles",instances,"including conditional states",states)
if __name__=="__main__":
    main()
