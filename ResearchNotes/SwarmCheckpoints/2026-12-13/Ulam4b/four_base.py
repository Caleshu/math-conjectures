"""Four delays. A phase-independent test used below the symbolic threshold."""
def inputs(h):
    b=h-1
    return b,(2,b+2,2*h,2*b*b+b-2)

def word(h,n):
    b,(a,m,c,t)=inputs(h)
    f=bytearray(n)
    f[0]=1
    # Compute with zero extension, including at negative subscripts.
    # Here n exceeds t, so the negative-index suffix is uncomputed.
    assert n>t
    for i in range(1,n):
        f[i]=(f[i-a]+f[i-m]+f[i-c]+f[i-t]==1)
    return f

def packed(f):
    return int(f[::-1].translate(bytes.maketrans(b'\0\1',b'01')),2)

def blocks(s,d,L):
    t=d[-1]
    targets=(1<<(L-t))-1
    # Stop as soon as [4t,5t) has been forced.
    goal=((1<<t)-1)<<(4*t)
    steps=0
    while s&goal!=goal:
        full=near=targets
        for a in (0,)+d:
            r=s>>a
            near=full|(near&r)
            full&=r
        prev=s
        for a in (0,)+d:s|=near<<a
        assert s!=prev
        steps+=1
    return steps

def direct(f,b,t):
    # Two distinct unordered pairs at every sum t-b < n < len(f)
    allones=(1<<len(f))-1
    need=allones ^ ((1<<(t-b+1))-1)
    s=packed(f); once=0
    for p,v in enumerate(f):
        if v:
            pairs=((s>>(p+1))<<(2*p+1))&allones
            need&=~(once&pairs)
            if not need:return p
            once|=pairs
    raise AssertionError((b,(need&-need).bit_length()-1))

def finite(h):
    b,d=inputs(h);T=d[-1]
    L=(13 if b==7 else 12)*T
    f=word(h,4*L)
    steps=[blocks(packed(f[i:i+L]),d,L) for i in (0,L)]
    p=direct(f,b,T)
    print('h',h,'length',L,'rounds',steps,'last small summand',p,flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    for h in (8,16,32,64,128,256):finite(h)
