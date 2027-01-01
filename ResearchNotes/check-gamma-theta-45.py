from itertools import combinations

V = set(range(45))
D = ({-1,1,-9,9,-4,8},{-1,1,-18,18,-5,19},{-1,1,-19,-8,4,5})
A = [{(i+d)%45 for d in D[i%3]} for i in range(45)]
P = [{(i-15)%45,(i+15)%45} for i in range(45)]
H = [a|p for a,p in zip(A,P)]
assert all(i not in A[i] and len(A[i]) == 6 and all(i in A[j] for j in A[i]) for i in V)
for i in V:
    layers = [{i}]
    for _ in range(4):
        layers.append(set.union(*(A[j] for j in layers[-1]))-set.union(*layers))
    assert set.union(*layers) == V and layers[4] == P[i]
    for j in V:
        assert len(A[i]&A[j]) == 6*(i==j)+(j in layers[1])+(j in layers[2])
        assert len(A[i]&P[j]) == (j in layers[3])
        assert len(P[i]&P[j]) == 2*(i==j)+(j in layers[4])
    for part in (A[i],P[i]):
        assert all(H[a]&H[b] == {i} for a,b in combinations(part,2))
assert all(H[a]&H[b] for a,b in combinations(V,2))
def dominates(t):
    return not set.intersection(*(H[i] for i in t))
trips = attacks = 0
for abc in combinations(V,3):
    t = set(abc)
    if dominates(t):
        trips += 1
        for x in V-t:
            attacks += 1
            assert any(dominates((t-{u})|{x}) for u in t-H[x])
assert attacks == 490140 and trips > 0
blocks = [{(7*j+9*k)%45 for j in range(9)} for k in range(5)]
assert set.union(*blocks) == V and all(len(s)==9 for s in blocks)
assert all(b not in H[a] for s in blocks for a,b in combinations(s,2))
print(f"{trips} dominating triples; {attacks} attacks; five cliques.")
