# MathResearchLab experiment dbceef70-91cf-4d99-89b7-5f600afab894
# Resumable row census with independently checkable prime certificates
# sha256(code) = 8db0feb19e52992fdac6fffe2b4845180ff44c7823cc161374f7a27eb9cc568a
# parameters: {"m_min": 4, "m_max": 3000, "scan_seconds": 54, "total_seconds": 96, "factor_limit": 1600, "seconds_per_prime": 0.18}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, signal, time
from math import gcd, isqrt, prod
from pathlib import Path

started = time.monotonic()
params = json.load(open(os.environ['MRL_PARAMS']))
from sympy import factorint

end = started + min(100.0, float(params.get('total_seconds', 96)))
scan_end = min(end, started + float(params.get('scan_seconds', 54)))
lo, hi = int(params.get('m_min', 4)), int(params.get('m_max', 3000))
assert 4 <= lo <= hi <= 3000
small = [p for p in range(2, 128) if all(p % d for d in range(2, isqrt(p) + 1))]
bases = (2, 3, 5)

def mr(n):
    if n < 2:
        return False
    for a in bases:
        if n % a == 0:
            return n == a
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def trial(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def eligible(m):
    return bool((m + 1) & m)

def value(m, j, k):
    return (1 << (m + 1)) - 1 - (1 << j) - (1 << k)

# For each small prime p, group the bit positions k by 2^k modulo p.
# Omit p from the sieve if a candidate might equal p itself.
def sieve(m):
    bottom = value(m, m - 1, m)
    tables = []
    for p in small:
        if p == 2 or p >= bottom:
            continue
        by_residue = [0] * p
        residues = []
        r = 1
        for k in range(m + 1):
            residues.append(r)
            by_residue[r] |= 1 << k
            r = (2 * r) % p
        tables.append((p, (r - 1) % p, residues, by_residue))
    return tables, [p for p in small if p >= bottom]

def surviving_mask(m, j, k_start, tables):
    mask = (1 << (m + 1)) - (1 << k_start)
    for p, target, residues, by_residue in tables:
        mask &= ~by_residue[(target - residues[j]) % p]
    return mask

# Validate the optimized pair enumeration against trial division of every
# candidate in a small row, including the small-prime equality cases.
tables, leftover = sieve(4)
fast = []
for j in range(1, 4):
    mask = surviving_mask(4, j, j + 1, tables)
    for k in range(j + 1, 5):
        n = value(4, j, k)
        if (mask >> k) & 1 and all(n == p or n % p for p in leftover) and mr(n):
            fast.append([j, k])
assert fast == [[j, k] for j in range(4) for k in range(j + 1, 5) if trial(value(4, j, k))]
assert mr(97) and not mr(2047)

rows, zero_rows, small_hits = [], [], []
first_hits = []

def scan():
    c = params.get('cursor') or {'m': lo, 'j': 1, 'k': 2, 'count': 0, 'first': None}
    for m in range(c['m'], hi + 1):
        if not eligible(m):
            continue
        resume = m == c['m']
        j0 = c['j'] if resume else 1
        count = c['count'] if resume else 0
        first = c['first'] if resume else None
        tables, leftover = sieve(m)
        # j=0 gives an even integer >= 2^(m-1)-1 >= 7.
        for j in range(j0, m):
            k0 = c['k'] if resume and j == j0 else j + 1
            if time.monotonic() >= scan_end:
                return dict(m=m, j=j, k=k0, count=count, first=first)
            mask = surviving_mask(m, j, k0, tables)
            while mask:
                bit = mask & -mask
                k = bit.bit_length() - 1
                if time.monotonic() >= scan_end:
                    return dict(m=m, j=j, k=k, count=count, first=first)
                mask ^= bit
                n = value(m, j, k)
                if all(n == p or n % p for p in leftover) and mr(n):
                    if first is None:
                        first = [j, k]
                        if m <= 200:
                            first_hits.append((m, j, k))
                    count += 1
                    if m <= 200:
                        small_hits.append((m, j, k))
        rows.append({'m': m, 'first': first, 'prp_count': count})
        if count == 0:
            zero_rows.append(m)
    return None

cert_only = 'cert_pairs' in params
cursor = None if cert_only else scan()
if cert_only:
    small_hits = [tuple(t) for t in params['cert_pairs']]
    assert all(lo <= m <= min(200, hi) and eligible(m) and 0 <= j < k <= m for m, j, k in small_hits)

# Certificates form a DAG keyed by the decimal prime. A leaf is checked by
# trial division. An internal record is [sign, [[q,e,witness], ...]].
# For sign +1 the witness is one common Lucas parameter P.
certificates = {}

def zpow(P, e, n):
    # Return the two coefficients of z^e modulo z^2-Pz+1 and n.
    a, b = 1, 0
    for bit in bin(e)[2:]:
        a, b = (a*a - b*b) % n, (2*a*b + P*b*b) % n
        if bit == '1':
            a, b = -b % n, (a + P*b) % n
    return a, b

def valid_node(n, node, dag):
    if node == 'trial':
        return n <= 10000 and trial(n)
    sign, terms = node
    if n < 3 or n % 2 == 0 or sign not in (-1, 1) or not terms:
        return False
    if len({q for q, e, w in terms}) != len(terms):
        return False
    if any(str(q) not in dag or not 2 <= q < n or e < 1 for q, e, w in terms):
        return False
    M = n + sign
    F = prod(q**e for q, e, w in terms)
    if M % F:
        return False
    if sign == -1:
        return F > isqrt(n) and all(pow(w, M, n) == 1 and gcd(pow(w, M//q, n)-1, n) == 1 for q, e, w in terms)
    P = terms[0][2]
    if F - 1 <= isqrt(n) or gcd(P*P-4, n) != 1 or zpow(P, M, n) != (1, 0):
        return False
    for q, e, w in terms:
        a, b = zpow(P, M//q, n)
        if w != P or gcd(n, a-1, b) != 1:
            return False
    return True

def record(n, node):
    assert valid_node(n, node, certificates)
    certificates[str(n)] = node
    return True

def prove(n):
    if str(n) in certificates:
        return True
    if n <= 10000:
        return trial(n) and record(n, 'trial')
    if not mr(n):
        return False
    for limit in sorted({48, max(48, int(params.get('factor_limit', 1600)))}):
        for sign in (-1, 1):
            M = n + sign
            factors = [(int(q), int(e)) for q, e in factorint(M, limit=limit).items()]
            known, F = [], 1
            for q, e in sorted(factors):
                # A residual factor from bounded factorint can be composite.
                if q < n and prove(q):
                    known.append((q, e))
                    F *= q**e
                    if F - int(sign == 1) > isqrt(n):
                        break
            if F - int(sign == 1) <= isqrt(n):
                continue
            if sign == -1:
                terms = []
                for q, e in known:
                    for w in range(2, 36):
                        if pow(w, M, n) == 1 and gcd(pow(w, M//q, n)-1, n) == 1:
                            terms.append([q, e, w])
                            break
                    else:
                        break
                if len(terms) == len(known):
                    return record(n, [-1, terms])
            else:
                for P in range(3, 45):
                    node = [1, [[q, e, P] for q, e in known]]
                    if valid_node(n, node, certificates):
                        return record(n, node)
    return False

# Negative controls reject corrupted witnesses in both certificate formats.
control = {'2': 'trial'}
assert valid_node(17, [-1, [[2, 4, 3]]], control)
assert not valid_node(17, [-1, [[2, 4, 1]]], control)
assert valid_node(7, [1, [[2, 3, 3]]], control)
assert not valid_node(7, [1, [[2, 3, 2]]], control)

class BudgetExpired(Exception):
    pass

def expired(*args):
    raise BudgetExpired()

signal.signal(signal.SIGALRM, expired)
priority = set(first_hits)
queue = first_hits + [t for t in small_hits if t not in priority]
for m, j, k in queue:
    remaining = end - time.monotonic()
    if remaining < 0.05:
        break
    n = value(m, j, k)
    try:
        signal.setitimer(signal.ITIMER_REAL, min(remaining, max(0.02, float(params.get('seconds_per_prime', 0.18)))))
        prove(n)
    except BudgetExpired:
        pass
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)

pending = [t for t in small_hits if str(value(*t)) not in certificates]
result = {
    'summary': f'{len(rows)} completed rows in this invocation, {len(zero_rows)} complete zero-PRP rows. Of {len(small_hits)} small-range PRP pairs processed or supplied, {len(small_hits)-len(pending)} have checked prime certificates.',
    'requested_range': [lo, hi], 'completed_rows': rows, 'zero_prp_rows': zero_rows,
    'next_cursor': cursor, 'scan_complete_for_requested_suffix': not cert_only and cursor is None,
    'prp_pairs_through_200_this_invocation': small_hits, 'pending_cert_pairs': pending,
    'prime_certificate_dag': certificates,
    'continuation': 'Pass next_cursor unchanged as cursor with the same range. Keep earlier outputs. Pass pending_cert_pairs as cert_pairs for a certificate-only run, optionally raising factor_limit and seconds_per_prime. A cursor count includes its inherited prefix. Certificate lists cover only the present invocation.'
}
Path('result.json').write_text(json.dumps(result, separators=(',', ':')))
