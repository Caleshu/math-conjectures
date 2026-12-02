# MathResearchLab experiment cddb6dcd-58b4-4744-9530-bc55147873dd
# Find lemmas that use the named Lean predicate
# sha256(code) = 819b6980f075bfa7dde86c33dba5274a5cd4a8afcbe4962683dbf0ddfeba7a35
# parameters: {"max_seconds": 35, "max_files": 10000, "max_file_bytes": 4000000, "max_total_bytes": 120000000, "max_hits": 60}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

params = json.load(open(os.environ["MRL_PARAMS"]))
target = 'OMA.S_oeis_a000225.AllComposite'
main_name = 'OMA.S_oeis_a000225.main'
void_tags = set('area base br col embed hr img input link meta param source track wbr'.split())

class Declarations(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.active = None
        self.rows = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        name = a.get('id') or ''
        classes = (a.get('class') or '').split()
        if self.active is None and name and ('decl' in classes or name == target):
            self.active = {'name': name, 'text': [], 'references_target': False, 'depth': len(self.stack)}
        if self.active is not None and tag == 'a':
            href = a.get('href') or ''
            if unquote(urlsplit(href).fragment) == target:
                self.active['references_target'] = True
        if tag not in void_tags:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in void_tags:
            self.handle_endtag(tag)

    def handle_data(self, data):
        if self.active is not None:
            self.active['text'].append(data)

    def handle_endtag(self, tag):
        if tag not in self.stack:
            return
        while self.stack.pop() != tag:
            pass
        row = self.active
        if row is not None and len(self.stack) <= row['depth']:
            if row['references_target'] or row['name'] == target:
                self.rows.append({'name': row['name'], 'rendered_text': ' '.join(''.join(row['text']).split())})
            self.active = None

# Check declaration boundaries, cross-module links, and a near-collision.
def block(name, fragment):
    return f'<div class="decl" id="{name}"><span>theorem {name} </span><a href="../Module.html#{fragment}">A</a></div>'
probe = Declarations()
probe.feed(block('First', target + 'Aux') + block('Second', target) + block('Third', 'Other'))
probe.close()
assert probe.rows == [{'name': 'Second', 'rendered_text': 'theorem Second A'}]

start = time.monotonic()
limit = params['max_seconds']
seen = scanned = nbytes = oversized = errors = 0
hits = []
stop = None
walk_errors = []
for folder, dirs, files in os.walk('.', onerror=lambda e: walk_errors.append(str(e)), followlinks=False):
    dirs[:] = sorted(d for d in dirs if not (Path(folder) / d).is_symlink())
    for f in sorted(files):
        if time.monotonic() - start >= limit:
            stop = 'time limit'
            break
        p = Path(folder) / f
        if p.suffix.lower() not in {'.htm', '.html'} or p.is_symlink():
            continue
        seen += 1
        if seen > params['max_files']:
            stop = 'file count limit'
            break
        try:
            if not p.is_file():
                continue
            size = p.stat().st_size
            if size > params['max_file_bytes']:
                oversized += 1
                continue
            if nbytes + size > params['max_total_bytes']:
                stop = 'total byte limit'
                break
            data = p.read_bytes()
            nbytes += len(data)
            if target.encode() in data or b'%' in data or b'&#' in data:
                parser = Declarations()
                parser.feed(data.decode('utf-8', errors='replace'))
                parser.close()
                for row in parser.rows:
                    name = row['name']
                    kind = 'target' if name == target else 'stated_conjecture' if name == main_name else 'referring_declaration'
                    text = row['rendered_text']
                    hits.append({'file': str(p), 'kind': kind, 'name': name, 'text': text[:6000], 'text_truncated': len(text) > 6000})
                    if len(hits) >= params['max_hits']:
                        stop = 'hit limit'
                        break
            scanned += 1
        except (OSError, ValueError) as e:
            errors += 1
        if stop:
            break
    if stop or time.monotonic() - start >= limit:
        stop = stop or 'time limit'
        break

result = {'summary': f'Inspected {scanned} HTML files and retained {len(hits)} declaration records. A rendered statement is a lead for proof checking.', 'sanity_check': 'passed', 'limits': params, 'stop_reason': stop or 'directory walk finished', 'html_files_encountered': seen, 'files_inspected': scanned, 'bytes_read': nbytes, 'oversized_skipped': oversized, 'file_errors': errors, 'directory_errors': walk_errors[:10], 'records': hits, 'formal_verdict': 'undetermined'}
with open('result.json', 'w') as out:
    json.dump(result, out, ensure_ascii=False)
