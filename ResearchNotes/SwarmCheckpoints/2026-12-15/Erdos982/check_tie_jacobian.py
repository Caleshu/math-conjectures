"""Controls for tie-jacobian-20261215.md. Uses sympy and numpy. Single-thread run."""
from fractions import Fraction as F
from math import cos,pi,sin,sqrt,lcm
from collections import Counter
import numpy as np
import sympy as sy

def formulas():
    b,s,d,t,y,m=sy.symbols("b s d t y m",positive=True)
    # Lower estimate on R(B) if (5) fails, positive branch.
    r=(d*s*b-(s-b)*(b/2+2-d*s/2)).subs(b,s*t*t)
    potential=lambda r,z:r/z-z**3/3-4*z
    rhs=sy.sqrt(s)*(1-t)**2/t*(s*(d/2+t*(t+2)/6)-2)
    assert sy.simplify(potential(r,t*sy.sqrt(s))-potential(d*s*s,sy.sqrt(s))-rhs)==0
    payoff=sy.Rational(13,4)*((2-2/m)*y*(1-y)+sy.Rational(4,5)*y*y/m)
    opt=sy.solve(payoff.diff(y),y)[0]
    val=65*(m-1)**2/(8*m*(5*m-7))
    assert sy.factor(payoff.subs(y,opt)-val)==0
    excess=sy.Rational(65,48)+(m-2)/32-val
    assert sy.factor(excess-(m-2)*(15*m*m-151*m+390)/(96*m*(5*m-7)))==0
    assert 151**2<4*15*390
    assert sy.simplify(2*s-(2*s)**2/(2*s+68*s/(3*(s-1)))-68*s/(3*s+31))==0
    return 4

def bounds():
    cnt=0
    for s in range(3,51):
        for b in range(s):
            for L in range(s-b+1):
                if not (b or L): continue
                H=F(b,2)+2 if s>=9 else b//2+(max(1,2-F(2,b)) if b else F(1,2))
                assert F(b*(b-1),2)+L*H<F((s*(s-1)//2+1)*(2*b+L),2*s)
                cnt+=1
    for n in range(24,10001):
        # Square both sides of F(P)>upper bound at n/2, if nonnegative.
        assert 2*(n-24)**2>(n-28)**2 or n<28
        cnt+=1
    for s in range(14,130):
        for b in range(1,s):
            for R in {s*s//2+(s%2),2*s*(s-1)//3}:
                z=F(R,s)
                limit=z*b-(s-b)*max(0,F(b,2)+2-z/2)
                if limit>2*b*(b-1)//3: continue
                # F(B) at the forbidden lower bound exceeds F(S).
                x=limit-F(b*b,3)-4*b
                y=R-F(s*s,3)-4*s
                if y>=0: assert x>0 and x*x*s>y*y*b
                elif x<0: assert x*x*s<y*y*b
                cnt+=1
    return cnt

def patterns(n,alt):
    rows=[]
    for i in range(n):
        extras=alt and (i+n//2)%2==1
        for step in range(1,(n+1)//2):
            C=[(i-step)%n,(i+step)%n]
            if extras and step==n//2-1: C.append((i+n//2)%n)
            for a,u in enumerate(C):
                for v in C[a+1:]:
                    rows.append((i,u,v,len(C)))
    assert sum(F(2,h) for i,u,v,h in rows)==n*(n-1)//2
    return rows

def matrix(P,rows,mod=None):
    n=len(P)
    A=[]
    for i,j,k,h in rows:
        u=[0]*(2*n)
        for x,y,z in ((i,k,j),(j,j,i),(k,i,k)):
            u[2*x:2*x+2]=[P[y][d]-P[z][d] for d in (0,1)]
        equal=sum((P[i][a]-P[j][a])**2-(P[i][a]-P[k][a])**2 for a in (0,1))
        if mod:
            assert equal%mod==0
            u=[x%mod for x in u]
        else: assert abs(equal)<1e-12
        A.append(u)
    return A

def modular_rank(n,alt,rows):
    # Exact reduction with a primitive root of the requisite order.
    N=lcm(4,n*(2 if alt else 1))
    for k in range(1,101):
        p=k*N+1
        if not sy.isprime(p): continue
        p=int(p)
        w=pow(int(sy.primitive_root(p)),k,p)
        inv2=(p+1)//2
        inv_i=pow(w,3*N//4,p)
        def angle(h):
            u,v=pow(w,h,p),pow(w,-h,p)
            return (u+v)*inv2%p,(u-v)*inv2*inv_i%p
        scale=1
        if alt and (n//2)%2: scale=(2*angle(N//(2*n))[0]-1)%p
        elif alt:
            c=angle(N//n)[0]
            disc=sy.sqrt_mod((c*c+3)%p,p)
            if disc is None: continue
            scale=(c+int(disc))*pow(3,-1,p)%p
        if not scale: continue
        P=[tuple(x*(scale if i%2 else 1)%p for x in angle(i*N//n)) for i in range(n)]
        if len(set(P))<n: continue
        A=matrix(P,rows,p)
        B={}
        for a in A:
            for h in range(len(a)):
                x=a[h]
                if not x: continue
                if h not in B:
                    f=pow(x,-1,p)
                    B[h]=[z*f%p for z in a]
                    break
                a=[(z-x*y)%p for z,y in zip(a,B[h])]
        corank=2*n-len(B)
        if corank==4: return corank
    raise AssertionError((n,alt,corank))

def scaling(n,alt,rows):
    step=2*pi/n
    scale=1.
    if alt:
        c=cos(step)
        scale=2*cos(step/2)-1 if (n//2)%2 else (c+sqrt(c*c+3))/3
    P=[tuple((scale if i%2 else 1)*u for u in (cos(i*step),sin(i*step))) for i in range(n)]
    A=np.array(matrix(P,rows)).reshape(len(rows),n,2)
    target=np.array([2./h*4/(n-1) for i,j,k,h in rows])
    h=np.ones(len(rows))
    for _ in range(600):
        W=A*h[:,None,None]
        gram=np.einsum("mvi,mvj->vij",W,W)
        M=np.linalg.inv(np.linalg.cholesky(gram)).swapaxes(1,2)
        V=np.einsum("mvi,vij->mvj",W,M)
        lev=np.sum(V**2,axis=(1,2))
        if np.max(abs(lev-target))<1e-10: break
        h*=np.sqrt(target/lev)
    assert np.max(abs(lev-target))<1e-10
    block=(V.reshape(len(rows),-1).T@V.reshape(len(rows),-1))
    assert max(np.max(abs(block[2*i:2*i+2,2*i:2*i+2]-np.eye(2))) for i in range(n))<1e-10
    assert np.sum(block**2)-2*n<=68*n/(3*(n-1))+1e-8
    return "scaled"

if __name__=="__main__":
    print("algebra",formulas(),"bounds",bounds(),flush=True)
    cnt=Counter()
    for n in list(range(3,32,2))+list(range(10,33,2)):
        alt=n%2==0
        rows=patterns(n,alt)
        cnt["modular nullity "+str(modular_rank(n,alt,rows))]+=1
        cnt[scaling(n,alt,rows)]+=1
        cnt["equations"]+=len(rows)
    print(dict(cnt))
