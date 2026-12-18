#!/usr/bin/env python3
"""Render a self-contained proof-job prompt from a JSON packet. Makes no API calls."""
import argparse
import json
import re
from pathlib import Path


def render(job):
    for key in ("id", "source_url", "source_locator", "statement", "definitions",
                "plan", "success", "checkpoint"):
        if not isinstance(job.get(key), str) or not job[key].strip():
            raise ValueError(f"missing nonempty field: {key}")
    if not re.fullmatch("[a-z0-9-]+", job["id"]):
        raise ValueError("id must use lowercase letters, digits, or dashes")
    if not job["source_url"].startswith("https://"):
        raise ValueError("source_url must identify the primary HTTPS source")
    known = job.get("known_checks")
    if not isinstance(known, list) or not all(isinstance(x, str) and x.strip() for x in known):
        raise ValueError("known_checks must be a list of nonempty strings")
    if len(job["statement"]) < 35 or len(job["definitions"]) < 30:
        raise ValueError("include the mathematical claim and definitions, not merely links")
    facts = "\n".join("- " + x for x in known) or "- No established baseline supplied."
    return f"""PROOF JOB: {job['id']}
Primary source for provenance: {job['source_url']} ({job['source_locator']}).
The required source material is below. Use tools only if actually provided.
Never fabricate a tool result or assume the URL has been opened.

Exact statement
{job['statement']}

Definitions and conventions
{job['definitions']}

Known results and checks; do not repeat these as novel
{facts}

Concrete proof or disproof route
{job['plan']}

Success criterion
{job['success']}

Resume checkpoint and rejected paths
{job['checkpoint']}

Leave enough room to return one self-contained record:
STATUS: PROOF / COUNTEREXAMPLE / PARTIAL / BLOCKED.
STATEMENT: The exact scope established.
CERTIFICATE: Full derivation or independently replayable witness; if partial,
give only verified lemmas or exact computations and state the gap.
NEXT: The next exact statement, file, or branch needed and any unprocessed work.
Save checkpoints between milestones if the runner supports files; otherwise
include sufficient checkpoint material in this output.
Finite checks do not constitute a full proof without a proved finite reduction.
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("definition", type=Path)
    opts = parser.parse_args()
    try:
        print(render(json.loads(opts.definition.read_text())), end="")
    except (OSError, ValueError) as exc:
        parser.exit(2, f"invalid proof job: {exc}\n")


if __name__ == "__main__":
    main()
