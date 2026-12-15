# Additive central symmetry check on the non-singletons of the log phase.
P=[x for x in range(2,106) if all(x%d for d in range(2,x))]
R={}
for n in range(1,212):
    v=[]; t=n
    for p in P:
        k=0
        while t%p==0:k+=1;t//=p
        v.append(k)
    if t==1:R[n]=v
assert len(R)==191
def matrix(K):
    T={}
    for n,a in R.items():
        m=K*pow(n,-1,211)%211
        if m not in R or m<n:continue
        row=[(x+y)%53 for x,y in zip(a,R[m])]+[52]
        for i,t in enumerate(row):
            if not t:continue
            if i not in T:
                T[i]=[r*pow(t,-1,53)%53 for r in row]
                break
            for j in range(i,len(row)):row[j]=(row[j]-t*T[i][j])%53
    return T
from collections import Counter
def proj(T):
    y=[]
    for i in range(28):
        if i in T:continue
        v=[0]*28;v[i]=1
        for j in sorted(T,reverse=True):v[j]=(-sum(x*z for x,z in zip(T[j],v)))%53
        y.append(v)
    return sum(any(w[i] for w in y)<<i for i in range(28))
A=[matrix(i*i%211) for i in range(1,106)]
print(Counter(map(len,A)))
print(Counter(proj(T)&63 for T in A))
for i,T in enumerate(A,1):
    if proj(T)&1:print("possible",i,i*i%211,proj(T))
assert all(not(proj(T)&1) for T in A)
assert pow(2,26,53)==52 and pow(2,4,53)!=1
