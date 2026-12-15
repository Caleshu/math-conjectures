from itertools import combinations, combinations_with_replacement

def inconsistent(residues, p):
    n = len(residues)
    pivots = {}
    for k in (p, p+1):
        for I in combinations(range(n), k):
            s = sum(residues[i] for i in I)
            if s % p:
                continue
            row = [0]*n + [(-s//p) % p]
            for i in I:
                row[i] = 1
            for j in range(n):
                a = row[j]
                if not a:
                    continue
                if j in pivots:
                    row = [(x-a*y) % p for x,y in zip(row,pivots[j])]
                else:
                    inv = pow(a,-1,p)
                    pivots[j] = [inv*x % p for x in row]
                    break
            else:
                if row[-1]:
                    return True
    return False

for p in (2,3,5,7):
    cnt = 0
    for r in combinations_with_replacement(range(1,p),2*p-1):
        assert inconsistent(r,p), (p,r)
        cnt += 1
    print(p,cnt)
