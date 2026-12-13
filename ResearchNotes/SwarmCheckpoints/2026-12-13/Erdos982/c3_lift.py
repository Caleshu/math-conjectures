import sympy as s
def labels(R):
    t=len(R)
    for i in range(t):
        assert len(R[i])==3*t and R[i][i]==0
        seen={}
        for j,col in enumerate(R[i]):
            if j==i:continue
            if col in seen:yield i,j,seen[col]
            else:seen[col]=j
def equations(R):
    t=len(R)
    def length(i,j):
        h,j=divmod(j,t)
        v={i*t+i:1}
        def add(i,j,u):
            k=i*t+j;v[k]=v.get(k,0)+u
        add(j,j,1)
        x,y=sorted((i,j))
        add(x,y,-2 if h==0 else 1)
        if i!=j and h:
            add(y,x,(3 if h==1 else -3)*(1 if i<j else -1))
        return v
    A=[]
    for i,j,k in labels(R):
        v=length(i,j);w=length(i,k)
        A.append([v.get(i,0)-w.get(i,0) for i in range(t*t)])
    return s.Matrix(A)
def lift(R,verbose=True):
    t=len(R)
    A=equations(R)
    from sympy.polys.matrices import DomainMatrix
    rr,piv=DomainMatrix.from_Matrix(A).to_field().rref()
    rr=rr.to_Matrix()
    B=[]
    for free in range(A.cols):
        if free in piv:continue
        v=s.zeros(A.cols,1);v[free]=1
        for i,p in enumerate(piv):v[p]=-rr[i,free]
        B.append(v)
    if verbose:print('equations',A.rows,'gramvars',A.cols,'kernel dimension',len(B))
    if not B or all(x[0]==0 for x in B):return 'zero scale'
    U=next(x for x in B if x[0])
    U=U/U[0]; B=[x-x[0]*U for x in B if x[0]==0 or any(x-x[0]*U)]
    z=s.symbols('z:'+str(len(B)))
    W=sum((x*y for x,y in zip(B,z)),start=U)
    X=W[:t];Y=[0]+[W[t*i] for i in range(1,t)]
    if verbose:print('x',X,'y',Y)
    pol=set()
    for i in range(1,t):
        for j in range(i,t):
            pol.add(s.expand(X[i]*X[j]+3*Y[i]*Y[j]-W[t*i+j]))
            if i<j:
                pol.add(s.expand(X[i]*Y[j]-Y[i]*X[j]-W[t*j+i]))
    pol.discard(0)
    if any(f.is_number for f in pol):return 'rank obstruction'
    if any(i==0 for i in Y[1:]):return 'collinear with origin'
    if not z:return 'constant lift', X,Y
    if len(z)>5:return 'more variables',len(z)
    G=s.groebner(list(pol),*z,order='grevlex')
    if 1 in G:return 'rank obstruction'
    return 'inspect',G,X,Y
