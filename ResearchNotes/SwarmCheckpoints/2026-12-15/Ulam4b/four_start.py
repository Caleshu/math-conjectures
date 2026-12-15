"""Initial interval after inserting the fourth even. See four-delay.md."""
from four_base import inputs, word, packed

def shifted(row,u,carry,b):
    return row>>(b-u) if carry else row<<u & ((1<<b)-1)

def short(h,K,f,rows):
    b,d=inputs(h);T=d[-1]
    U=list(range(17))+list(range(b-16,b))
    full=(1<<b)-1
    bottom={z:rows[0,z] for z in range(128)} if K==1 else {z:rows[1,z] for z in range(-32,128)}
    top={z:rows[1,z] for z in range(-32,128)}
    anchored=sum(1<<u for u in U)
    choices=[]
    for A,B,j in ((top,bottom,0),(bottom,top,1)):
        for z,m in A.items():
            if j:m&=~anchored
            for u in U:
                for k in (0,1):
                    a=shifted(m,u,k,b)
                    if a:choices.append((B,z,u,k,a,j))
    for w in range(-2,130):
        once=twice=0
        need=full
        if K==1:
            if w==-2:need&=~((1<<(h//2))-1)
            if w==-1:need&=~1
        for B,z,u,k,m,j in choices:
            y=w-z-2*k
            if y not in B:continue
            if K==2 and (z<=y if not j else y<=z):continue
            if not ((B[y]>>u)&1):continue
            twice|=once&m;once|=m
            if twice&need==need:break
        assert twice&need==need,(h,K,w,(need&~twice).bit_length()-1)

def middle(h,f,rows):
    b,d=inputs(h);T=d[-1];bits=(1<<b)-1
    ulist=[b-j for j in range(1,16,2)]
    active=set()
    for y in range(2*b+2):
        for u in ulist:
            q=b*y+2*u
            if q+2*h<T and f[q]:
                assert all(f[q+a] for a in d[:3])
                active.add((y,u))
    masks=[]
    for z in range(128):
        for u in ulist:
            for k in (0,1):
                m=shifted(rows[1,z],u,k,b)
                if m:masks.append((z,u,k,m))
    for w in range(130,2*b+2):
        once=twice=0
        for z,u,k,m in masks:
            if (w-z-2*k,u) in active:
                twice|=once&m;once|=m
                if twice==bits:break
        assert twice==bits,(h,w,(bits^twice).bit_length()-1)

def verify(h):
    b,d=inputs(h);T=d[-1];f=word(h,T+130*b)
    rows={}
    for k in (0,1):
        for z in range(-32 if k else 0,128):
            i=k*T+b*z
            row=f[i:i+2*b+2:2]
            assert len(row)==b+1
            if h==1024:
                assert row[448:880]==row[512:944],(k,z)
            rows[k,z]=packed(row[:b])
    for K in (1,2):short(h,K,f,rows)
    middle(h,f,rows)
    print('All shifted-pair checks passed at h',h,flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    for h in (512,1024):verify(h)
