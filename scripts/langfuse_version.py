#!/usr/bin/env python3
"""Track the Langfuse version the client was generated from.

The crate keeps its own semver; the Langfuse version rides along as semver
build metadata, e.g. ``0.27.0+langfuse.4.94.0``. Cargo ignores build metadata
when resolving versions, so it is informational only.

Two steps, at two moments:

``record``
    Run by client generation when the upstream spec changes. Fetches the
    version Langfuse Cloud reports and stores it in Cargo.toml under
    ``[package.metadata.langfuse]``. The package version is left alone.

``stamp``
    Run on the release-plz release PR. Rewrites ``[package] version`` to
    ``<release-plz version>+langfuse.<recorded version>`` and updates the new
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
import json
import re
import sys
import tomllib
import urllib.request
from pathlib import Path

HEALTH_URL = "https://cloud.langfuse.com/api/public/health"
METADATA_SECTION = "[package.metadata.langfuse]"
# Build metadata identifiers allow [0-9A-Za-z-]; Langfuse reports plain X.Y.Z.
LANGFUSE_VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
SECTION_RE = re.compile(r"^\[.*\]\s*$", re.MULTILINE)


def _validate(version: str) -> str:
    if not LANGFUSE_VERSION_RE.match(version):
        raise ValueError(f"unexpected Langfuse version: {version!r}")
    return version


def fetch_langfuse_version(url: str = HEALTH_URL) -> str:
    request = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return _validate(json.load(response)["version"])


def recorded_version(cargo_text: str) -> str | None:
    data = tomllib.loads(cargo_text)
    value = data.get("package", {}).get("metadata", {}).get("langfuse", {}).get("version")
    return _validate(value) if value is not None else None


def _section_span(text: str, header: str) -> tuple[int, int] | None:
    """Return the (start, end) of a section's body, after its header line."""
    match = re.search(rf"^{re.escape(header)}\s*$", text, re.MULTILINE)
    if match is None:
        return None
    start = match.end()
    following = SECTION_RE.search(text, start)
    return start, following.start() if following else len(text)


def _replace_version_line(text: str, header: str, version: str) -> str:
    span = _section_span(text, header)
    if span is None:
        raise ValueError(f"{header} not found")
    start, end = span
    body, count = re.subn(
        r'^version\s*=\s*"[^"]*"',
        f'version = "{version}"',
        text[start:end],
        count=1,
        flags=re.MULTILINE,
    )
    if count != 1:
        raise ValueError(f"no version key in {header}")
    return text[:start] + body + text[end:]


def record(cargo_text: str, langfuse_version: str) -> str:
    _validate(langfuse_version)
    if _section_span(cargo_text, METADATA_SECTION) is None:
        block = (
            "\n# The Langfuse version the client was last generated from; written by\n"
            "# scripts/langfuse_version.py and added to release versions as\n"
            "# build metadata (+langfuse.X.Y.Z).\n"
            f'{METADATA_SECTION}\nversion = "{langfuse_version}"\n'
        )
        result = cargo_text.rstrip("\n") + "\n" + block
    else:
        result = _replace_version_line(cargo_text, METADATA_SECTION, langfuse_version)
    assert recorded_version(result) == langfuse_version
    return result


def stamped_version(cargo_text: str) -> tuple[str, str] | None:
    """Return (current, stamped) package versions, or None if nothing is recorded."""
    langfuse = recorded_version(cargo_text)
    if langfuse is None:
        return None
    current = tomllib.loads(cargo_text)["package"]["version"]
    base = current.split("+", 1)[0]
    return current, f"{base}+langfuse.{langfuse}"


def stamp_cargo(cargo_text: str) -> str:
    versions = stamped_version(cargo_text)
    if versions is None:
        return cargo_text
    _, new = versions
    result = _replace_version_line(cargo_text, "[package]", new)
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


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)

    rec = sub.add_parser("record", help="store the current Langfuse version")
    rec.add_argument("--cargo", type=Path, required=True)
    rec.add_argument("--health-url", default=HEALTH_URL)
    rec.add_argument(
        "--if-missing",
        action="store_true",
        help="only record when no version is recorded yet",
    )

    st = sub.add_parser("stamp", help="add the recorded version as build metadata")
    st.add_argument("--cargo", type=Path, required=True)
    st.add_argument("--changelog", type=Path)

    args = parser.parse_args(argv)
    cargo_text = args.cargo.read_text()

    if args.command == "record":
        if args.if_missing and recorded_version(cargo_text) is not None:
            print(f"Langfuse version already recorded: {recorded_version(cargo_text)}")
            return 0
        version = fetch_langfuse_version(args.health_url)
        args.cargo.write_text(record(cargo_text, version))
        print(f"Recorded Langfuse version {version}")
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
