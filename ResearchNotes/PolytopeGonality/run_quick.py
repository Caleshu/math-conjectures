"""Everything except the long exhaustive runs (see run_exhaustive.sh). Takes about 15 minutes.

1. Second gonality of the Platonic solids: exhaustive rank-2 search at D-1 (none) and D (found).
2. Scramble lower bounds for the 24-cell and the Archimedean solids with at most 30 vertices:
   uscr.c enumerates all subsets; CP-SAT recomputes the hitting and egg-cut numbers independently.
3. Upper bounds: a winning divisor for each graph, from exhaustive search, simulated annealing,
   or one chip on each vertex outside a maximum independent set (gon <= n - alpha).
Writes logs/quick.log and certificates.json (all divisors are re-verified by rankcheck.py).

Run from this folder after compiling gk.c and uscr.c.
"""
import itertools
import json
import os
import subprocess

from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))
GK = os.environ.get("GK", os.path.join(HERE, "gk"))
USCR = os.environ.get("USCR", os.path.join(HERE, "uscr"))
log = open(os.path.join(HERE, "logs", "quick.log"), "w")
certs = []


def say(s):
    print(s, flush=True)
    log.write(s + "\n")
    log.flush()


def gpath(name):
    return os.path.join(HERE, "graphs", f"{name}.txt")


def load(name):
    lines = open(gpath(name)).read().split("\n")
    n, _ = map(int, lines[0].split())
    E = [tuple(map(int, l.split())) for l in lines[1:] if l.strip()]
    nb = [set() for _ in range(n)]
    for u, v in E:
        nb[u].add(v)
        nb[v].add(u)
    return n, E, nb


def gk(*args):
    return subprocess.run([GK, *map(str, args)], capture_output=True, text=True, check=True).stdout


def parse_winner(out):
    for line in out.splitlines():
        if line.startswith("WINNER:") or "best_fails=0 :" in line:
            toks = line.split(":", 1)[1] if line.startswith("WINNER:") else line.split(" : ", 1)[1]
            return {int(t.split(":")[0]): int(t.split(":")[1]) for t in toks.split()}
    return None


def add_cert(graph, divisor, rank, how):
    certs.append({"graph": graph, "degree": sum(divisor.values()), "rank": rank, "method": how,
                  "divisor": {str(k): v for k, v in sorted(divisor.items())}})


def alpha_and_set(name):
    n, E, _ = load(name)
    M = cp_model.CpModel()
    y = [M.NewBoolVar("") for _ in range(n)]
    for u, v in E:
        M.AddBoolOr([y[u].Not(), y[v].Not()])
    M.Maximize(sum(y))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = 600
    assert s.Solve(M) == cp_model.OPTIMAL
    return int(s.ObjectiveValue()), [v for v in range(n) if s.Value(y[v])]


def cpsat_scramble(name, k):
    """Independent recomputation of hitting and egg-cut numbers of E_k by CP-SAT."""
    n, E, nb = load(name)
    eggs = {frozenset([v]) for v in range(n)}
    for _ in range(k - 1):
        eggs = {S | {w} for S in eggs for w in set().union(*(nb[u] for u in S)) - S}
    M = cp_model.CpModel()
    x = [M.NewBoolVar("") for _ in range(n)]
    for S in eggs:
        M.AddBoolOr([x[i] for i in S])
    M.Minimize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = 1200
    assert s.Solve(M) == cp_model.OPTIMAL
    hit = int(s.ObjectiveValue())
    M = cp_model.CpModel()
    a = [M.NewBoolVar("") for _ in range(n)]
    zA, zB = [], []
    for S in eggs:
        z, w = M.NewBoolVar(""), M.NewBoolVar("")
        for i in S:
            M.AddImplication(z, a[i])
            M.AddImplication(w, a[i].Not())
        zA.append(z)
        zB.append(w)
    M.AddBoolOr(zA)
    M.AddBoolOr(zB)
    cut = []
    for u, v in E:
        e = M.NewBoolVar("")
        M.Add(e >= a[u] - a[v])
        M.Add(e >= a[v] - a[u])
        cut.append(e)
    M.Minimize(sum(cut))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = 1200
    assert s.Solve(M) == cp_model.OPTIMAL
    return hit, int(s.ObjectiveValue())


# 1. Second gonality of the Platonic solids
say("== Second gonality (rank 2) of the Platonic solids")
for name, d in [("tetrahedron", 4), ("cube", 6), ("octahedron", 6), ("icosahedron", 12), ("dodecahedron", 10)]:
    below = gk(gpath(name), "rank2", d - 1).strip().splitlines()[-1]
    at = gk(gpath(name), "rank2", d)
    say(f"{name}: degree {d-1}: {below} | degree {d}: {at.strip().splitlines()[-1]}")
    assert "found=0" in below and "found=1" in at
    add_cert(name, parse_winner(at), 2, "exhaustive rank-2 search (gk rank2)")

# 2. Scramble lower bounds
say("== Uniform scramble lower bounds (uscr = all 2^n subsets; CP-SAT = independent recomputation)")
lower = {}
for name in ["24-cell", "truncated_tetrahedron", "cuboctahedron", "truncated_octahedron", "truncated_cube",
             "rhombicuboctahedron", "snub_cube", "icosidodecahedron"]:
    out = subprocess.run([USCR, gpath(name)], capture_output=True, text=True, check=True).stdout
    last = out.strip().splitlines()[-1]
    best = int(last.split("=")[1].split("(")[0])
    k = int(last.split("k=")[1].rstrip(")"))
    hit, cut = cpsat_scramble(name, k)
    agree = min(hit, cut) == best
    say(f"{name}: {last} | CP-SAT for k={k}: hitting={hit} egg-cut={cut} -> order {min(hit, cut)} {'(agrees)' if agree else '(DISAGREES)'}")
    assert agree
    lower[name] = best

# 3. Upper bounds
say("== Upper bounds (winning divisors)")
for name, d in [("24-cell", None), ("truncated_tetrahedron", 4), ("cuboctahedron", 6), ("truncated_octahedron", 6),
                ("truncated_cube", 6), ("rhombicuboctahedron", 8), ("icosidodecahedron", 10),
                ("truncated_cuboctahedron", 8), ("snub_cube", None), ("snub_dodecahedron", None)]:
    if d is None:
        al, ind = alpha_and_set(name)
        n = load(name)[0]
        div = {v: 1 for v in range(n) if v not in set(ind)}
        say(f"{name}: alpha={al}, one chip off a maximum independent set -> degree {n-al}")
        add_cert(name, div, 1, "complement of a maximum independent set (gon <= n - alpha)")
    else:
        out = gk(gpath(name), "exh", d)
        say(f"{name}: {out.strip().splitlines()[-1]}")
        add_cert(name, parse_winner(out), 1, "exhaustive search (gk exh)")
for name, d in [("truncated_icosahedron", 11), ("truncated_dodecahedron", 12), ("rhombicosidodecahedron", 20),
                ("truncated_icosidodecahedron", 24)]:
    div = None
    for seed in range(1, 9):
        out = gk(gpath(name), "anneal", d, seed, 400000)
        div = parse_winner(out)
        if div:
            break
    say(f"{name}: annealing at degree {d}: {'found (seed %d)' % seed if div else 'NOT FOUND'}")
    assert div
    add_cert(name, div, 1, f"simulated annealing (gk anneal, seed {seed})")

json.dump(certs, open(os.path.join(HERE, "certificates.json"), "w"), indent=1)
say(f"wrote {len(certs)} certificates")
