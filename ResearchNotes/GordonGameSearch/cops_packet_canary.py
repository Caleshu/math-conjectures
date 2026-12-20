#!/usr/bin/env python3
"""Read a narrow pinned Git excerpt, comparing COPS to a direct Git read.

Usage: python3 cops_packet_canary.py REPO COMMIT REL_PATH FIRST LAST [COPS_PY]
Stdout: exact source bytes. Stderr: local JSON receipt, not prompt content.
The optional COPS_PY is an absolute path to a reviewed portable installation.
This shadow canary does not alter the existing worker or launch a proof run.
"""
import argparse
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import time


def read_args():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("repo", type=Path)
    p.add_argument("commit")
    p.add_argument("path")
    p.add_argument("first", type=int)
    p.add_argument("last", type=int)
    p.add_argument("cops", type=Path, nargs="?")
    a = p.parse_args()
    path = PurePosixPath(a.path)
    if (not re.fullmatch(r"[0-9a-f]{40}", a.commit)
        or not a.path or path.is_absolute() or ".." in path.parts
        or path.as_posix() != a.path or a.path.startswith("-")
        or ":" in a.path or any(ord(c) < 32 for c in a.path)):
        p.error("use a full lowercase commit ID and a repository-relative path")
    if not 1 <= a.first <= a.last <= 100_000 or a.last - a.first >= 250:
        p.error("use an inclusive window of up to 250 lines")
    if a.cops is not None and not a.cops.is_absolute():
        p.error("pass an absolute COPS script path")
    return a


def exact_window(content, first, last):
    # Git/COPS count LF-delimited physical lines; preserve CR and final
    # unterminated line instead of decoding or using str.splitlines().
    count = content.count(b"\n") + bool(content and not content.endswith(b"\n"))
    if last > count:
        raise ValueError("range extends past end of file")
    lines = content.split(b"\n")
    chunk = b"\n".join(lines[first - 1:last])
    return chunk + (b"\n" if last < len(lines) else b"")


def main():
    a = read_args()
    start = time.monotonic()
    obj = a.commit + ":" + a.path
    repo = a.repo.resolve(strict=True)
    def git(*argv):
        return subprocess.run(["git", *argv], cwd=repo,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              timeout=4, check=True).stdout
    if git("cat-file", "-t", a.commit).strip() != b"commit":
        raise ValueError("COMMIT does not identify a Git commit")
    if git("cat-file", "-t", obj).strip() != b"blob":
        raise ValueError("expected a pinned Git blob")
    size = int(git("cat-file", "-s", obj))
    if size > 512 * 1024:
        raise ValueError("source too large for the initial canary")
    full = git("cat-file", "blob", obj)
    if len(full) != size or b"\0" in full:
        raise ValueError("inconsistent or binary source")
    expected = exact_window(full, a.first, a.last)
    expected.decode("utf-8")
    if len(expected) > 24 * 1024:
        raise ValueError("excerpt exceeds canary byte budget")
    source, reason, cops_ms = "git", "disabled", None
    if a.cops is not None:
        called = time.monotonic()
        try:
            # Running in the repository lets COPS resolve the immutable blob.
            # A temporary HOME avoids inheriting unrelated tool configuration.
            with tempfile.TemporaryDirectory(prefix="lab-cops-canary-") as home:
                from os import environ
                env = {"PATH": environ.get("PATH", "/usr/bin:/bin"),
                       "HOME": home, "GIT_TERMINAL_PROMPT": "0"}
                result = subprocess.run(
                    [sys.executable, str(a.cops), "30", "-r", obj,
                     str(a.first), str(a.last)],
                    cwd=repo, env=env, timeout=4, check=False,
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                if result.returncode == 0 and not result.stderr and result.stdout == expected:
                    source, reason, expected = "cops", "byte_match", result.stdout
                else:
                    reason = "diagnostic_or_mismatch"
        except (OSError, subprocess.TimeoutExpired):
            reason = "unavailable_or_timeout"
        cops_ms = round(1000 * (time.monotonic() - called))
    print(json.dumps({"source": source, "reason": reason, "commit": a.commit,
                      "path": a.path, "first": a.first, "last": a.last,
                      "blob_bytes": size, "excerpt_bytes": len(expected),
                      "cops_ms": cops_ms,
                      "wall_ms": round(1000 * (time.monotonic() - start))}),
          file=sys.stderr)
    sys.stdout.buffer.write(expected)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError) as e:
        # Failure of the baseline returns no partial prompt.
        print(json.dumps({"source": "none", "failure": type(e).__name__}),
              file=sys.stderr)
        raise SystemExit(2) from None
