# MathResearchLab experiment a6883b19-5002-4d69-92bd-4bd015c48703
# Parity of a quadratic representation count and first curvature failure of the numerator
# sha256(code) = dc6e21eb3e60b8edca72579a38b275df8872428c86381b5cb121df86cc9ce655
# parameters: {"m_max": 100000, "coefficient_max": 1001, "last_center": 256}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import isqrt
import numpy as np
params = json.load(open(os.environ['MRL_PARAMS']))
L, C, H = params['m_max'], params['coefficient_max'], params['last_center']
assert 100000 == L and 5 <= C <= 1001 and 108 <= H <= 400

def product(a,b,size,mod):
    # Kronecker substitution in base 2^32. Inputs are reduced before packing, so carries between polynomial coefficients are impossible.
    count = min(size,len(a)+len(b)-1)
    assert min(len(a),len(b))*(mod-1)**2 < 2**32
    a = np.asarray(a,dtype='<u4') % mod
    b = np.asarray(b,dtype='<u4') % mod
    x = int.from_bytes(a.astype('<u4',copy=False).tobytes(),'little')
    y = int.from_bytes(b.astype('<u4',copy=False).tobytes(),'little')
    bits = count*32
    packed = ((x*y) & ((1<<bits)-1)).to_bytes(4*count,'little')
    out = np.zeros(size,dtype=np.int64)
    out[:count] = np.frombuffer(packed,dtype='<u4') % mod
    return out

def reciprocal(a,mod):
    assert a[0]%mod == 1
    b = np.array([1],dtype=np.int64)
    while len(b)<len(a):
        size = min(2*len(b),len(a))
        corr = -product(a[:size],b,size,mod)
        corr[0] += 2
        b = product(b,corr%mod,size,mod)
    return b

def pentagonal(limit):
    vals = [0]
    k = 1
    while k*(3*k-1)//2 <= limit:
        vals.append(k*(3*k-1)//2)
        other = k*(3*k+1)//2
        if other<=limit:
            vals.append(other)
        k += 1
    return vals

def divisor_sums(size):
    s3,s5 = [0]*(size+1),[0]*(size+1)
    for d in range(1,size+1):
        for k in range(d,size+1,d):
            s3[k] += d**3
            s5[k] += d**5
    return s3,s5

# Jacobi's triangular-number series for f^3 gives f^6 by one square. Invert it mod 4 independently of the proposed theta criterion.
jac = np.zeros(L+1,dtype=np.int64)
for k in range(isqrt(2*L)+1):
    t = k*(k+1)//2
    if t<=L:
        jac[t] = ((-1)**k*(2*k+1))%4
den = product(jac,jac,L+1,4)
p6 = reciprocal(den,4)
unit = product(den,p6,L+1,4)
assert unit[0]==1 and np.count_nonzero(unit)==1
assert list(p6[:4]) == [1,6%4,27%4,98%4]

# Direct Euler-factor expansion for f^(-8) mod 3 at the small required precision.
M8 = (C+1)//3
p8 = [1]+[0]*M8
for d in range(1,M8+1):
    for _ in range(8):
        for m in range(d,M8+1):
            p8[m] = (p8[m]+p8[m-d])%3
assert p8[:3] == [1,8%3,44%3]

# Independent exact j coefficients, needed to compare the two new residue predictions. b[s] is c(s-1).
s3,s5 = divisor_sums(max(C+1,H+1))
b = [1]
for s in range(1,C+2):
    total = sum((504*s5[k]-240*(s-k-1)*s3[k])*b[s-k] for k in range(1,s+1))
    q,r = divmod(total,s)
    assert r==0
    b.append(q)
assert b[:5]==[1,744,196884,21493760,864299970]
fail4 = [m for m in range((C+1)//4+1) if b[4*m]%4 != p6[m]]
fail3 = [m for m in range(M8+1) if b[3*m]%3 != p8[m]]

U = (L-1)//2
parity = bytearray(U+1)
A = pentagonal(U)
for v in pentagonal(U//8):
    shift = 8*v
    for a in A:
        if shift+a>U:
            break
        parity[shift+a] ^= 1
odd_list = [m for m in range(1,L+1,2) if p6[m]==2]
theta_mismatches = [2*u+1 for u in range(U+1) if p6[2*u+1] != 2*parity[u]]
family = []
power = 1
while (3*power+1)//4 <= L:
    m = (3*power+1)//4
    family.append({'m':m,'n':4*m-1,'p6_mod4':int(p6[m]),'j_mod4_if_in_table':b[4*m]%4 if 4*m <= C+1 else None})
    power *= 25

# Compute the numerator coefficients over Z with no modular reduction.
def exact_product(a,b,size):
    return [sum(a[i]*b[s-i] for i in range(s+1)) for s in range(size)]
size = H+2
e4 = [1]+[240*v for v in s3[1:size]]
num = exact_product(exact_product(e4,e4,size),e4,size)
assert num[:3]==[1,720,179280]
gaps = {n:num[n]**2-num[n-1]*num[n+1] for n in range(1,H+1)}
def witness(n):
    if n is None:
        return None
    return {'center':n,'starting_index':n-1,'triple':num[n-1:n+2],'gap':gaps[n]}
first = next((n for n in gaps if gaps[n]<=0),None)
negative = next((n for n in gaps if gaps[n]<0),None)
result = {'summary':f'Tested both congruences through coefficient index {C}, all odd m through {L}, and all numerator centers from 1 through {H}.','author_support':'proved_here','justification':'The partition and j arrays are constructed independently. A full product check certifies the mod-4 series inverse. The second parity array enumerates all generalized pentagonal pairs in range. Integer gaps decide the numerator inequalities.','congruence_checks_include_m_zero':True,'mod4_m_range':[0,(C+1)//4],'mod3_m_range':[0,M8],'mod4_failure_m':fail4,'mod3_failure_m':fail3,'odd_m_with_p6_equal_2_mod4':odd_list,'counts':{str(x):sum(m<=x for m in odd_list) for x in [1000,10000,100000]},'theta_mismatches':theta_mismatches,'descent_family_in_range':family,'first_nonpositive_gap':witness(first),'first_negative_gap':witness(negative),'center_107':witness(107),'starting_index_107':witness(108)}
with open('result.json','w') as f:
    json.dump(result,f)
