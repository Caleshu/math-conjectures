"""Independent finite diagnostics for restart.md, run with assertions enabled."""
def word(h,end):
    b=h-1
    T=2*h*b-h-1
    f=bytearray(end+1)
    f[0]=1
    for i in range(1,end+1):
        f[i]=sum(f[i-d] for d in (2,h+1,2*h,T) if d<=i)==1
    return f

def check(h):
    b,M,C=h-1,h+1,2*h
    T=b*C-M
    L=T-4*b-2
    f=word(h,2*T)
    if h<=256:
        mask=sum(1<<i for i,v in enumerate(f[:T]) if v)
        pairs=0
        for i,v in enumerate(f[:T]):
            if v:
                pairs|=(mask >> (i+1)) << (2*i+1)
        gaps=0
        for k in range(h.bit_length()-2):
            P=1<<k
            for D in range(1,P):
                for e in range(D):
                    gaps|=1<<(4*((h//4+D)*b+P+e))
        assert ((1<<(T-b+1))-(1<<M)) & ~pairs == gaps
        for i in range((T-b)//2+1):
            if f[i]: assert not (gaps>>(2*i))&1
    x,y=T-3*b-2,T-M
    g=bytearray(2*T+b+1)
    g[x]=g[y]=1
    for i in range(T+1,T+b+L):
        g[i]=g[i-2]+g[i-M]+g[i-C]+g[i-T]==1
    assert g[T+1:T+b]==bytes(b-1)
    assert g[T+b:T+b+L]==f[:L]
    for s in range(b):
        if s==0: j=M,T
        elif s%4==1 or s==4: j=M,3*b+2
        elif s%4==3: j=M,T+3*b+2
        elif s%4==0: j=M,T+2*b
        elif s==2: j=3*b+2,T+M
        else: j=T,T+M
        assert all(f[s+r] for r in j)
    assert f[T+4*b+2]
    for u in range(1,M,2):
        j=(M,T+2*b) if u%4==1 else (T,T+M)
        assert all(f[b+u+r] for r in j)
    print('h', h, 'passed')

if __name__=='__main__':
    assert __debug__
    for m in range(5,10):
        check(1<<m)
