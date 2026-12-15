"""Independent checks for two-rings-elementary-20261215.md.

Run with /opt/homebrew/bin/python3.10 -B check_two_rings_elementary.py.
No floating-point classification and no claim of formal verification.
"""
from itertools import product
from fractions import Fraction as Q
from collections import Counter
import sympy as S

def identities():
    r,s,a,b,x,y=S.symbols("R s a b x y",positive=True)
    e=r-1
    def zero(f):
        assert S.cancel(f)==0, S.factor(f)
    c=(r-1)/(r+1)
    zero(1-((1-s*s)/2+s*a)**2 - s*s*(1-a*a) -
         (1-s*s)*(1-s*a-(1-s*s)/4))
    zero(s-(1-s*s)/2-(2*s*s-1)-(1-s)*(3*s+1)/2)
    zero(4*(r*r-1)-(r+1)**2-(3*r-5)*(r+1))
    co=lambda x:(1-x*x)/(1+x*x)
    si=lambda x:2*x/(1+x*x)
    # Chord projection for an intervening inner vertex.
    zero((1+x*y)-r*(1-x*y)-(r+1)*(x*y-c))
    zero(si(x)/(r-co(x)) - x*(1-c)/(x*x+c))
    # Lower bound for the inner difference from the midpoint.
    zero((r-co(x))*co(y)+si(x)*si(y)-(r-co(x))
         -2*y*(si(x)-(r-co(x))*y)/(1+y*y))
    zero(c**2/(e**2/(4-e**2)) - (3-r)/(r+1))
    zero((1-co(x)) - 2*x*x/(1+x*x))
    zero(1-1/r-e**2/2-e*(2-r)*(r+1)/(2*r))
    # Endpoint displacements and bound (5).
    zero(4*(e/2)**3-3*(e/2) -(-r*e/2-(r*r-1)/(2*r))
         - e**3*(r+1)/(2*r))
    zero(4-e**2-(r+1)**2/r**2-(r+1)*(r-1)*(1+2*r-r*r)/r**2)
    # Roots of the reverse-tie equation in y=tan(k/2).
    poly=S.Poly(S.cancel(((r-co(x))*co(y)+si(x)*si(y)-(r*r-1)/2)*(1+y*y)),y)
    zero(poly.nth(0)/poly.nth(2)-
         (e*e-4*x*x/(1+x*x))/(e*(r+3)+4*x*x/(1+x*x)))
    # Explicit rational pi bounds in sections 5 and 7.
    assert Q(6,7)+7*Q(22,7)**2/486<1
    assert 20*Q(22,7)**2<243
    zero(1+r*r+2*r*(1-e*e/2)-(4+4*e-e**3))
    zero(((r*r-1)/2)**2-e*e-e**3*(r+3)/4)
    # Last contradiction of section 8.
    al,g,k,d=S.symbols("alpha g k d")
    step=k+2*g-al
    zero(2*al+(k-g)+k+step-(al+3*k+g))
    print("symbolic and endpoint checks passed")

# Use rational Cartesian vectors sharing a positive denominator. An input
# t gives a unit ray at angle 2 arctan(t). The second rotation makes u
# satisfy |z-u|=|z-v| identically. Its radius need not be rational.
def mul(a,b):
    x,y=a; r,s=b
    return x*r-y*s,x*s+y*r
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def sub(a,b): return a[0]-b[0],a[1]-b[1]
def add(a,b): return a[0]+b[0],a[1]+b[1]
def sm(n,a):return n*a[0],n*a[1]
def sq(a):return dot(a,a)
def ray(i,j):return (j*j-i*i,2*i*j),j*j+i*i

def local():
    cnt=Counter()
    for i in range(1,95):
        zn,dz=ray(i,64)
        for j in range(1,70):
            rot,dr=ray(j,64)
            d=dz*dr
            z=sm(dr,zn);v=(d,0)
            u=add(z,mul(rot,sub((dz,0),zn)))
            assert sq(sub(z,u))==sq(sub(z,v))
            # Small counterclockwise sector v,u,z and R<5/3.
            if not (u[1]>0 and cross(u,z)>0 and d*d<sq(u) and 9*sq(u)<25*d*d):
                continue
            # Evaluate convexity support at v by the actual headings.
            # The upper endpoint of the allowed t interval is
            # 2 arg(u-v)-arg(u). This direct test uses no arctangents.
            w=sub(u,v)
            if cross(mul(u,z),mul(w,w))<=0:continue
            # Guard the lifted angle and avoid other windings in the test.
            if w[0]<=0 or z[0]<=0:continue
            cnt["local"]+=1
            def smaller_than_h0(point):
                # point=u or conjugate(z)*u/d with norm squared R^2 d^2
                # and first coordinate point[0]. The squared inequality
                # is equivalent to 2 sin(angle/2) < R-1.
                n=sq(u)
                return (n*(n-d*d)**2 > 4*d*d*(n-d*point[0])**2)
            assert smaller_than_h0(u)
            assert u[0]>d # g<psi
            # The same inequality for k uses its unsigned angle.
            point=(Q(dot(z,u),d),0)
            if not smaller_than_h0(point):
                cnt["cycle inequality"]+=1
                # g+k'=2*arg(u-v)-arg(z). The cosine is >1/2.
                assert 2*dot(mul(w,w),z)>sq(w)*d
            # Try actual preceding outer points on the same circle as u.
            for t in (5,7,9,12,16,23):
                back,db=ray(-t,4)
                p=mul(back,u)
                if p[1]>=0 or cross(p,z)<0:continue
                if cross(sub(sm(db,v),p),sub(u,v))<=0:continue
                cnt["supported"]+=1
                # The gap p to u is larger than pi-xi, with both ends
                # outer and |p-u| proved by algebra separately.
                # 2 cos(angle)+R-1 < 0.
                num=2*dot(p,u)-sq(u)*db
                assert num<0
                assert num**2*d*d>sq(u)**3*db**2
    assert min(cnt.values())>0 and len(cnt)==3
    print("exact reverse ties",dict(cnt))

# Independently apply the local constraints on the cyclic word of vertices,
# retaining only the index order and the locations of large gaps. No angular
# interval shuffle or balanced-digraph classification is built in.
def run_words(num,limit=5):
    # Only small cases. Gaps not known to be marked can even have zero B's.
    # A region is a list with 1 at outer and 0 at inner points.
    options=[]
    for r in range(1,(3 if num==2 else 2)+1):
        for inter in product(range(limit+1),repeat=r-1):
            region=[1]
            for b in inter:region+=[0]*b+[1]
            options.append(tuple(region))
    for regions in product(options,repeat=num):
        a=sum(map(sum,regions))
        for gap in product(range((8 if num==2 else 5)+1),repeat=num):
            n=sum(map(len,regions))+sum(gap)
            if n%2 or 2*a>n: continue
            X=[];gaps=[];sets=[]
            for R,t in zip(regions,gap):
                sets.append([len(X)+i for i,v in enumerate(R) if v])
                X.extend(R)
                gaps.append(list(range(len(X),len(X)+t)))
                X.extend([0]*t)
            if any(a and b for a,b in zip(X,X[n//2:])):continue
            if num==3 and any((p+n//2)%n not in gaps[(i+1)%num]
                         for i,S0 in enumerate(sets) for p in S0):continue
            yield X,gaps,sets

def assignments(X,gaps,sets):
    n=len(X); m=n//2; k=len(sets)
    edges=[]
    def run(C,t):
        if t<0:C=C[::-1]
        out=[C[0]]
        for p in C[1:]:
            if p!=out[-1]+t:break
            out.append(p)
        return out
    for i,C in enumerate(sets):
        for p in C:
            z=(p+m)%n
            poss=[]
            for t in (1,-1):
                j=(i+t)%k
                g=i if t==1 else j
                h=j if t==1 else (j-1)%k
                if not gaps[g]:continue
                v=gaps[g][-1 if t==1 else 0]
                if not (0<(t*(v-p))%n<m):continue
                start=run(sets[j],t)
                end=run(sets[j],-t)
                if z not in gaps[h] and not sets[j][0]<z<sets[j][-1]:continue
                for u in start:
                    if not ((t*(v-p))%n < (t*(u-p))%n < m):continue
                    poss.append((p,z,t,i,j,g,h,u,start[0],end[0],len(end)))
            if not poss:return
            edges.append(poss)
    for sol in product(*edges):
        if len(set((s[2],s[7]) for s in sol))!=len(sol):continue
        marks={(s[5],s[2]) for s in sol}
        if any((g,1) in marks and (g,-1) in marks and len(G)!=2
               for g,G in enumerate(gaps)):continue
        ok=True
        for p,z,t,i,j,g,h,u,left,right,endLen in sol:
            if z in gaps[h]:
                if (h,-t) in marks:
                    # Opposite mark leaves only its first B accessible.
                    if z!=(right+t)%n or endLen<2:
                        ok=False;break
                    # Its outer tie from the other end uses the first
                    # outer point if this region has just two.
                    if len(sets[j])==2 and u!=left:
                        ok=False;break
                if (h,t) in marks:
                    if z==gaps[h][-1 if t==1 else 0]:
                        ok=False;break
                    if k==3 and p!=sets[i][0 if t==1 else -1]:
                        ok=False;break
        if ok:yield sol

def words():
    tally=Counter()
    for k in (2,3):
        for X,G,S0 in run_words(k):
            tally["words",k]+=1
            for sol in assignments(X,G,S0):
                a=sum(X)
                if k==3:
                    # A genuine directed cycle, or the ten-point case.
                    dirs=[s[2] for s in sol]
                    if dirs.count(1)==3 or dirs.count(-1)==3:
                        assert a in (3,6)
                        label="cycle"
                    else:
                        assert a==4 and len(X)==10
                        label="middle pair"
                else:
                    if len(set(s[5] for s in sol))==1:
                        assert all(B[-1]-B[0]+1==len(B)==a//2 for B in S0)
                        label="one gap used"
                    else:
                        assert len(X)==10 and a==4
                        label="middle pair"
                tally[label,k,a]+=1
    print("bounded cyclic-word checks",dict(tally))

if __name__=="__main__":
    identities()
    local()
    words()
