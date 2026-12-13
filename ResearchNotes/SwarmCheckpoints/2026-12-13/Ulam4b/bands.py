"""Finite tables for the q >= 3 proof. No external packages."""
from functools import lru_cache

def base(z,t):
    # three-delay formula through z=2h+1 for q>=3
    if t==0:return int(z%4!=1)
    if t==1:return int(z<=1)
    s=t//2
    j,v=divmod(z,4)
    k=j+(v==3)
    return int((2*j<s and not j&~s and v<=2*(t%2)) or
               (2*k>s and not k&~s and (v==3 or (t%2 and v<=1))))

def table(h,q):
    b=h*q-1
    F={z:bytes(base(z,t) for t in range(b+1)) for z in range(2*h-4,2*h+2)}
    for z in range(2*h+2,2*h+14):
        v=bytearray([F[z-2][b]])
        for t in range(b):
            v.append(v[-1]+F[z-1][t]+F[z-2][t]==1)
        F[z]=bytes(v)
    # These equalities permit insertion of horizontal blocks of 16 or
    # insertion of two vertical blocks, as explained in the proof.
    if h==64:
        for row in F.values():
            for start in range(0,h*q,h):
                assert row[start+24:start+46]==row[start+40:start+62]
    if q==33:
        for row in F.values():
            assert row[10*h:31*h]==row[12*h:33*h]
    return F

def anchors(h,q,F):
    d=h*q
    b=d-1
    allbits=(1<<b)-1
    rows={z:sum(x<<t for t,x in enumerate(row[:b])) for z,row in F.items()}
    times={u for a in (0,h,2*h,3*h,4*h,d-3*h,d-2*h,d-h,d) for u in range(a-7,a+8) if 0<=u<b}
    def cover(ws,Z,U,lower,upper):
        # One bit per sum time r. Every (z,u) below is a different candidate.
        masks={}
        for z in Z:
            for u in U:
                masks[z,u,0]=(rows[z]<<u)&allbits
                masks[z,u,1]=rows[z]>>(b-u)
        for w in ws:
            one=two=0
            for (z,u,k),m in masks.items():
                y=w-z-2*k
                if not (lower<=y<=upper and y<z):continue
                if not (F[y][u] if y in F else base(y,u)):continue
                two|=one&m
                one|=m
                if two==allbits:break
            if two!=allbits:raise AssertionError(('anchor',h,q,w,((two^allbits)&(two+1)).bit_length()-1))
    Z=range(2*h-4,2*h+14)
    cover(range(2*h+1,2*h+10),Z,times,0,13)
    cover(range(2*h+10,4*h+1),range(2*h+2,2*h+9),[0,h-1,2*h-1],0,2*h-1)
    cover(range(4*h+1,4*h+21+(b==11)),Z,times,2*h-4,2*h+13)

def moving(h,q,F):
    b=h*q-1
    def hit(t,z):
        if t>=b:t,z=t-b,z+2
        return F[z][t] if z in F else base(z,t)
    for r in range(2*h,b):
        for z0 in (0,1):
            for e in (0,1):
                cnt=0
                for j in (0,1,h-1,h,h+1,h+2,h+3):
                    for a in range(3 if j%2==e and j<=h+2 else 1):
                        z=z0+2*j+a
                        cnt+=hit(r+j,z)
                if cnt<2:raise AssertionError(('front',h,q,r,z0,e))

back=[sum((((v>>j)&7).bit_count()==1)<<j for j in range(8)) for v in range(1024)]
@lru_cache(None)
def strip(masks):
    # State is a pair (ten-bit word, flag that a forbidden bit was seen).
    # Each dictionary value is the least overlap cost, retaining costs <= 1.
    h=len(masks)//2
    states={v:0 for v in range(1024)}
    for t in range(2*h-1,-1,-1):
        sets={}
        for v,n in states.items():
            cost=n+(v&masks[t]).bit_count()
            if cost>1:continue
            flag=1024 if v>=1024 or (t and v&3) else 0
            for j in range(4):
                u=flag+back[v&1023]+(j<<8)
                if cost<sets.get(u,2):sets[u]=cost
        states=sets
        if h==64:
            if t%h==48:snapshot=states
            if t%h==32:assert states==snapshot
    assert all(v<1024 for v in states)

def verify():
    for h in (4,8,16,32,64):
        for q in range(3,34,2):
            F=table(h,q)
            masks=tuple(sum(F[2*h-1+j][t]<<j for j in range(10)) for t in range(2*h))
            strip(masks)
            moving(h,q,F)
            anchors(h,q,F)
        print('representative h',h,'passed',flush=True)
    print('All parameter representatives passed. Distinct strip words',strip.cache_info().misses)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    verify()
