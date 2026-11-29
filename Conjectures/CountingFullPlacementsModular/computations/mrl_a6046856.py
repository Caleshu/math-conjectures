# MathResearchLab experiment a6046856-b1cf-49a7-a1ce-2190d0d77693
# Independent exhaustive count of full placements F_3(p), p<=13 (Claude Code verifier)
# sha256(code) = cc37b1cd43b670a1bdfbb8f4f82a1c58e13df7bd187ee2c10e3e34424fd38b67
# parameters: {"count_p": [5, 7, 11, 13], "plane_p": [11, 13, 17, 19, 23, 29]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 900, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 7205, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

"""Independent verifier (written by Claude Code from the definition, not from the agents' code).

F_3(p): number of full placements (p^2 mutually non-attacking modular queens) on (Z/p)^3.
Every full placement is a graph z=f(x,y) (direction (0,0,1)); each row y=c is a toroidal-queens permutation
(directions in the plane y=c), and rows at distance h != 0 are compatible iff no two cells differ by (dx,h,dz) with
dx,dz in {0,h,-h}. Exhaustive backtracking over rows counts F_3(p) exactly.
Also: affine-plane count p*(p-5)*(p-7) by direct slope enumeration, and an independent check of the claimed
non-affine p=29 witness z = 2x + 11 y^15, with an attacking control.
Parameters (params.json): {"count_p": [5,7,11,13], "plane_p": [11,13,17,19,23,29]}
"""
import itertools, json, os, sys, time

DIRS = [v for v in itertools.product((-1, 0, 1), repeat=3) if any(v)]

def toroidal_perms(p):
    out = []
    def rec(f, used, us, ud):
        x = len(f)
        if x == p:
            out.append(tuple(f)); return
        for z in range(p):
            if z not in used and (z + x) % p not in us and (z - x) % p not in ud:
                f.append(z); used.add(z); us.add((z + x) % p); ud.add((z - x) % p)
                rec(f, used, us, ud)
                f.pop(); used.discard(z); us.discard((z + x) % p); ud.discard((z - x) % p)
    rec([], set(), set(), set())
    return out

def count_full(p):
    perms = toroidal_perms(p)
    def ok(f, g, h):
        H = {0, h % p, (-h) % p}
        return not any((g[(x + dx) % p] - f[x]) % p in H for x in range(p) for dx in H)
    n = 0; affine = 0
    def search(rows):
        nonlocal n, affine
        y = len(rows)
        if y == p:
            n += 1
            # affine iff f(x,y) = a x + b y + c
            a = (rows[0][1] - rows[0][0]) % p; b = (rows[1][0] - rows[0][0]) % p if p > 1 else 0
            affine += all(rows[yy][x] == (a * x + b * yy + rows[0][0]) % p for yy in range(p) for x in range(p))
            return
        for g in perms:
            if all(ok(rows[yy], g, y - yy) for yy in range(y)):
                rows.append(g); search(rows); rows.pop()
    search([])
    return {"p": p, "toroidal_perms": len(perms), "F3": n, "affine": affine, "formula": p * (p - 5) * (p - 7)}

def plane_count(p):
    k = sum(all((a * v[0] + b * v[1] - v[2]) % p for v in DIRS) for a in range(p) for b in range(p))
    return {"p": p, "slope_pairs": k, "planes": k * p, "formula": p * (p - 5) * (p - 7)}

def non_attacking(p, S):
    bad = {tuple((j * c) % p for c in v) for v in DIRS for j in range(1, p)}
    return len(set(S)) == len(S) and not any(tuple((x - y) % p for x, y in zip(a, b)) in bad
                                             for a, b in itertools.combinations(S, 2))

def main():
    params = json.load(open(os.environ.get("MRL_PARAMS", "params.json")))
    res = {"counts": [], "planes": [], "witness_p29": {}}
    for p in params.get("count_p", [5, 7, 11, 13]):
        t = time.time(); r = count_full(p); r["seconds"] = round(time.time() - t, 2)
        print(f"[count] {r}", flush=True); res["counts"].append(r)
    for p in params.get("plane_p", [11, 13, 17, 19, 23, 29]):
        r = plane_count(p); print(f"[planes] {r}", flush=True); res["planes"].append(r)
    p = 29
    S = [(x, y, (2 * x + 11 * pow(y, 15, p)) % p) for x in range(p) for y in range(p)]
    f = lambda y: (11 * pow(y, 15, p)) % p
    res["witness_p29"] = {"size": len(S), "non_attacking": non_attacking(p, S),
                          "non_affine": any((f(y + 2) - 2 * f(y + 1) + f(y)) % p for y in range(p)),
                          "control_z_eq_x_rejected": not non_attacking(p, [(x, y, x) for x in range(p) for y in range(p)])}
    print(f"[witness] {res['witness_p29']}", flush=True)
    res["summary"] = {"F3": {r["p"]: r["F3"] for r in res["counts"]},
                      "all_counted_affine": all(r["F3"] == r["affine"] for r in res["counts"]),
                      "planes_match_formula": all(r["planes"] == r["formula"] for r in res["planes"]),
                      "p29_witness_valid_nonaffine": res["witness_p29"]["non_attacking"] and res["witness_p29"]["non_affine"],
                      "nature": "finite exhaustive computation for the listed p; independent of the agents' code"}
    json.dump(res, open("result.json", "w"), indent=2)
    print(json.dumps(res["summary"]), flush=True)

if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
