"""Check the exhaustive-run logs: every chunk finished with found=0, and the chunks together checked at least
the number of effective divisors of degree D with a chip on vertex 0, which is C(n + D - 2, D - 1).
(The chunks overlap slightly: divisors with fewer than three occupied vertices are checked in every chunk.)

Run from this folder: python3 check_logs.py
"""
import glob
import os
import re
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
runs = {}
for path in glob.glob(os.path.join(HERE, "logs", "exh_*_chunk*.log")):
    g, d = re.match(r"exh_(.+)_d(\d+)_chunk\d+\.log", os.path.basename(path)).groups()
    text = open(path).read()
    m = re.search(r"checked=(\d+) found=(\d)", text)
    assert m, f"unfinished log: {path}"
    runs.setdefault((g, int(d)), []).append((int(m.group(1)), int(m.group(2))))
ok_all = True
for (g, d), chunks in sorted(runs.items()):
    n = int(open(os.path.join(HERE, "graphs", f"{g}.txt")).readline().split()[0])
    need = comb(n + d - 2, d - 1)
    total = sum(c for c, _ in chunks)
    ok = len(chunks) == 2 and all(f == 0 for _, f in chunks) and total >= need
    ok_all &= ok
    print(f"{g:26s} degree {d:2d}: checked {total:>13,} >= {need:>13,} divisors, none of positive rank -> "
          f"gonality >= {d + 1}  {'OK' if ok else 'PROBLEM'}")
print("all exhaustive runs complete and consistent:", ok_all)
