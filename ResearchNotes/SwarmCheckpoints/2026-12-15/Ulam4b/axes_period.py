"""Small finite certificate for the cyclic and repeated mask tests in axes-period.md."""
from collections import defaultdict, deque
from itertools import product

DIMS = (range(7), range(12), range(-10, 11))
SITES = set(product(*DIMS))
STEPS = ((0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 2, -1), (1, -1, -1))
ALLOWED = tuple(row for row in product((0, 1), repeat=5)
                if row[0] == (sum(row[1:]) == 1))


def masked(a, j):
    u, e = divmod(a, 2)
    return (e or u % 2) and not (u & (j+u+e))


INCIDENCE = defaultdict(list)
for k, a, j in SITES:
    gate = tuple((k+x, a+y, j+z) for x, y, z in STEPS)
    if set(gate) <= SITES:
        for point in gate:
            INCIDENCE[point].append(gate)


def impossible(assumptions):
    # Check only values shared by every allowed completion of each gate.
    queue = deque(assumptions)
    values = {}
    while queue:
        cell, bit = queue.popleft()
        assert cell in SITES
        if cell in values:
            if values[cell] != bit:
                return True
            continue
        values[cell] = bit
        for gate in INCIDENCE[cell]:
            compatible = [row for row in ALLOWED
                          if all(values.get(p, x) == x for p, x in zip(gate, row))]
            if not compatible:
                return True
            for p, bits in zip(gate, zip(*compatible)):
                if p not in values and min(bits) == max(bits):
                    queue.append((p, bits[0]))
    return False


TESTS = {
    -4: ((2, 2, -2), (1, 11, -5)),
    -2: ((2, 2, 0), (2, 2, 2), (2, 6, -1)),
    0: ((1, 3, 3), (1, 4, 3)),
    2: ((3, 3, 3), (3, 6, -1), (4, 2, -2), (4, 5, -4)),
}


def check():
    zeros = [(p, 0) for p in sorted(SITES) if masked(*p[1:])]
    cases = 0
    for j in range(-4, 4):
        if j % 2:
            assert ((3, 2, j), 0) in zeros
            continue
        test = TESTS[j]
        for bits in product((0, 1), repeat=len(test)):
            assert impossible(zeros + [((3, 2, j), 1)] + list(zip(test, bits))), (j, bits)
            cases += 1
    print('Row 2 branches', cases)
    zeros += [(p, 0) for p in sorted(SITES) if p[1] == 2]
    for j in range(-4, 4):
        assert impossible(zeros + [((3, 3, j), 1)]), j
    print('Row 3 phases', 8)


if __name__ == '__main__':
    check()
