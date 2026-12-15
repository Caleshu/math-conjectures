"""Independent arithmetic checks of selected steps of power-stability-20261215.md.
No test here establishes the algebraic incidence or geometric rigidity theorems.
All operations use integers or Fraction. Run python3 -B check_power_stability.py.
"""
from math import comb
from fractions import Fraction as Q


def log_checks():
    # Exponents are base 2. A sum of m terms of exponents b_i is bounded
    # above by 2**(max(b_i) + ceil(log_2(m))).
    def bound_sum(*terms):
        return max(terms) + (len(terms)-1).bit_length()
    n, l, theta = 10**40, 300, -6000
    sig, eps = theta-8, theta-9
    d0 = l*10**17
    d1 = 2*d0*10**8
    d2 = 2*d1*10**8
    assert d2 == l*4*10**33 and n >= d2*1000
    d = 1+2*d2
    assert 4+2*d < n+sig   # omissions
    # Two summands, constant 10^5 < 2^17. Normalize by n^2 and multiply exponents by 7.
    assert 7*18+max(45*d-2*n,95*d-5*n) < 7*sig

    v, m = l, 83526
    k,h = 400*v,800*v
    assert bound_sum(2-k, 4+h-eps-n, 8-eps-k) < sig-3
    assert 3+k+m.bit_length()-h < sig-4
    alpha = sig-4-(2*m+2)*h
    assert alpha > -140000000*v
    u = 1+9+comb(10,2)+3*m
    assert u == 55+3*m < 251000
    assert m-17**4 == 5
    beta = -10**14*v
    assert (-140000000*v-2)*(u+2)-2-5*(4*m) > beta
    assert 1+5*2*m <= 3000*v
    assert 1+3000*v < d0 and beta > -d0
    c = beta-3
    assert n >= 75-53*c and -281+198*c > -d0
    print("First estimate. Feature bound",u,"and exponent margin",alpha+140000000*v)
    for v, cutoff in [(2*d0,d1),(2*d1,d2)]:
        assert n >= 1000*v and cutoff == v*10**8
        k,h,d=400*v,800*v,1+v
        assert bound_sum(3+2*d-n,2+3*d-n,8+6*d-h) < sig-1
        alpha=sig-2-2*h-8*(h+d)
        assert alpha > -10000*v and comb(12,4) == 495
        beta=-10**7*v
        assert (-10000*v-2)*497-2-16*(2+v) > beta
        assert 1+8*(2+v) < 9*v
        assert 3+9*v < cutoff and beta-(1+d)>-cutoff
    print("Second estimate, projection, omission, and three-curve exponent checks passed.")
    ell=Q(1,2**15)
    lam=ell**20
    assert lam==Q(1,2**300)
    theta=lam**20
    sig,eps=theta/256,theta/512
    assert Q(1,2*(1-2*eps))-Q(1,2)+2*sig < theta
    assert (1-lam-sig)*(Q(1,2)-2*sig) > Q(45,100)
    assert Q(45,100)**2 > 3*(lam+3*theta)
    assert 2*theta+9*sig < 4*theta
    assert lam-4*theta/lam > lam/2
    assert (1-8*lam**14)*(1-8*lam**14-Q(3,100))>Q(4,5)
    assert Q(3,10)*lam**2>2*theta+sig
    assert (2*lam)**2>2*lam*(lam+5*sig)+2*sig
    assert 4*lam+6*sig < 5*lam
    for x in [ell,lam]:
        assert 2*(30/x+2)*x**4<64*x**3
        assert 2*Q(22,7)*(64*x**3+4*x**5)<500*x**3
        assert (1-10**6*x**6)*x/200/3-2000*x**3>x/1000
    assert 4*lam/100/3/(1-64*lam**3)+4*lam**6 < Q(3,100)*lam
    assert 3*(ell**6+100*ell**2*(Q(1,2)+4*ell**2)/3)<Q(1,2)-6*ell**2
    assert 7*ell**2 < Q(1,10**6)*(1-7*ell**2)
    assert 337/(Q(1,2)-Q(1,10**6)) < 675
    print("Stability and final integer constants passed.")


def midpoint_checks():
    # q odd prime. Use zeta = exp(2*pi*i/q), basis 1,...,zeta**(q-2).
    # exp(pi*i/q) = -zeta**((q+1)/2). Vertices with arguments (2j+1)*pi/q
    # are -zeta**(j+(q+1)/2), so -zeta**j suffices after reindexing.
    # A distance squared is represented by coefficients modulo Phi_q.
    # Compare 1+1/q^2 and 1, and also a displacement u+zeta/q^4
    # breaking the axis. The checks concern distance, not orientation.
    def d2(x,y):
        diff = x.copy()
        for k,t in y.items():
            diff[k]=diff.get(k,0)-t
        coeff=[0]*q
        for k,t in diff.items():
            for j,s in diff.items():
                coeff[(k-j)%q]+=t*s
        return tuple(a-coeff[-1] for a in coeff[:-1])
    def rows(points):
        return [len({d2(x,y) for y in points if x!=y}) for x in points]
    checks=0
    for q in (5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
        assert all(q%k for k in range(2,q))
        # Multiply coordinates by q^4.
        verts=[{j:-q**4} for j in range(q)]
        assert set(rows(verts))=={q//2}
        assert set(rows(verts[1:]))=={q//2}
        for u in (q**4,q**4+q**2):
            a=rows(verts+[{0:u}])
            assert a[-1]==max(a)==(q+1)//2
            b=rows(verts+[{0:u,1:1}])
            assert b[-1]==q
            checks+=2
        checks+=2
    print("Exact cyclotomic row checks:",checks)


if __name__=="__main__":
    log_checks()
    midpoint_checks()
