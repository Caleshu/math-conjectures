# MathResearchLab experiment 85054d99-78f4-4d27-8478-a30cc5cf1999
# Single-slot repair with a reproducible height-vector certificate
# sha256(code) = cd3cfae0a77c040b277b3b6960a654e279e39c12a0807cd23ed76cd9a07a9fa0
# parameters: {"c3_heights": null, "random_seed": 290014, "iterations": 100000, "seconds": 60}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import math
import random
import time
from collections import Counter, defaultdict
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
P = 29
H = sorted({x*x % P for x in range(1, P)})
SQUARE = set(H)
D = [v for v in product((-1, 0, 1), repeat=3) if next((x for x in v if x), 0) == 1 and v != (0, 0, 1)]


def quotient(point, direction):
    # Each direction's first nonzero entry is 1. Eliminate that coordinate.
    k = next(i for i in range(3) if direction[i])
    return tuple((point[i] - point[k]*direction[i]) % P for i in range(3) if i != k)


def quadratics(x, y, z):
    return tuple(a % P for a in (x*x, x*y, x*z, y*y, y*z, z*z))


def independent_indices(rows):
    basis = {}
    indices = []
    for i, row in enumerate(rows):
        v = list(row)
        for k in range(6):
            if not v[k]:
                continue
            if k not in basis:
                inv = pow(v[k], -1, P)
                basis[k] = [a*inv % P for a in v]
                indices.append(i)
                break
            c = v[k]
            v = [(a-c*b) % P for a, b in zip(v, basis[k])]
        if len(indices) == 6:
            break
    return indices


def run():
    started = time.monotonic()
    deadline = started + min(75, max(1, float(params.get('seconds', 60))))
    rng = random.Random(params.get('random_seed', 290014))
    cap = min(250000, max(0, int(params.get('iterations', 100000))))
    rays = [(1, t) for t in range(P)] + [(0, 1)]
    default_slots = [(s*x % P, s*y % P) for x, y in rays for s in (1, 2)]
    slots = [tuple(a % P for a in pair) for pair in params.get('slots', default_slots)]
    if len(slots) != 60 or any(len(pair) != 2 for pair in slots):
        raise ValueError('Expected 60 ordered pairs of horizontal coordinates')
    orbit = {}
    for i, (x, y) in enumerate(slots):
        for h in H:
            key = (h*x % P, h*y % P)
            if key == (0, 0) or key in orbit:
                raise ValueError('Slots must represent distinct nonzero square orbits')
            orbit[key] = i
    assert len(orbit) == P*P-1 and len(D) == 12

    # A column is a direction together with one noncentral square orbit in its quotient.
    columns = []
    rows = []
    for x, y in slots:
        options = {}
        for z in range(P):
            images = [quotient((x, y, z), u) for u in D]
            if (0, 0) not in images:
                options[z] = tuple(60*j + orbit[q] for j, q in enumerate(images))
        columns.append(options)
        rows.append([quadratics(x, y, z) for z in range(P)])

    def histogram(heights):
        counts = [0]*(60*len(D))
        for i, z in enumerate(heights):
            for c in columns[i][z]:
                counts[c] += 1
        return counts

    def basis_for(heights):
        return independent_indices(rows[i][z] for i, z in enumerate(heights))

    def score(counts):
        return sum(c != 1 for c in counts)

    def delta(counts, old, new):
        change = 0
        for a, b in zip(old, new):
            if a != b:
                ca, cb = counts[a], counts[b]
                change += (ca == 1) - (ca == 2) + (cb == 1) - (cb == 0)
        return change

    # The graph z=2x+4y is a full plane. Its quadratic restrictions span dimension 3.
    plane = [(2*x+4*y) % P for x, y in slots]
    counts = histogram(plane)
    assert score(counts) == 0 and len(basis_for(plane)) == 3
    # Check the incremental score against full reconstruction, including coincident columns.
    for i in range(60):
        z = next(v for v in columns[i] if v != plane[i])
        trial = plane.copy()
        trial[i] = z
        assert delta(counts, columns[i][plane[i]], columns[i][z]) == score(histogram(trial))

    def alternative_seed():
        # Try two linear forms with identical quadratic characters on attack differences.
        # Split their graphs by the square class of their difference, then perturb one slot.
        groups = defaultdict(list)
        for a, b in product(range(P), repeat=2):
            slopes = [(a*s+b*t-w) % P for s, t, w in D]
            if 0 not in slopes:
                groups[tuple(v in SQUARE for v in slopes)].append((a, b))
        for group in groups.values():
            for j, (a, b) in enumerate(group):
                for c, d in group[:j]:
                    if time.monotonic() > started + (deadline-started)/3:
                        return None
                    base = []
                    for x, y in slots:
                        first, second = (a*x+b*y) % P, (c*x+d*y) % P
                        base.append(first if (first-second) % P in SQUARE else second)
                    tally = histogram(base)
                    assert score(tally) == 0
                    for i, old_z in enumerate(base):
                        for z, new in columns[i].items():
                            if delta(tally, columns[i][old_z], new) != 18:
                                continue
                            trial = base.copy()
                            trial[i] = z
                            if len(basis_for(trial)) == 6:
                                return trial
        return None

    supplied = params.get('c3_heights')
    if supplied is None:
        source = 'independent baseline-matched seed'
        seed = alternative_seed()
        if seed is None:
            return {'summary': 'C3 was absent and no alternative seed passed the baseline checks within its budget.', 'seed_source': source, 'slots': slots, 'sanity_checks_passed': True}
    else:
        source = 'supplied C3 heights'
        if len(supplied) != 60 or any(type(z) != int for z in supplied):
            raise ValueError('C3 must supply 60 integer heights in the stated slot order')
        seed = [z % P for z in supplied]
    invalid = [i for i, z in enumerate(seed) if z not in columns[i]]
    seed_rank = len(basis_for(seed))
    seed_v = None if invalid else score(histogram(seed))
    if invalid or seed_v != 18 or seed_rank != 6:
        return {'summary': 'Seed failed validation. Check the supplied slot representatives and height convention.', 'seed_source': source, 'slots': slots, 'seed_heights': seed, 'invalid_slots': invalid, 'seed_V': seed_v, 'seed_rank': seed_rank}

    best = seed.copy()
    best_v = seed_v
    best_step = 0
    best_log = [[0, seed_v]]
    current = seed.copy()
    counts = histogram(current)
    basis = basis_for(current)
    value = seed_v
    options = [list(col) for col in columns]
    accepted = uphill = steps = 0
    for step in range(1, cap+1):
        if best_v == 0 or time.monotonic() >= deadline:
            break
        steps = step
        phase = (step-1) % 1200
        if phase == 0:
            current = best.copy()
            counts = histogram(current)
            basis = basis_for(current)
            value = best_v
        # Mix uniform slot proposals with proposals from slots on overfull columns.
        i = rng.randrange(60)
        if rng.random() < 0.85:
            for _ in range(15):
                if any(counts[c] > 1 for c in columns[i][current[i]]):
                    break
                i = rng.randrange(60)
        old_z = current[i]
        old = columns[i][old_z]
        batch = 1 if rng.random() < 0.15 else 10
        sampled = rng.sample(options[i], min(batch, len(options[i])))
        moves = [(delta(counts, old, columns[i][z]), z) for z in sampled if z != old_z]
        if not moves:
            continue
        change, z = min(moves, key=lambda pair: pair[0])
        temperature = 0.55 + 3.0*(1-phase/1200)**3
        if change > 0 and rng.random() >= math.exp(-change/temperature):
            continue
        current[i] = z
        if i in basis:
            replacement = basis_for(current)
            if len(replacement) < 6:
                current[i] = old_z
                continue
            basis = replacement
        for a, b in zip(old, columns[i][z]):
            counts[a] -= 1
            counts[b] += 1
        value += change
        accepted += 1
        uphill += int(change > 0)
        if value < best_v:
            assert value == score(histogram(current))
            best, best_v, best_step = current.copy(), value, step
            best_log.append([step, value])

    # Independent audit: expand the board, then count singleton affine lines directly.
    graph = {(0, 0): 0}
    for (x, y), z in zip(slots, best):
        for h in H:
            graph[h*x % P, h*y % P] = h*z % P
    assert len(graph) == P*P
    cells = [(x, y, z) for (x, y), z in graph.items()]
    bad_lines = []
    for u in D:
        lines = Counter(quotient(point, u) for point in cells)
        assert lines[(0, 0)] == 1
        bad = P*P - sum(n == 1 for n in lines.values())
        assert bad % len(H) == 0
        bad_lines.append(bad)
    assert sum(bad_lines) == len(H)*best_v
    cert = basis_for(best)
    assert len(cert) == 6
    periods = None
    if best_v == 0:
        periods = []
        for (a, b), c in graph.items():
            if all(graph[(x+a) % P, (y+b) % P] == (z+c) % P for x, y, z in cells):
                periods.append([a, b, c])
        assert periods == [[0, 0, 0]]
    return {'summary': f'{source}: lowest visited V={best_v} from V={seed_v} in {steps} proposals.' + (' Verified a full placement with trivial translation stabilizer.' if best_v == 0 else ' No witness visited.'), 'seed_source': source, 'slots': slots, 'seed_heights': seed, 'seed_V': seed_v, 'seed_rank': seed_rank, 'best_V': best_v, 'best_heights': best, 'best_step': best_step, 'improvements': best_log, 'steps': steps, 'accepted_moves': accepted, 'accepted_uphill_moves': uphill, 'rank_certificate_zero_based_slots': cert, 'quadratic_rows_xx_xy_xz_yy_yz_zz': [rows[i][best[i]] for i in cert], 'directions': D, 'violated_affine_lines_by_direction': bad_lines, 'translation_periods_if_hit': periods, 'sanity_checks_passed': True, 'elapsed_seconds': round(time.monotonic()-started, 3)}


try:
    result = run()
except (ValueError, TypeError, AssertionError) as error:
    result = {'summary': 'Input or model validation failed. No search finding is certified.', 'error': type(error).__name__, 'detail': str(error)}
with open('result.json', 'w') as output:
    json.dump(result, output)
