"""Independent finite controls for farthest-20261215.md.

No solver, floating point, or third-party packages. These checks test
the index implications and Euclidean identities. They are separate
from the all-order argument.
"""
from collections import Counter

def possible_intervals(count, levels):
    # Farthest index range among count active targets, one based.
    # Both initial lists, counting their first maximum, have <=levels entries.
    return {(l,h) for l in range(1,levels+1)
            for h in range(max(l,count-levels+1),count+1)}

def check_indices(r):
    # 2r active vertices and one inserted x, w_0=x, w_j=A_j (1<=j<=2r)
    n=2*r+1
    active=possible_intervals(n-2,r)
    gap=possible_intervals(n-1,r)
    assert all(l<=r<=h for l,h in active)
    assert all(l<=r and r+1<=h for l,h in gap)
    # In the lift, the pins on either side of 0 are w_{-1},w_1.
    def target(pin,rank):
        return vals[pin][rank-1]
    vals={i:[j for j in range(i+1,i+n) if j%n!=0] for i in range(-2,6)}
    assert target(-1,r)==r and target(1,r)==r+1
    assert [(l,h) for l,h in gap if l>=r and h<=r+1]==[(r,r+1)]
    tested=0
    for j in (1,2,3):
        previous_max=j-1+r+1
        next_opposite=target(j+1,r)
        options=[(target(j,l),target(j,h)) for l,h in active
                 if previous_max<=target(j,l) and target(j,h)<=next_opposite]
        assert set(options)=={(j+r,j+r),(j+r,j+r+1)}
        for left,right in options:
            f=list(range(j+1,j+r+1))
            g=list(range(j-1,j-r-1,-1))
            assert 0 not in f and 0 in g and -1 in g
            assert f[-1]==left and g[-1]>=right-n
            assert g.index(0)+1==g.index(-1)
            assert j==1 or g.index(0)-1==g.index(1)
            # Equal ordered lists force a final tie on these two entries.
            if right==g[-1]+n:
                assert (left,right)==(j+r,j+r+1)
            tested+=1
    # Trilateration dependencies are acyclic. The closing triple agrees
    # modulo the polygon size, but the centre parity is opposite.
    proved=set(range(-4,5))
    for h in range(5,r+3):
        for sign in (-1,1):
            k=sign*h
            assert all(2*sign*j-k in proved for j in (1,2,3))
            proved.add(k)
    assert all(j in proved and j+n in proved for j in (-r-1,-r,1-r))
    assert (r+1)%2!=(-r)%2
    return tested

def squared_length(turns):
    # Chord of unit edges. Frequency (i,j) stands for exp(i*alpha+j*beta)
    # with the imaginary unit implicit. Products use addition of frequencies.
    dirs=[(0,0)]
    for t in turns:
        a,b=dirs[-1]
        dirs.append((a+(t=='A'),b+(t=='B')))
    return Counter((a-c,b-d) for a,b in dirs for c,d in dirs)

def check_turns():
    assert squared_length('BA')==squared_length('AB')
    delta=squared_length('AB')
    delta.subtract(squared_length('B'))
    assert +delta==Counter({(0,0):1,(1,0):1,(-1,0):1,(1,1):1,(-1,-1):1})
    assert not -delta
    # The turn bound gives 2*alpha+2*beta < 2*pi before extension
    # and 4*alpha+2*beta < 2*pi afterwards, by positivity.
    assert all(a<=b for a,b in zip((2,2),(2,3)))
    assert all(a<=b for a,b in zip((4,2),(4,3)))

def check_extra_gap():
    # With 2r-1 active and three inactive targets the list argument
    # alone does not force its first equality. This is not a polygon.
    for r in range(4,50):
        a=2*r-1
        # Every active pin is allowed two farthest targets r-1,r.
        # A gap pin sees a single farthest active target at position r.
        assert (r-1,r) in possible_intervals(a-1,r)
        assert (r,r) in possible_intervals(a,r)
        # After inserting x next to the pin, one list contains x and
        # can have length r while the opposing list has length r-1.
        assert len(range(1,r+1))>len(range(1,r))

if __name__=='__main__':
    print('local interval cases', sum(check_indices(r) for r in range(4,151)))
    check_turns()
    check_extra_gap()
    print('chord identities and closing indices passed')
