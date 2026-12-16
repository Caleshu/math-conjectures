"""Build the vertex-edge graphs of the Platonic solids, the 24-cell and the 13 Archimedean solids.

Each graph is written to graphs/<name>.txt as "n m" followed by m lines "u v" (0-based).
Archimedean and 24-cell graphs come from standard vertex coordinates: edges join pairs at the
minimum distance. Every graph is checked against its known vertex count, edge count and degree,
and the 3-polytopes are checked for planarity.

Run: python3 build_graphs.py
"""
import itertools
import os

import networkx as nx
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "graphs")
phi = (1 + 5 ** 0.5) / 2
s2 = 2 ** 0.5


def perms(v, parity=None):
    out = []
    for p in itertools.permutations(range(len(v))):
        inv = sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j]) % 2
        if parity == "even" and inv:
            continue
        out.append(tuple(v[i] for i in p))
    return out


def signs(v, even_minus=False):
    out = []
    nz = [i for i in range(len(v)) if v[i] != 0]
    for s in itertools.product([1, -1], repeat=len(nz)):
        if even_minus and sum(1 for x in s if x < 0) % 2:
            continue
        w = list(v)
        for i, si in zip(nz, s):
            w[i] *= si
        out.append(tuple(w))
    return out


def all_perm_all_sign(*vs):
    return [w for v in vs for p in perms(v) for w in signs(p)]


def even_perm_all_sign(*vs):
    return [w for v in vs for p in perms(v, "even") for w in signs(p)]


def from_points(pts):
    P = np.unique(np.round(np.array(pts, dtype=float), 9), axis=0)
    D = np.linalg.norm(P[:, None, :] - P[None, :, :], axis=2)
    d = np.min(D[D > 1e-9])
    edges = [(i, j) for i in range(len(P)) for j in range(i + 1, len(P)) if abs(D[i, j] - d) < 1e-6]
    return nx.Graph(edges)


def snub_cube():
    t = 1.839286755214161  # tribonacci constant
    base = (1, 1 / t, t)
    pts = []
    for p in itertools.permutations(range(3)):
        inv = sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j]) % 2
        for s in itertools.product([1, -1], repeat=3):
            plus = sum(1 for x in s if x > 0)
            if (inv == 0 and plus % 2 == 0) or (inv == 1 and plus % 2 == 1):
                pts.append(tuple(s[i] * base[p[i]] for i in range(3)))
    return pts


def snub_dodecahedron():
    xi = [r.real for r in np.roots([1, 0, -2, -phi]) if abs(r.imag) < 1e-12][0]
    al = xi - 1 / xi
    be = xi * phi + phi ** 2 + phi / xi
    vs = [(2 * al, 2, 2 * be),
          (al + be / phi + phi, -al * phi + be + 1 / phi, al / phi + be * phi - 1),
          (al + be / phi - phi, al * phi - be + 1 / phi, al / phi + be * phi + 1),
          (-al / phi + be * phi + 1, -al + be / phi - phi, al * phi + be - 1 / phi),
          (-al / phi + be * phi - 1, al - be / phi - phi, al * phi + be + 1 / phi)]
    pts = []
    for v in vs:
        for p in perms(v, "even"):
            for s in itertools.product([1, -1], repeat=3):
                if sum(1 for x in s if x > 0) % 2 == 0:
                    pts.append(tuple(si * x for si, x in zip(s, p)))
    return pts


def cell24():
    pts = []
    for pos in itertools.combinations(range(4), 2):
        for s in itertools.product([1, -1], repeat=2):
            v = [0, 0, 0, 0]
            v[pos[0]], v[pos[1]] = s
            pts.append(tuple(v))
    return pts


GRAPHS = {
    # name: (graph, expected (n, m, degree), planar 3-polytope?)
    "tetrahedron": (nx.tetrahedral_graph(), (4, 6, 3), True),
    "cube": (nx.cubical_graph(), (8, 12, 3), True),
    "octahedron": (nx.octahedral_graph(), (6, 12, 4), True),
    "dodecahedron": (nx.dodecahedral_graph(), (20, 30, 3), True),
    "icosahedron": (nx.icosahedral_graph(), (12, 30, 5), True),
    "24-cell": (from_points(cell24()), (24, 96, 8), False),
    "truncated_tetrahedron": (from_points([w for p in perms((3, 1, 1)) for w in signs(p, even_minus=True)]), (12, 18, 3), True),
    "cuboctahedron": (from_points(all_perm_all_sign((1, 1, 0))), (12, 24, 4), True),
    "truncated_cube": (from_points(all_perm_all_sign((s2 - 1, 1, 1))), (24, 36, 3), True),
    "truncated_octahedron": (from_points(all_perm_all_sign((0, 1, 2))), (24, 36, 3), True),
    "rhombicuboctahedron": (from_points(all_perm_all_sign((1, 1, 1 + s2))), (24, 48, 4), True),
    "truncated_cuboctahedron": (from_points(all_perm_all_sign((1, 1 + s2, 1 + 2 * s2))), (48, 72, 3), True),
    "snub_cube": (from_points(snub_cube()), (24, 60, 5), True),
    "icosidodecahedron": (from_points(all_perm_all_sign((0, 0, phi)) + even_perm_all_sign((.5, phi / 2, phi * phi / 2))), (30, 60, 4), True),
    "truncated_dodecahedron": (from_points(even_perm_all_sign((0, 1 / phi, 2 + phi), (1 / phi, phi, 2 * phi), (phi, 2, phi + 1))), (60, 90, 3), True),
    "truncated_icosahedron": (from_points(even_perm_all_sign((0, 1, 3 * phi), (1, 2 + phi, 2 * phi), (phi, 2, phi ** 3))), (60, 90, 3), True),
    "rhombicosidodecahedron": (from_points(even_perm_all_sign((1, 1, phi ** 3), (phi ** 2, phi, 2 * phi), (2 + phi, 0, phi ** 2))), (60, 120, 4), True),
    "truncated_icosidodecahedron": (from_points(even_perm_all_sign((1 / phi, 1 / phi, 3 + phi), (2 / phi, phi, 1 + 2 * phi), (1 / phi, phi ** 2, -1 + 3 * phi), (2 * phi - 1, 2, 2 + phi), (phi, 3, 2 * phi))), (120, 180, 3), True),
    "snub_dodecahedron": (from_points(snub_dodecahedron()), (60, 150, 5), True),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    ok_all = True
    for name, (g, (n, m, d), planar) in GRAPHS.items():
        g = nx.convert_node_labels_to_integers(g)
        degs = set(dict(g.degree()).values())
        ok = (g.number_of_nodes(), g.number_of_edges()) == (n, m) and degs == {d} and nx.is_connected(g)
        if planar:
            ok = ok and nx.check_planarity(g)[0]
        ok_all &= ok
        print(f"{name:28s} n={g.number_of_nodes():3d} m={g.number_of_edges():3d} degree={sorted(degs)} {'OK' if ok else 'MISMATCH'}")
        with open(os.path.join(OUT, f"{name}.txt"), "w") as f:
            f.write(f"{g.number_of_nodes()} {g.number_of_edges()}\n")
            f.write("".join(f"{u} {v}\n" for u, v in sorted(g.edges())))
    print("all graphs match their known parameters:", ok_all)
