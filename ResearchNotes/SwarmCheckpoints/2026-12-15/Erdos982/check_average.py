"""Finite controls for average-20261215.md and average-grid-20261215.md.

This file has no numerical dependencies. It checks the limiting inequalities
on rational grids and the equality models via explicit algebraic coordinates.
No finite test implies the asymptotic incidence lemmas.
"""
from exact_polygon import Q,poly,add,sub,scale,mul,rem,verify,roots


def check_counts(a):
    tests=boundary=0
    for l in range(1,a):
        for r in range(1,min(l,a-l)+1):
            for v in range(r,a-l+1):
                U=v*(a-v)
                d=l*r
                assert U>=r*(a-r) and U*(l+r)>=a*d
                for b in range(1,2*a+1):
                    target=min(a*b,b*b)  # Twice gamma, in unscaled units.
                    denom=a*b+a*a-2*U+4*d
                    ca=2*(a*b)**2-target*denom
                    for c in range(b+1):
                        lin=2*a*b-a*a+2*U-2*min(c*r,(b-c)*l)-target
                        assert ca>=0 or lin>=0
                        if b!=a and ca<=0 and lin<=0:
                            assert l+r==a and v==r
                            assert (a-b)*a==2*d
                            assert ca==0 and lin==0
                            if l==r:
                                assert 2*b==a and 2*d-l*(b-c)>0
                            else:assert (l-r)**2>0
                            boundary+=1
                        tests+=1
    return tests,boundary


def cheb(x,k,f=None):
    a=poly([1])
    if not k:return a
    b=x
    for _ in range(2,k+1):
        a,b=b,sub(scale(mul(x,b),2),a)
        if f:b=rem(b,f)
    return b


def alternating(d):
    x=poly([0,1])
    one=poly([1])
    if d%2:
        # x=cos(pi/(2d)), s=2x-1, T_d(x)=0.
        f=cheb(x,d)
        s=sub(scale(x,2),one)
        c=cheb(x,2,f)
        y=cheb(x,d-2,f)
    else:
        # x=s, cos(pi/d)=(3s^2-1)/(2s).
        # Homogenise T_(d/2) by the denominator.
        y0=poly([-1,0,3])
        den=scale(x,2)
        a,b=one,y0
        for _ in range(2,d//2+1):
            a,b=b,sub(scale(mul(y0,b),2),mul(mul(den,den),a))
        f=b
        inv=scale(f[1:],-1/f[0])
        assert rem(mul(x,inv),f)==one
        s=x
        c=rem(scale(mul(y0,inv),Q(1,2)),f)
        y=cheb(c,d//2-1,f)
    # Isolate the largest positive root below 1 without a floating estimate.
    k=2
    while True:
        lo=1-Q(1,k)
        if roots(f,lo,Q(1))==1:break
        k+=1
        assert k<200
    assert rem(add(mul(c,c),mul(y,y)),f)==one
    a,b=one,()
    V=[]
    for j in range(2*d):
        r=one if j%2==0 else s
        V.append([rem(mul(a,r),f),rem(mul(b,r),f)])
        a,b=rem(sub(mul(a,c),mul(b,y)),f),rem(add(mul(a,y),mul(b,c)),f)
    assert a==one and not b
    return dict(polynomial=f, interval=[lo,1],vertices=V)


if __name__=='__main__':
    for a in [6,12,18,24]:
        print('thin-limit integer scale, tests and equality cases',
              a,*check_counts(a),flush=True)
    for d in range(5,11):
        R=verify(alternating(d))
        assert not R['counterexample']
        assert R['counts']==[d-int((j+d)%2==1) for j in range(2*d)]
        assert sum(R['counts'])==d*(2*d-1)
        print('order, orientations, counts and exact sum',2*d,
              R['orientation_tests'],R['counts'],sum(R['counts']),flush=True)
