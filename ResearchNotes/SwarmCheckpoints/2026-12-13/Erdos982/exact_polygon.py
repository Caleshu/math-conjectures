"""Check a proposed strictly convex counterexample to Erdos problem 982.

Pure Python 3. All coordinates are rational polynomials in one real root.
Input is a JSON object with keys polynomial, interval, vertices. Lists of
polynomial coefficients start with the constant term. A coefficient is an
integer or rational string, never a floating-point number. The endpoints
of the isolating interval follow the same convention. Vertices must be in
counterclockwise order and each coordinate must be a coefficient list.
The polynomial need not be irreducible. A Sturm check isolates its chosen
root and gcd tests identify equality even in a reducible presentation.

python3 exact_polygon.py sample18.json
python3 exact_polygon.py --self-test
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
import json, sys

def rational(x):
    if type(x) not in (int,str,Q):
        raise ValueError("only integer or rational strings are admissible")
    return Q(x)

def trim(p):
    p=list(p)
    while p and not p[-1]:p.pop()
    return tuple(p)

def poly(x):
    if not isinstance(x,(list,tuple)):raise ValueError("polynomial coefficient list required")
    return trim(map(rational,x))

def add(f,g):
    return trim((f[i] if i<len(f) else 0)+(g[i] if i<len(g) else 0)
                for i in range(max(len(f),len(g))))

def scale(f,c):return trim(c*x for x in f)
def sub(f,g):return add(f,scale(g,-1))

def mul(f,g):
    if not f or not g:return ()
    out=[Q(0)]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        if a:
            for j,b in enumerate(g):
                if b:out[i+j]+=a*b
    return trim(out)

def divmod_poly(f,g):
    if not g:raise ZeroDivisionError
    quo=[Q(0)]*max(0,len(f)-len(g)+1)
    while len(f)>=len(g):
        k=len(f)-len(g)
        quo[k]=f[-1]/g[-1]
        f=sub(f,(Q(0),)*k+scale(g,quo[k]))
    return trim(quo),f

def rem(f,g):return divmod_poly(f,g)[1]
def derivative(f):return trim(i*x for i,x in enumerate(f) if i)

def gcd_poly(f,g):
    while g:f,g=g,rem(f,g)
    return scale(f,Q(1)/f[-1]) if f else ()

def evaluate(f,x):
    y=Q(0)
    for a in reversed(f):y=y*x+a
    return y

def sturm(f):
    if len(f)<2:return [f]
    out=[f,derivative(f)]
    while True:
        g=rem(out[-2],out[-1])
        if not g:break
        out.append(scale(g,-1))
    return out

def variations(chain,x):
    s=[1 if y>0 else -1 for y in (evaluate(f,x) for f in chain) if y]
    return sum(a!=b for a,b in zip(s,s[1:]))

def roots(f,a,b):
    if not evaluate(f,a) or not evaluate(f,b):
        raise ValueError("isolating endpoints cannot be roots")
    chain=sturm(f)
    return variations(chain,a)-variations(chain,b)

def interval_value(f,a,b):
    lo=hi=Q(0)
    for k in reversed(f):
        q=[lo*a,lo*b,hi*a,hi*b]
        lo,hi=min(q)+k,max(q)+k
    return lo,hi

class RealRoot:
    def __init__(self,f,I):
        f=poly(f)
        if len(f)<2:raise ValueError("nonconstant polynomial required")
        self.f=divmod_poly(f,gcd_poly(f,derivative(f)))[0]
        self.a,self.b=map(rational,I)
        if not self.a<self.b or roots(self.f,self.a,self.b)!=1:
            raise ValueError("interval must contain exactly one distinct real root")
        self.left=evaluate(self.f,self.a)>0

    @lru_cache(maxsize=20000)
    def sign(self,p):
        p=rem(p,self.f)
        if not p:return 0
        if self.a==self.b:
            v=evaluate(p,self.a)
            return (v>0)-(v<0)
        x,y=interval_value(p,self.a,self.b)
        if x>0 or y<0:return 1 if x>0 else -1
        g=gcd_poly(p,self.f)
        if len(g)>1 and roots(g,self.a,self.b):return 0
        while True:
            mid=(self.a+self.b)/2
            v=evaluate(self.f,mid)
            if v==0:
                self.a=self.b=mid
            elif (v>0)==self.left:self.a=mid
            else:self.b=mid
            lo,hi=interval_value(p,self.a,self.b)
            if lo>0:return 1
            if hi<0:return -1

    def product(self,p,q):return rem(mul(p,q),self.f)

def verify(data,all_triples=True):
    field=RealRoot(data["polynomial"],data["interval"])
    vertices=[(rem(poly(x),field.f),rem(poly(y),field.f)) for x,y in data["vertices"]]
    n=len(vertices)
    if n<3:raise ValueError("at least three vertices required")
    def difference(i,j):
        x,y=vertices[i];z,t=vertices[j]
        return sub(x,z),sub(y,t)
    times=field.product
    tests=0
    tri=(combinations(range(n),3) if all_triples else
         ((i,(i+1)%n,j) for i in range(n) for j in range(n) if j not in [i,(i+1)%n]))
    for i,j,k in tri:
        a,b=difference(j,i);c,d=difference(k,i)
        det=sub(times(a,d),times(b,c))
        tests+=1
        if field.sign(det)<=0:
            raise ValueError(f"failed strict counterclockwise orientation at {i},{j},{k}")
    lengths={}
    for i,j in combinations(range(n),2):
        a,b=difference(j,i)
        length=add(times(a,a),times(b,b))
        if field.sign(length)<=0:raise ValueError(f"coincident vertices {i},{j}")
        lengths[i,j]=lengths[j,i]=length
    counts=[];groups=[]
    for i in range(n):
        values=[];part=[]
        for j in range(n):
            if i==j:continue
            z=lengths[i,j]
            for h,v in enumerate(values):
                if z==v or field.sign(sub(z,v))==0:
                    part[h].append(j);break
            else:
                values.append(z);part.append([j])
        counts.append(len(values));groups.append(part)
    return dict(n=n,orientation_tests=tests,pairs=n*(n-1)//2,
                counts=counts,threshold=n//2,maximum=max(counts),
                counterexample=max(counts)<n//2,groups=groups)

def sample18():
    # t=2*cos(pi/18) satisfies t^6-6*t^4+9*t^2-3=0.
    # Radii alternate between 1 and t-1. All outer pins miss the threshold
    # by one, and the inner pins meet it. A negative control for false claims.
    f=poly([-3,0,9,0,-6,0,1])
    C=[poly([2]),poly([0,1])]
    for j in range(2,36):
        C.append(rem(sub(mul(C[1],C[-1]),C[-2]),f))
    verts=[]
    for j in range(18):
        r=poly([1] if j%2==0 else [-1,1])
        def cr(k):return [str(a) for a in rem(scale(mul(r,C[k%36]),Q(1,2)),f)] or ["0"]
        verts.append([cr(2*j),cr(9-2*j)])
    return dict(polynomial=[-3,0,9,0,-6,0,1],interval=["19/10","2"],vertices=verts)

def selftest():
    f=RealRoot([0,-1,0,1],["1/2",2])   # roots -1,0,1, here 1
    assert f.sign(poly([-1,1]))==0
    assert f.sign(poly([0,-1]))==-1
    f=RealRoot([4,0,-4,0,1],[1,2])   # (t^2-2)^2
    assert f.sign(poly([-2,0,1]))==0
    assert f.sign(poly(["-99/70",1]))<0
    assert f.sign(poly(["-239/169",1]))>0
    square=dict(polynomial=[0,1],interval=[-1,1],
                vertices=[[[x],[y]] for x,y in [(0,0),(1,0),(1,1),(0,1)]])
    assert verify(square)["counts"]==[2,2,2,2]
    def reject(data):
        try:verify(data)
        except ValueError:return
        raise AssertionError("invalid input accepted")
    reject(dict(square,vertices=square["vertices"][::-1]))
    reject(dict(square,polynomial=[-1,0,1],interval=[-2,2]))
    reject(dict(square,polynomial=[0.0,1]))
    reject(dict(square,vertices=square["vertices"][:3]+[[[2],[2]]]))
    result=verify(sample18())
    assert result["counts"]==[8,9]*9 and result["counterexample"] is False
    assert result["orientation_tests"]==816 and result["pairs"]==153
    print("exact roots, invalid inputs, square and near-miss octadecagon OK")

if __name__=="__main__":
    if len(sys.argv)==2 and sys.argv[1]=="--self-test":
        selftest()
    elif len(sys.argv)==2 and sys.argv[1]=="--sample18":
        print(json.dumps(sample18(),indent=2))
    elif len(sys.argv)==2:
        with open(sys.argv[1]) as fp:data=json.load(fp)
        print(json.dumps(verify(data),indent=2))
    else:
        raise SystemExit(__doc__)
