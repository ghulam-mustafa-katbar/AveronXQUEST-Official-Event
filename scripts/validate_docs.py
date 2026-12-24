#!/usr/bin/env python3
"""Validate local Markdown links and the published proposed problem catalog."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
PROBLEM_ID = re.compile(r"^## (AXQ-\d{2}) — ", re.MULTILINE)
PROBLEM_FIELDS = (
    "**Category:**",
    "**Background:**",
    "**Problem description:**",
    "**Real-world challenge:**",
    "**Expected MVP:**",
    "**Technical requirements:**",
    "**Suggested technologies:**",
    "**Evaluation focus:**",
    "**Scope limitations:**",
    "**Potential impact:**",
)
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)
HTML_ID = re.compile(r"""<a\s+(?:[^>]*?\s)?id=["']([^"']+)["']""", re.IGNORECASE)
INLINE_MARKUP = re.compile(r"`([^`]*)`|!\[([^\]]*)\]\([^)]*\)|\[([^\]]+)\]\([^)]*\)|<[^>]+>")


def heading_anchor(title: str) -> str:
    title = INLINE_MARKUP.sub(lambda match: next((part for part in match.groups() if part is not None), ""), title)
    title = title.replace("&", "")
    title = re.sub(r"[^\w\- ]", "", title.lower(), flags=re.UNICODE)
    return re.sub(r"\s", "-", title.strip())


def document_anchors(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    anchors = set(HTML_ID.findall(text))
    used: dict[str, int] = {}
    for heading in HEADING.findall(text):
        base = heading_anchor(heading)
        count = used.get(base, 0)
        used[base] = count + 1
        anchors.add(base if count == 0 else f"{base}-{count}")
    return anchors


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    markdown_files = sorted(ROOT.rglob("*.md"))
    problems = (ROOT / "HACKATHON/PROBLEM_STATEMENTS.md").read_text(encoding="utf-8")
    identifiers = PROBLEM_ID.findall(problems)
    expected = [f"AXQ-{number:02}" for number in range(1, 21)]
    if identifiers != expected:
        fail(f"Expected the 20 uniquely ordered proposed problem IDs; found {identifiers}")
    sections = re.split(r"^## AXQ-\d{2} — .+$", problems, flags=re.MULTILINE)[1:]
    for identifier, section in zip(identifiers, sections):
        missing = [field for field in PROBLEM_FIELDS if field not in section]
        if missing:
            fail(f"{identifier} is missing required fields: {', '.join(missing)}")

    errors: list[str] = []
    for document in markdown_files:
        text = document.read_text(encoding="utf-8")
        for raw_target in MARKDOWN_LINK.findall(text):
            target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("//"):
                continue
            local_path = unquote(parsed.path) if parsed.path else document.name
            resolved = (document.parent / local_path).resolve()
            if not resolved.is_relative_to(ROOT):
                errors.append(f"{document.relative_to(ROOT)}: link escapes repository: {target}")
            elif not resolved.exists():
                errors.append(f"{document.relative_to(ROOT)}: missing link target: {target}")
            elif parsed.fragment and unquote(parsed.fragment) not in document_anchors(resolved):
                errors.append(
                    f"{document.relative_to(ROOT)}: missing anchor #{parsed.fragment} in {local_path}"
                )

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Validated {len(markdown_files)} Markdown files and {len(identifiers)} proposed problem IDs.")


if __name__ == "__main__":
    main()
