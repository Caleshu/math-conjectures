"""All-length binary verification for the three-delay prefix with b+1 a power of two."""
from functools import lru_cache

# Read columns from the low end, t has m bits, z has m+1.
# zero t is handled at the high digit, t=b is forbidden.
A = ('first',)
@lru_cache(None)
def bit(a,t,z):
    if a is None: return None
    if a==A: return ('second',t,z)
    if a[0]=='second':
        _,e,u=a
        v=u+2*z
        return (e,v,t,1 if v==3 else 0,-1,not (e or t),bool(e and t),not v)
    e,v,p,c,l,zero,ones,empty=a
    j=(c+z)%2
    # p is the aligned digit of s=floor(t/2)
    if l!=-2:
        if p: l=j
        elif j: l=-2
    zero=zero and not t
    if not zero and (l==-2 or (not e and v in (1,2))): return None
    return (e,v,t,(c+z)//2,l,zero,ones and t,empty and not z)

def accept(a,high):
    if a is None: return False
    if a[5]:
        return a[1]!=1 if not high or a[7] else a[1]!=0
    if a[6]: return False
    a=bit(a,0,high)
    if a is None:return False
    e,v,_,c,l,_,_,_=a
    if c:return False
    if v==3:return l==1
    if not e or v==2:return l==0
    return l!=-2

@lru_cache(None)
def move(state,w,r):
    k,cz,ct,x,y=state
    out=[]
    for z in (0,1):
        zz=(w-cz-z)&1
        for t in (0,1):
            tt=(r-ct-t)&1
            a=bit(x,t,z)
            b=bit(y,tt,zz)
            if a is not None and b is not None:
                if a>b:a,b=b,a
                out.append((k,(cz+z+zz)//2,(ct+t+tt)//2,a,b))
    return tuple(out)

@lru_cache(None)
def count(state,w):
    k,cz,ct,x,y=state
    if ct!=k:return 0
    return sum(accept(x,z) and accept(y,w-cz-z) for z in (0,1) if 0<=w-cz-z<=1)

def step(V,w,r):
    U={}
    for node,n in V:
        for child in move(node,w,r):
            U[child]=min(4,n+U.get(child,0))
    return tuple(sorted(U.items()))

def total(V,w):
    return min(4,sum(n*count(node,w) for node,n in V))

V0=(((0,0,0,A,A),1),((1,2,1,A,A),1))

def sample(m,w,r):
    v=V0
    for i in range(m):v=step(v,(w>>i)&1,(r>>i)&1)
    return total(v,w>>m)


def verify():
    """Reach a fixed point over all lower-digit words. The extra digit of w is tested at every length m >= 3."""
    # compress sparse vectors to bytes. Each node has a short index.
    from array import array
    states=[]
    index={}
    def intern(node):
        if node not in index:
            index[node]=len(states)
            states.append(node)
        return index[node]
    def pack(items):
        return array("H",sorted(4*i+n-1 for i,n in items)).tobytes()
    @lru_cache(None)
    def edges(i,w,r):
        return tuple(intern(j) for j in move(states[i],w,r))
    def advance(blob,w,r):
        v={}
        for code in memoryview(blob).cast('H'):
            for j in edges(code//4,w,r):
                v[j]=min(4,v.get(j,0)+1+code%4)
        return pack(v.items())
    def value(blob,high):
        return min(4,sum((1+x%4)*count(states[x//4],high) for x in memoryview(blob).cast('H')))
    init=(pack((intern(node),n) for node,n in V0),1,0,0,0,0)
    new={init}
    seen=set()
    depth=0
    while new:
        seen.update(new)
        nxt=set()
        for blob,place,wlo,wneg,rlo,rneg in new:
            for a in (0,1):
                for b in (0,1):
                    u=advance(blob,a,b)
                    w=min(3,wlo+place*a)
                    wn=min(4,wneg+place*(1-a))
                    r=min(3,rlo+place*b)
                    rn=min(2,rneg+place*(1-b))
                    if place==4 and rn>0:
                        if w==3 or (w==2 and r==3) or (w==1 and b and rlo>=2):
                            assert value(u,0) not in (2,3)
                        if wn>=3 or (wn==2 and not b and rneg>0):
                            assert (value(u,1) in (2,3)) == (wn==3 and rn==1)
                    nxt.add((u,min(4,place*2),w,wn,r,rn))
        new=nxt-seen
        depth+=1
        print("depth",depth,"new",len(new),"states",len(seen),"nodes",len(states),flush=True)
    print("Verified exceptional prefix for every m >= 3.")
if __name__=='__main__':
    assert __debug__
    verify()
