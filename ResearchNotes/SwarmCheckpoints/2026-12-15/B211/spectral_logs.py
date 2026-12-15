"""Check coverage of *completed* spectral searches, ignoring unfinished ranges."""
from pathlib import Path
import re
base = Path(__file__).resolve().parent
ranges = (('gfull.log', 0, 8), ('gshort.log', 8, 9), ('gcontinue.log', 9, 44),
          ('grepeat.log', 44, 53))
seen = []
for name, lo, hi in ranges:
    lines = (base/name).read_text().splitlines()
    prefix = []
    for line in lines:
        assert not re.search(r'\bcandidate\b|\bFOUND\b', line), (name, line)
        match = re.search(r'\bCOMPLETE_PREFIX y3=(\d+) ', line)
        if match:
            assert ' 61:' not in line, (name, line)
            prefix.append(int(match.group(1)))
    assert prefix == list(range(lo, hi)), (name, prefix)
    seen.extend(prefix)
assert seen == list(range(53))
print('All 53 Y(3) branches completed. No surviving prefix through prime 61.')
