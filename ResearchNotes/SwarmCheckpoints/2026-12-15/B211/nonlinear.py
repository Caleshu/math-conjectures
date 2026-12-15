from math import gcd,lcm
from functools import lru_cache
P=[2,3,5,7,11,13]
def coeff(p,n=211):
    f=[]
    while n>=p:
        n//=p
        f.append(n%53)
    return f
def trim(f):
    while f and f[-1]%53==0:f.pop()
    return f
def qr(f,g):
    f=trim(f.copy());q=[0]*max(0,len(f)-len(g)+1)
    while len(f)>=len(g):
        i=len(f)-len(g)
        v=q[i]=f[-1]*pow(g[-1],-1,53)%53
        for j,w in enumerate(g):f[i+j]=(f[i+j]-w*v)%53
        trim(f)
    return trim(q),f
def G(f,g):
    while g:f,g=g,qr(f,g)[1]
    return f
@lru_cache(None)
def phi(n):
    f=[52]+[0]*(n-1)+[1]
    for t in range(1,n):
        if n%t==0:
            f,g=qr(f,phi(t));assert not g
    return f
def ords(p):
    k=len(coeff(p))
    return [n for n in range(2,2*k*k+1) if sum(gcd(i,n)==1 for i in range(n))<=k-1]
def mat(p,q):
    return [[(211//(p**i*q**j)+u*v)%53 for j,v in enumerate(coeff(q),1)] for i,u in enumerate(coeff(p),1)]
for p in P:
    print(p,ords(p),G(coeff(p),[52]+[0]*(lcm(*ords(p))-1)+[1]))
for p in P:
    for q in P:
        if p>=q:continue
        A=mat(p,q)
        for d in ords(p):
            for e in ords(q):
                n=lcm(d,e)
                for b in range(1,e):
                    if gcd(b,e)>1:continue
                    f=[0]*n
                    for i,row in enumerate(A):
                        for j,v in enumerate(row):
                            k=(i*(n//d)+j*b*(n//e))%n
                            f[k]=(f[k]+v)%53
                    h=G(phi(n),trim(f))
                    if len(h)>1:print('PAIR',p,q,d,e,b,h)
for p,q in ((2,3),(2,7),(3,7)):
    A=mat(p,q)
    for d in ords(p):
        h=phi(d)
        for v in zip(*A):h=G(h,trim(list(v)))
        if len(h)>1:print('DEFECT',p,q,d,h)
for q in range(17,212):
    if any(q%j==0 for j in range(2,int(q**.5)+1)):continue
    for p in P:
        if p*q>211:continue
        A=mat(p,q)
        for d in ords(p):
            h=G(phi(d),trim([t[0] for t in A]))
            if len(h)>1:print('BIG',p,q,d,h)
