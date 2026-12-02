# MathResearchLab experiment 0c484b23-3f23-43cf-8e92-66fd02ae3550
# Recover the defining Lean module from a source-distribution archive
# sha256(code) = 461d0ffcf628697c2175f9c9237c8b8c0cd561bcc06c2c331c1b448e54152755
# parameters: {"max_directory_entries": 20000, "max_archives": 32}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import gzip
import hashlib
import io
import json
import os
import stat
import tarfile
import time
from pathlib import Path, PurePosixPath

params = json.load(open(os.environ['MRL_PARAMS']))
target = ('OMAStatements', 'S_oeis_a000225.lean')
expanded_limit = 32 * 1024 * 1024
source_limit = 256 * 1024
member_limit = 40000
deadline = time.monotonic() + 65


def scan_tar(data):
    hits = []
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:') as archive:
        for index, member in enumerate(archive):
            if index >= member_limit or time.monotonic() >= deadline:
                return hits, 'member or time limit'
            parts = PurePosixPath(member.name).parts
            if parts[-2:] != target or not member.isfile():
                continue
            hit = {'member': member.name, 'bytes': member.size}
            hits.append(hit)
            if member.size > source_limit:
                hit['status'] = 'source size limit'
                continue
            raw = archive.extractfile(member).read(source_limit + 1)
            if len(raw) != member.size:
                hit['status'] = 'source length mismatch'
                continue
            hit['sha256'] = hashlib.sha256(raw).hexdigest()
            try:
                hit['source'] = raw.decode('utf-8')
                hit['status'] = 'source recovered'
            except UnicodeDecodeError:
                hit['status'] = 'invalid UTF-8'
            if len(hits) >= 4:
                return hits, 'matching member limit'
    return hits, 'complete'


# Check the archive reader, including rejection of a same-name module in another directory.
fixture = io.BytesIO()
with tarfile.open(fileobj=fixture, mode='w') as archive:
    for directory in ['Other', target[0]]:
        member = tarfile.TarInfo('release/' + directory + '/' + target[1])
        content = b'-- archive reader fixture\n'
        member.size = len(content)
        archive.addfile(member, io.BytesIO(content))
fixture_hits, fixture_status = scan_tar(fixture.getvalue())
assert fixture_status == 'complete' and len(fixture_hits) == 1
assert fixture_hits[0]['source'].encode() == content

max_entries = max(1, min(int(params['max_directory_entries']), 30000))
max_archives = max(1, min(int(params['max_archives']), 64))
stack = [Path('.')]
entries = 0
archive_reports = []
walk_errors = []
stop = 'directory traversal complete'
while stack:
    if entries >= max_entries or len(archive_reports) >= max_archives or time.monotonic() >= deadline:
        stop = 'entry, archive, or time limit'
        break
    directory = stack.pop()
    try:
        with os.scandir(directory) as children:
            for child in children:
                if entries >= max_entries or len(archive_reports) >= max_archives or time.monotonic() >= deadline:
                    stop = 'entry, archive, or time limit'
                    break
                entries += 1
                if child.is_dir(follow_symlinks=False):
                    stack.append(Path(child.path))
                    continue
                if not child.name.lower().endswith(('.tar', '.tar.gz', '.tgz')):
                    continue
                if not stat.S_ISREG(child.stat(follow_symlinks=False).st_mode):
                    continue
                report = {'archive': child.path}
                archive_reports.append(report)
                try:
                    if child.stat(follow_symlinks=False).st_size > expanded_limit:
                        report['status'] = 'archive file size limit'
                        continue
                    opener = open if child.name.lower().endswith('.tar') else gzip.open
                    with opener(child.path, 'rb') as stream:
                        data = stream.read(expanded_limit + 1)
                    if len(data) > expanded_limit:
                        report['status'] = 'expanded size limit'
                        continue
                    report['hits'], report['status'] = scan_tar(data)
                except (OSError, EOFError, ValueError, tarfile.TarError) as error:
                    report['status'] = 'archive read error'
                    report['error'] = str(error)
                if any(hit.get('status') == 'source recovered' for hit in report.get('hits', [])):
                    stop = 'recovered a candidate source snapshot'
                    break
    except OSError as error:
        walk_errors.append({'directory': str(directory), 'error': str(error)})
    if stop != 'directory traversal complete':
        break

result = {'summary': stop, 'directory_entries_examined': entries, 'archives': archive_reports, 'walk_errors': walk_errors, 'sanity_check': 'archive fixture passed', 'limits': {'directory_entries': max_entries, 'archives': max_archives, 'archive_bytes': expanded_limit, 'expanded_bytes_per_archive': expanded_limit, 'members_per_archive': member_limit, 'bytes_per_source': source_limit, 'matching_members_per_archive': 4, 'soft_seconds': 65}, 'formal_verdict': 'unchecked'}
with open('result.json', 'w') as output:
    json.dump(result, output, ensure_ascii=False)
