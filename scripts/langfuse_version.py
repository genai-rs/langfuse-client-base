#!/usr/bin/env python3
"""Track the Langfuse version the client was generated from.

The crate keeps its own semver; the Langfuse version and the date the spec
was taken ride along as semver build metadata, e.g.
``0.27.0+langfuse.4.94.0.20261207``. Cargo ignores build metadata when
resolving versions, so it is informational only. The same
``+<upstream>.<version>.<YYYYMMDD>`` shape is used by the other genai-rs
generated clients.

Two steps, at two moments:

``record``
    Run by client generation when the upstream spec changes. Stores the
    version Langfuse Cloud reports (``/api/public/health``) and today's UTC
    date in Cargo.toml under ``[package.metadata.langfuse]``. The package
    version is left alone.

``stamp``
    Run on the release-plz release PR. Rewrites ``[package] version`` to
    ``<release-plz version>+langfuse.<version>.<date>`` and updates the new
    CHANGELOG entry to match.

The metadata must not be stamped on main outside a release PR: release-plz
orders versions including build metadata, so ``0.26.1+langfuse.x`` on main
would look like a manual bump past the published ``0.26.1``, and crates.io
rejects a version that differs from a published one only in build metadata.
Bumping the base version in the generation PR instead would skip release-plz's
own choice of the next version.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
import tomllib
from pathlib import Path

METADATA_SECTION = "[package.metadata.langfuse]"
# Build metadata identifiers allow [0-9A-Za-z-]; Langfuse reports plain X.Y.Z.
LANGFUSE_VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
DATE_RE = re.compile(r"^\d{8}$")
SECTION_RE = re.compile(r"^\[.*\]\s*$", re.MULTILINE)


def _validate(version: str) -> str:
    if not isinstance(version, str) or not LANGFUSE_VERSION_RE.match(version):
        raise ValueError(f"unexpected Langfuse version: {version!r}")
    return version


def _validate_date(date: str) -> str:
    if not isinstance(date, str) or not DATE_RE.match(date):
        raise ValueError(f"unexpected spec date: {date!r}")
    datetime.datetime.strptime(date, "%Y%m%d")
    return date


def version_from_health(health_json: str) -> str:
    return _validate(json.loads(health_json)["version"])


def recorded(cargo_text: str) -> tuple[str, str] | None:
    """Return the recorded (version, date), or None if nothing is recorded."""
    data = tomllib.loads(cargo_text)
    section = data.get("package", {}).get("metadata", {}).get("langfuse")
    if section is None:
        return None
    return _validate(section.get("version")), _validate_date(section.get("spec-date"))


def _section_span(text: str, header: str) -> tuple[int, int] | None:
    """Return the (start, end) of a section's body, after its header line."""
    match = re.search(rf"^{re.escape(header)}\s*$", text, re.MULTILINE)
    if match is None:
        return None
    start = match.end()
    following = SECTION_RE.search(text, start)
    return start, following.start() if following else len(text)


def _replace_key(text: str, header: str, key: str, value: str) -> str:
    span = _section_span(text, header)
    if span is None:
        raise ValueError(f"{header} not found")
    start, end = span
    body, count = re.subn(
        rf'^{re.escape(key)}\s*=\s*"[^"]*"',
        f'{key} = "{value}"',
        text[start:end],
        count=1,
        flags=re.MULTILINE,
    )
    if count != 1:
        raise ValueError(f"no {key} key in {header}")
    return text[:start] + body + text[end:]


def record(cargo_text: str, langfuse_version: str, spec_date: str) -> str:
    _validate(langfuse_version)
    _validate_date(spec_date)
    if _section_span(cargo_text, METADATA_SECTION) is None:
        block = (
            "\n# The Langfuse version and date of the spec the client was last generated\n"
            "# from; written by scripts/langfuse_version.py and added to release versions\n"
            "# as build metadata (+langfuse.<version>.<spec-date>).\n"
            f"{METADATA_SECTION}\n"
            f'version = "{langfuse_version}"\n'
            f'spec-date = "{spec_date}"\n'
        )
        result = cargo_text.rstrip("\n") + "\n" + block
    else:
        result = _replace_key(cargo_text, METADATA_SECTION, "version", langfuse_version)
        result = _replace_key(result, METADATA_SECTION, "spec-date", spec_date)
    assert recorded(result) == (langfuse_version, spec_date)
    return result


def stamped_version(cargo_text: str) -> tuple[str, str] | None:
    """Return (current, stamped) package versions, or None if nothing is recorded."""
    values = recorded(cargo_text)
    if values is None:
        return None
    langfuse, spec_date = values
    current = tomllib.loads(cargo_text)["package"]["version"]
    base = current.split("+", 1)[0]
    return current, f"{base}+langfuse.{langfuse}.{spec_date}"


def stamp_cargo(cargo_text: str) -> str:
    versions = stamped_version(cargo_text)
    if versions is None:
        return cargo_text
    _, new = versions
    result = _replace_key(cargo_text, "[package]", "version", new)
    assert tomllib.loads(result)["package"]["version"] == new
    return result


def stamp_changelog(changelog_text: str, version: str) -> str:
    """Point the newest entry for ``version``'s base at the stamped version.

    release-plz writes ``## [0.27.0](.../compare/v0.26.1...v0.27.0)`` from the
    version it chose; the tag it creates on release is ``v{version}``.
    """
    base = version.split("+", 1)[0]
    header = re.compile(
        rf"^## \[{re.escape(base)}(?:\+[0-9A-Za-z.-]+)?\]\((?P<link>[^)]*)\)",
        re.MULTILINE,
    )
    match = header.search(changelog_text)
    if match is None:
        return changelog_text
    link = re.sub(
        rf"v{re.escape(base)}(?:\+[0-9A-Za-z.-]+)?$", f"v{version}", match["link"]
    )
    replacement = f"## [{version}]({link})"
    return changelog_text[: match.start()] + replacement + changelog_text[match.end():]


RELEASE_TITLE_RE = re.compile(r"release version (?P<version>\S+)\s*$")


def release_pr_text(title: str, body: str, version: str) -> tuple[str, str]:
    """Show the stamped version in the release PR's title and body.

    release-plz names the PR after the version it chose, which carries the
    previous release's build metadata (main keeps it, and release-plz keeps it
    on bump): ``chore: release version 0.27.1+langfuse.4.94.0.20261207``. Only
    that exact version string is replaced, so the previous version in the body
    (``0.27.0+langfuse...``) stays as it is.
    """
    match = RELEASE_TITLE_RE.search(title)
    if match is None:
        return title, body
    chosen = match["version"]
    if chosen.split("+", 1)[0] != version.split("+", 1)[0] or chosen == version:
        return title, body
    # Whole versions only: not 10.27.1, 0.27.1.1 or the base of 0.27.1+meta;
    # a leading `v` (tags) and a following `...` (compare ranges) are fine.
    pattern = re.compile(rf"(?<![0-9.]){re.escape(chosen)}(?![0-9A-Za-z+]|\.[0-9A-Za-z])")
    return pattern.sub(version, title), pattern.sub(version, body or "")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)

    rec = sub.add_parser("record", help="store the current Langfuse version")
    rec.add_argument("--cargo", type=Path, required=True)
    rec.add_argument(
        "--health-json",
        type=Path,
        required=True,
        help="response of Langfuse's /api/public/health",
    )
    rec.add_argument(
        "--date",
        default=datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d"),
        help="spec date as YYYYMMDD (default: today, UTC)",
    )
    rec.add_argument(
        "--if-missing",
        action="store_true",
        help="only record when no version is recorded yet",
    )

    st = sub.add_parser("stamp", help="add the recorded version as build metadata")
    st.add_argument("--cargo", type=Path, required=True)
    st.add_argument("--changelog", type=Path)

    pr = sub.add_parser("pr-text", help="put the stamped version in the release PR's title and body")
    pr.add_argument("--cargo", type=Path, required=True)
    pr.add_argument("--pr-json", type=Path, required=True, help='{"title": ..., "body": ...}')
    pr.add_argument("--output", type=Path, required=True, help="written only when something changes")

    args = parser.parse_args(argv)
    cargo_text = args.cargo.read_text()

    if args.command == "pr-text":
        current = tomllib.loads(cargo_text)["package"]["version"]
        pr_data = json.loads(args.pr_json.read_text())
        title, body = release_pr_text(pr_data["title"], pr_data.get("body") or "", current)
        if (title, body) == (pr_data["title"], pr_data.get("body") or ""):
            print(f"Release PR already shows {current}")
            return 0
        args.output.write_text(json.dumps({"title": title, "body": body}))
        print(f"Release PR title: {title}")
        return 0

    if args.command == "record":
        if args.if_missing and recorded(cargo_text) is not None:
            print("Langfuse version already recorded: %s (%s)" % recorded(cargo_text))
            return 0
        version = version_from_health(args.health_json.read_text())
        args.cargo.write_text(record(cargo_text, version, args.date))
        print(f"Recorded Langfuse version {version} ({args.date})")
        return 0

    versions = stamped_version(cargo_text)
    if versions is None:
        print("No Langfuse version recorded; leaving the version unchanged")
        return 0
    current, new = versions
    if current != new:
        args.cargo.write_text(stamp_cargo(cargo_text))
    if args.changelog is not None and args.changelog.exists():
        changelog = args.changelog.read_text()
        updated = stamp_changelog(changelog, new)
        if updated != changelog:
            args.changelog.write_text(updated)
    print(f"Package version: {current} -> {new}" if current != new else f"Package version: {new}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
