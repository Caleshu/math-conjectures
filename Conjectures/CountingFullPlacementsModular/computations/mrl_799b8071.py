# MathResearchLab experiment 799b8071-c997-4807-88bc-8d3b4a2bda78
# Sign-vector collisions on every quotient pencil
# sha256(code) = e2aef1f9e95dcad6857ac163b1229bbb0fa3d59d43a6582642375bf52cd184b8
# parameters: {"primes": [29, 17, 19, 23, 31, 37, 41]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from itertools import permutations, product, combinations
from collections import Counter, defaultdict
from fractions import Fraction

params = json.load(open(os.environ['MRL_PARAMS']))

def norm(v, p):
    k = next(x for x in v if x % p)
    return tuple(x * pow(k, -1, p) % p for x in v)

def geometry(p):
    points = {(0,0,1)} | {(0,1,i) for i in range(p)} | {(1,i,j) for i in range(p) for j in range(p)}
    attack = {norm(v,p) for v in product((-1,0,1), repeat=3) if any(v)}
    left = points - attack
    assert len(attack) == 13 and len(left) == p*p+p-12
    orbits = []
    while left:
        u = min(left)
        orbit = {norm(tuple(a*b for a,b in zip(w,sg)),p) for w in permutations(u) for sg in product((-1,1),repeat=3)}
        assert orbit <= left
        left -= orbit
        orbits.append((u,sorted(orbit)))
    return attack, orbits

def finite_slopes(u, attack, p):
    k = next(i for i,a in enumerate(u) if a)
    i,j = [h for h in range(3) if h != k]
    directions = set()
    for v in attack:
        x,y = (v[i]-v[k]*u[i])%p, (v[j]-v[k]*u[j])%p
        assert x or y
        directions.add(y*pow(x,-1,p)%p if x else p)
    assert p in directions
    return sorted(directions-{p})

def exact_number(x):
    return {'numerator': x.numerator, 'denominator': x.denominator, 'decimal': float(x)}

def investigate(p):
    attack,orbits = geometry(p)
    squares = {i*i%p for i in range(1,p)}
    assert len(squares) == (p-1)//2
    dist = Counter()
    total = 0
    model = Fraction(0)
    table = []
    for u,orbit in orbits:
        expected = None
        for v in orbit:
            slopes = finite_slopes(v,attack,p)
            groups = defaultdict(list)
            candidates = sorted(set(range(p))-set(slopes))
            for a in candidates:
                groups[tuple((a-s)%p in squares for s in slopes)].append(a)
            pairs = sorted(pair for group in groups.values() for pair in combinations(group,2))
            if v == u:
                # Independent test using the actual two-slope functions and single-slope permutations.
                allowed = {}
                for a in candidates:
                    allowed[a] = [{(a-s)*x%p for x in squares} for s in slopes]
                direct = [(a,b) for a,b in combinations(candidates,2) if allowed[a] == allowed[b]]
                assert pairs == direct
                table.append({'u':u, 'size':len(orbit), 'S_size':len(slopes)+1, 'finite_slopes':slopes, 'R':len(pairs), 'pairs':pairs})
                expected = (len(slopes),len(pairs))
            assert expected == (len(slopes),len(pairs))
            k = len(slopes)+1
            m = p+1-k
            dist[k] += 1
            total += len(pairs)
            model += (Fraction(m*m,2**(k-1))-m)/2
    assert sum(dist.values()) == p*p+p-12
    count = 2*p*p*total
    result = {'p':p,'period_line_orbits':len(orbits),'S_size_distribution_over_lines':dict(sorted(dist.items())), 'sum_R':total,'two_slope_labeled_nonplanes':count, 'proposed_main_term_for_sum_R':exact_number(model),'sum_R_minus_main_term':exact_number(total-model),'ratio_of_two_slope_count_to_p6_over_4096':exact_number(Fraction(count*4096,p**6))}
    if p == 29:
        specified = {(0,1,2):1,(0,1,8):1,(0,1,9):1,(1,1,2):2,(1,1,3):1,(1,1,7):1,(1,1,12):1,(1,1,14):1}
        found = {row['u']:row['R'] for row in table if row['R']}
        result.update(table=table, all_eight_orbits_and_zeros_match=(found==specified), sum_matches_108=(total==108), orbit_count_matches_46=(len(orbits)==46))
    return result

out = {'summary':'Exact collision counts. Pencil coordinates delete the first nonzero coordinate k of normalized u after subtracting v[k]u. The two remaining coordinates in increasing order are x,y, and slope is y/x. The comparison term is reported with its sign.', 'results':[investigate(p) for p in params['primes']]}
with open('result.json','w') as stream:
    json.dump(out,stream,separators=(',',':'))