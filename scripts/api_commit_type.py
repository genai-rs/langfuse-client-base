#!/usr/bin/env python3
"""Choose the conventional-commit type of a generated-client update.

Reads the public-API report of migration/compare_public_api.py (written by
scripts/check_public_api.sh) for the regenerated tree against its base commit,
and prints ``feat!``, ``feat`` or ``chore``. release-plz bumps the version from
commit types, so this decides whether the update ships as a breaking release.

The mapping matches the one genai-rs/openai-client-base derives from its spec
report:

``feat!``
    Something public was removed or changed: a model export, a function or
    its signature (which covers new required constructor arguments), a struct
    field or its type (e.g. ``Option<T>`` -> ``T``), an enum variant or its
    payload, a trait impl, or a derive.
``feat``
    Only additions (new models, functions, optional or required fields, enum
    variants, trait impls), serde attribute changes, or other changes to the
    generated sources.
``chore``
    No generated source changed (e.g. only openapi.yml or docs/).

Known gap, shared with openai-client-base: the generated structs have public
fields and enums are not ``#[non_exhaustive]``, so a new field (struct
literals) or a new enum variant (exhaustive ``match``) can strictly break
downstream code. Those count as ``feat``, as the release history did.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def _derive_set(value) -> set[str]:
    if value is None:
        return set()
    if isinstance(value, str):
        value = value.replace("#[derive(", "").replace(")]", "").split(",")
    return {item.strip() for item in value if item and item.strip()}


def breaking_reasons(report: dict) -> list[str]:
    reasons = []
    for name in report.get("model_exports_removed", []):
        reasons.append(f"model removed: {name}")
    for fn in report.get("public_functions_removed_or_signature_changed", []):
        reasons.append(f"function removed or signature changed: {fn['file']}::{fn['name']}")
    for change in report.get("public_model_field_changes", []):
        if change.get("registry") is not None:
            what = "removed" if change.get("current") is None else "type changed"
            reasons.append(f"field {what}: {change['model']}.{change['field']}")
    for change in report.get("public_enum_variant_changes", []):
        for variant in change.get("removed", []):
            reasons.append(f"enum variant removed: {change['enum']}::{variant}")
    for change in report.get("public_enum_variant_payload_changes", []):
        reasons.append(f"enum variant payload changed: {change['enum']}::{change['variant']}")
    for change in report.get("public_trait_impl_changes", []):
        for impl in change.get("removed", []):
            reasons.append(f"trait impl removed: {change['type']}: {impl}")
    for change in report.get("public_derive_changes", []):
        removed = _derive_set(change.get("registry")) - _derive_set(change.get("current"))
        if change.get("registry") is not None and (change.get("current") is None or removed):
            reasons.append(f"derive removed: {change['type']}: {', '.join(sorted(removed)) or 'all'}")
    return reasons


def has_changes(report: dict) -> bool:
    if any(report.get("counts", {}).values()):
        return True
    return any(
        report.get(key)
        for key in ("source_files_added", "source_files_removed", "source_files_modified")
    )


def commit_type(report: dict) -> str:
    if breaking_reasons(report):
        return "feat!"
    if has_changes(report):
        return "feat"
    return "chore"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(f"usage: {argv[0]} <public-api-diff.json>", file=sys.stderr)
        return 2
    report = json.loads(Path(argv[1]).read_text())
    kind = commit_type(report)
    for reason in breaking_reasons(report):
        print(f"breaking: {reason}", file=sys.stderr)
    print(f"commit type: {kind}", file=sys.stderr)
    print(kind)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
