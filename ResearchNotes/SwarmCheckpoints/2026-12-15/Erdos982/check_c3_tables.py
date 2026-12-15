"""Two C3 rank tables and exact linear obstructions, Python 3 standard library.
A table stores only the first t rows of 3t cyclic vertices. Entry zero is
the diagonal. Equal positive integers in one row require equal distances.
The two tables have 11 classes at each pin, below the 24-vertex threshold.
Neither table has a nondegenerate C3 realisation. These are controls for
the lifting method. No exhaustive claim is made.
"""
from fractions import Fraction as Q
from itertools import combinations
R1=[[0,1,2,3,4,5,6,7,8,9,10,9,11,6,10,10,8,7,6,5,4,3,2,1],
    [1,0,1,2,3,4,5,6,7,8,9,9,11,6,10,11,9,8,7,6,5,4,3,2],
    [2,1,0,1,2,3,4,5,6,7,8,9,10,6,10,11,10,9,8,7,5,4,4,3],
    [4,3,1,0,1,2,3,4,5,6,7,8,9,6,10,11,11,10,9,8,7,5,6,5],
    [4,3,2,1,0,1,2,3,4,5,6,7,8,6,9,10,11,10,9,8,8,5,7,6],
    [5,4,3,2,1,0,1,2,3,4,5,7,8,6,9,10,11,11,10,9,10,6,8,7],
    [6,5,4,3,2,1,0,1,2,3,4,6,7,5,8,9,10,11,10,9,11,6,8,7],
    [7,6,5,4,3,2,1,0,2,3,4,5,6,5,7,8,9,10,10,9,11,6,9,8]]
R2=[[0,1,2,3,4,5,6,7,8,8,10,11,5,9,7,10,8,7,6,5,4,3,2,1],
    [1,0,1,3,4,5,6,7,8,9,10,11,6,10,8,11,10,9,8,7,5,4,3,2],
    [2,1,0,1,2,3,4,5,6,7,8,10,6,9,7,11,10,8,8,7,4,5,4,3],
    [3,2,1,0,1,2,3,4,5,7,8,9,6,10,8,11,11,9,10,9,4,7,5,4],
    [4,3,2,1,0,1,2,3,4,5,6,7,5,9,7,10,11,8,10,9,5,7,6,6],
    [6,5,4,3,1,0,1,2,3,4,6,7,5,9,8,10,11,9,11,10,6,9,7,8],
    [6,5,4,3,2,1,0,1,2,3,4,5,4,7,6,9,10,8,11,10,5,9,6,7],
    [8,6,5,4,3,2,1,0,1,2,3,4,4,7,6,9,10,9,11,11,5,10,7,9]]

def coefficients(t,p,q):
    # Generators z_i = x_i + i sqrt(3) y_i.
    # Variables are squared norms, then pairwise dot products and
    # signed cross products divided by sqrt(3), in unordered-pair order.
    pairs=list(combinations(range(t),2))
    out=[0]*(t*t)
    j,r=divmod(q,t)
    out[p]+=1;out[r]+=1
    if p==r:
        out[p]+=[-2,1,1][j]
    else:
        i=pairs.index((min(p,r),max(p,r)))
        out[t+2*i]=[-2,1,1][j]
        out[t+2*i+1]=[0,3,-3][j]*(1 if p<r else -1)
    return out

def equations(R):
    t=len(R)
    result=[]
    for p,row in enumerate(R):
        if len(row)!=3*t or row[p]!=0 or row.count(0)!=1:
            raise ValueError("bad diagonal")
        for c in set(row)-{0}:
            cols=[i for i,z in enumerate(row) if z==c]
            for j in cols[1:]:
                a=coefficients(t,p,j);b=coefficients(t,p,cols[0])
                result.append([x-y for x,y in zip(a,b)])
    return result

def reduce_over_Q(rows):
    # Exact sparse Gaussian elimination. Works in ordinary rational numbers.
    piv={}
    for row in rows:
        v={k:Q(x) for k,x in enumerate(row) if x}
        for j in sorted(piv):
            if j in v:
                m=v[j]
                for k,x in piv[j].items():
                    w=v.get(k,0)-m*x
                    if w:v[k]=w
                    else:v.pop(k,None)
        if not v:continue
        j=min(v)
        piv[j]={k:x/v[j] for k,x in v.items()}
    for i in sorted(piv,reverse=True):
        for j in sorted(piv):
            if j<i and i in piv[j]:
                m=piv[j][i]
                for k,x in piv[i].items():
                    w=piv[j].get(k,0)-m*x
                    if w:piv[j][k]=w
                    else:piv[j].pop(k,None)
    return piv

def diagnose(R):
    t=len(R)
    mat=equations(R)
    piv=reduce_over_Q(mat)
    forced_zero={j for j,v in piv.items() if v=={j:Q(1)}}
    killed=[j for j in range(t) if j in forced_zero]
    orth=[]
    for i,(p,q) in enumerate(combinations(range(t),2)):
        if {t+2*i,t+2*i+1}<=forced_zero:orth.append((p,q))
    print("vertices",3*t,"maximum rank classes",max(len(set(row))-1 for row in R))
    print("equations",len(mat),"unknowns",t*t,"rank",len(piv),"nullity",t*t-len(piv))
    print("zero norms",killed,"zero dot and cross",orth)
    return len(piv),killed,orth

def control():
    # Independent literal complex arithmetic over Q(sqrt(-3)).
    def mult(z,w):
        a,b=z;c,d=w
        return a*c-3*b*d,a*d+b*c
    def norm(z):
        a,b=z;return a*a+3*b*b
    roots=[(1,0),(Q(-1,2),Q(1,2)),(Q(-1,2),Q(-1,2))]
    z=[(Q(i+1,i+3),Q(2*i-1,5+i)) for i in range(8)]
    W=[norm(a) for a in z]
    for a,b in combinations(z,2):
        W.extend(mult((a[0],-a[1]),b))
    for p in range(8):
        for q in range(24):
            j,r=divmod(q,8)
            w=mult(roots[j],z[r])
            actual=norm((z[p][0]-w[0],z[p][1]-w[1]))
            lifted=sum(a*b for a,b in zip(W,coefficients(8,p,q)))
            assert actual==lifted
    print("192 independent exact squared-distance formulas OK")

if __name__=="__main__":
    control()
    d,k,o=diagnose(R1)
    assert d==62 and (0,5) in o
    d,k,o=diagnose(R2)
    assert d==64 and len(k)==8
    print("First table forces generator 0 or 5 to the centre by the complex norm identity.")
    print("Second table forces all generators to the centre.")
