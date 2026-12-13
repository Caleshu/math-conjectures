"""Exact independent witness audit with Dyer paths and KL inversion.
Run with Python 3.10+ (assertions enabled). Uses one-based permutations.
"""
from itertools import combinations


def length(p):
    return sum(a>b for i,a in enumerate(p) for b in p[i+1:])

def switch(p,i,j):
    y=list(p)
    y[i],y[j]=y[j],y[i]
    return tuple(y)

def interval(x,w):
    # Sorted-prefix criterion, independent of the generator's packed ranks.
    n=len(x)
    lower=[sorted(x[:i+1]) for i in range(n)]
    upper=[sorted(w[:i+1]) for i in range(n)]
    def visit(p,remaining):
        i=len(p)
        if i==n:
            yield p
            return
        for a in remaining:
            y=p+(a,)
            if all(l<=z<=u for l,z,u in zip(lower[i],sorted(y),upper[i])):
                yield from visit(y,remaining-{a})
    return {y:length(y) for y in visit((),set(x))}

def plus(a,b):
    for j,v in enumerate(b):
        a[j]+=v

def dyer(x,w,chain=False,reverse=False):
    ranks=interval(x,w)
    assert x in ranks and w in ranks
    edges=list(combinations(range(len(x)),2))
    if reverse:edges.reverse()
    if chain:
        p=x
        path=[]
        groups=[{i} for i in range(len(x))]
        while p!=w:
            for i,j in edges:
                y=switch(p,i,j)
                if ranks.get(y)==ranks[p]+1:
                    p=y
                    path.append((i+1,j+1))
                    ai,aj=groups[i],groups[j]
                    for h in ai|aj:groups[h]=ai|aj
                    break
            else:raise AssertionError('no cover')
        print('saturated chain from x',path)
        print('positions reached from 1',sorted(i+1 for i in groups[0]))
        assert len(groups[0])==len(x) and len(path)==13
    messages={y:[] for y in ranks}
    number=0
    # A message records the weighted sum of the nonempty increasing paths
    # with a specified first label. Each path ends at z and carries P_{z,w}.
    for y in sorted(ranks,key=ranks.__getitem__,reverse=True):
        d=ranks[w]-ranks[y]
        signals=messages.pop(y)
        rhs=[0]*(d+1)
        for _,q in signals:plus(rhs,q)
        poly=[1] if d==0 else [-v for v in rhs[:(d+1)//2]]
        assert poly[0]==1 and all(v>=0 for v in poly)
        extended=poly+[0]*(d+1-len(poly))
        assert rhs==[a-b for a,b in zip(extended[::-1],extended)]
        if y==x:
            print('gap',d,'vertices',len(ranks),'Bruhat edges',number,'P',poly,flush=True)
            return poly
        # Append eligible tails in decreasing order of the first label.
        signals.sort()
        for lab in range(len(edges)-1,-1,-1):
            i,j=edges[lab]
            if y[i]<y[j]:continue
            p=switch(y,i,j)
            if p not in ranks:continue
            while signals and signals[-1][0]>lab:
                plus(extended,signals.pop()[1])
            jump=ranks[y]-ranks[p]
            assert jump>0 and jump%2
            # An edge of length jump contributes q^((jump-1)/2)(q-1).
            shift=(jump-1)//2
            term=[0]*(d+jump+1)
            for j,v in enumerate(extended):
                term[shift+j]-=v
                term[shift+j+1]+=v
            messages[p].append((lab,term))
            number+=1
    raise AssertionError('lower endpoint missing')

def cycles(x,w):
    left=set(x)
    out=[]
    while left:
        i=min(left)
        cycle=[]
        while i in left:
            left.remove(i)
            cycle.append(i)
            i=x.index(w[i-1])+1
        assert i==cycle[0]
        out.append(cycle)
    return out

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Please enable Python assertions")
    assert dyer((1,3,2,4),(3,4,1,2))==[1,1]
    assert dyer((1,5,4,3,2,9,8,7,6,10),(5,7,8,1,9,10,2,3,4,6))==[1,10,29,29,8]
    x=(1,4,3,2,9,8,7,6,5,12,11,10)
    w=(4,6,9,1,11,12,2,7,3,8,10,5)
    assert sorted(x)==sorted(w)==list(range(1,13))
    assert all(a!=b for a,b in zip(x,w))
    print('x',x,'w',w,'cycles',cycles(x,w))
    assert len(cycles(x,w))==3
    xs,ws=switch(x,2,3),switch(w,2,3)
    print('lengths',list(map(length,(x,w,xs,ws))))
    assert list(map(length,(x,w,xs,ws)))==[16,29,15,28]
    before=dyer(x,w,chain=True)
    after=dyer(xs,ws,reverse=True)
    middle=dyer(x,ws)
    print('drop',before[6]-after[6],'correction sum',middle[5]-before[6]+after[6])
    assert before[6]==4 and after[6]==0
    assert before==[1,10,38,71,70,32,4] and after==[1,9,30,48,38,12,0]
    assert middle==[1,8,23,32,22,6]
    for z in ((1,4,3,2,11,9,7,6,5,12,10,8),(1,4,3,2,9,12,7,6,5,8,11,10)):
        print('correction at',z)
        assert z[2]>z[3]
        low,high=dyer(x,z),dyer(z,ws)
        assert (length(z)-length(x))%2==1
        assert low[-1]==high[-1]==1
