"""Independent coefficient extraction for the two-D extension lemma."""
from functools import lru_cache

def table(exponents):
    @lru_cache(None)
    def rows(i, mask):
        if i == 8:
            return {(0, 0): 1}
        alpha = int(i < 2 or i >= 4)
        beta = int(i >= 2)
        out = {}
        for a in range(alpha+1):
            for b in range(beta+1):
                j = exponents[i]-alpha-beta+a+b
                if not 0 <= j < 8 or mask & (1 << j):
                    continue
                sign = (-1)**(a+b+(mask >> (j+1)).bit_count())
                for (u,v), weight in rows(i+1,mask | (1 << j)).items():
                    key = (u+a,v+b)
                    out[key] = out.get(key,0)+sign*weight
        return out
    return rows(0,0)

def coefficient(case, s0, a, s1, b, s2):
    d = [s0,*a,s1,*b,s2]
    cross = [(u,v) for u in (3,4) for v in (10,11)]
    if case >= 1:
        cross.append((0,18))
    if case == 2:
        cross += [(18,u) for u in (1,2)] + [(0,v) for v in (12,13)]
    assert sum(d) == 80+len(cross)
    def terms(k):
        if k == len(cross):
            p,q = table(tuple(d[1:9])),table(tuple(d[10:18]))
            return sum(w*q.get((d[9]-v,d[18]),0)
                       for (u,v),w in p.items() if u==d[0])
        i,j = cross[k]
        result = 0
        if d[i] > 0:
            d[i]-=1
            result+=terms(k+1)
            d[i]+=1
        if d[j] > 0:
            d[j]-=1
            result-=terms(k+1)
            d[j]+=1
        return result
    return terms(0)

assert coefficient(0,1,(4,5,6,7,2,3,4,7),7,(6,7,4,5,1,3,4,7),1)==-2
assert coefficient(1,2,(4,5,6,7,2,3,4,7),7,(6,7,4,5,0,3,4,7),2)==3
assert coefficient(2,4,(5,6,6,7,2,3,4,7),7,(6,7,4,6,0,1,3,7),4)==2
assert table((4,5,3,5,2,3,6,7))[(2,3)]==-1
assert table((5,6,3,6,2,3,4,7))[(2,2)]==-1
print("Five exact coefficients verified.")
