#!/usr/bin/env python3
"""Check changed submission folders for required fields; does not approve entries."""

import argparse
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "registered team name:",
    "team leader:",
    "members:",
    "problem id and title:",
    "approved track:",
    "## summary",
    "## solution and key features",
    "## technologies",
    "## ai, open-source, and data disclosure",
    "## project links",
    "project repository:",
    "live demo:",
    "demo video:",
    "## running or viewing the demo",
    "## contributions and limitations",
)
PLACEHOLDER = re.compile(r"\[(?:team name|name|@github username|approved id and title|track|describe|list|public or reviewer-accessible url|url or \"not available\"|provide|project title)[^\]]*\]", re.I)


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    args = parser.parse_args()

    result = subprocess.run(
        ["git", "diff", "--name-status", f"{args.base}...{args.head}"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    submission_files: set[PurePosixPath] = set()
    for line in result.stdout.splitlines():
        status, *paths = line.split("\t")
        for raw_path in paths:
            path = PurePosixPath(raw_path)
            if path.parts and path.parts[0] == "submissions" and path.name == "README.md":
                submission_files.add(path)
            if status.startswith("R") and len(paths) == 2:
                path = PurePosixPath(paths[-1])
                if path.parts and path.parts[0] == "submissions" and path.name == "README.md":
                    submission_files.add(path)

    errors: list[str] = []
    for relative in sorted(submission_files):
        file_path = ROOT.joinpath(*relative.parts)
        if not file_path.is_file():
            continue
        content = file_path.read_text(encoding="utf-8")
        lowered = content.lower()
        missing = [field for field in REQUIRED if field not in lowered]
        if missing:
            errors.append(f"{relative}: missing required fields/sections: {', '.join(missing)}")
        if PLACEHOLDER.search(content):
            errors.append(f"{relative}: replace template placeholders before submitting")
        team_dir = relative.parent.name
        if not team_dir or team_dir in {".", ".."}:
            errors.append(f"{relative}: submission must be inside a named team directory")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Validated {len(submission_files)} changed submission record(s); organizer review is still required.")


if __name__ == "__main__":
    main()
