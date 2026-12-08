import importlib.util
from pathlib import Path
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "langfuse_version", ROOT / "scripts/langfuse_version.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

CARGO = """[package]
name = "langfuse-client-base"
version = "0.26.1"
edition = "2021"

[package.metadata.docs.rs]
features = ["rustls"]

[dependencies]
serde = "1"
"""

CHANGELOG = """# Changelog

## [Unreleased]

## [0.27.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.26.1...v0.27.0) - 2026-12-08

### Added

- something

## [0.26.1](https://github.com/genai-rs/langfuse-client-base/compare/v0.26.0...v0.26.1) - 2026-11-19
"""


class RecordTests(unittest.TestCase):
    def test_adds_section_and_keeps_package_version(self):
        result = MODULE.record(CARGO, "4.94.0", "20261207")
        data = tomllib.loads(result)
        self.assertEqual(data["package"]["metadata"]["langfuse"]["version"], "4.94.0")
        self.assertEqual(data["package"]["version"], "0.26.1")
        self.assertEqual(data["dependencies"], {"serde": "1"})

    def test_updates_existing_section(self):
        once = MODULE.record(CARGO, "4.94.0", "20261207")
        twice = MODULE.record(once, "4.95.1", "20261207")
        self.assertEqual(MODULE.recorded(twice), ("4.95.1", "20261207"))
        self.assertEqual(twice.count(MODULE.METADATA_SECTION), 1)

    def test_rejects_unexpected_dates(self):
        for bad in ["", "2026-12-07", "20261307", "2026120"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                MODULE.record(CARGO, "4.94.0", bad)

    def test_reads_version_from_health_response(self):
        health = '{"status":"OK","version":"4.94.0"}'
        self.assertEqual(MODULE.version_from_health(health), "4.94.0")
        with self.assertRaises(ValueError):
            MODULE.version_from_health('{"status":"OK","version":"v4"}')

    def test_rejects_unexpected_versions(self):
        for bad in ["", "v4.94.0", "4.94", "4.94.0-rc.1", "4.94.0\nx"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                MODULE.record(CARGO, bad, "20261207")

    def test_repository_cargo_toml_is_supported(self):
        cargo = (ROOT / "Cargo.toml").read_text()
        result = MODULE.stamp_cargo(MODULE.record(cargo, "4.94.0", "20261207"))
        version = tomllib.loads(result)["package"]["version"]
        self.assertRegex(version, r"^\d+\.\d+\.\d+\+langfuse\.4\.94\.0\.20261207$")


class StampTests(unittest.TestCase):
    def test_without_recorded_version_nothing_changes(self):
        self.assertIsNone(MODULE.stamped_version(CARGO))
        self.assertEqual(MODULE.stamp_cargo(CARGO), CARGO)

    def test_adds_build_metadata_to_release_version(self):
        cargo = MODULE.record(CARGO, "4.94.0", "20261207").replace('"0.26.1"', '"0.27.0"')
        result = MODULE.stamp_cargo(cargo)
        self.assertEqual(tomllib.loads(result)["package"]["version"], "0.27.0+langfuse.4.94.0.20261207")
        # Only the [package] version changes.
        self.assertEqual(MODULE.recorded(result), ("4.94.0", "20261207"))
        self.assertIn('features = ["rustls"]', result)

    def test_replaces_previous_build_metadata(self):
        # After a release, main carries the old metadata; release-plz keeps it
        # on bump, so the release PR must swap in the newly recorded version.
        cargo = MODULE.record(CARGO, "4.95.0", "20261209").replace(
            '"0.26.1"', '"0.26.2+langfuse.4.94.0.20261207"'
        )
        result = MODULE.stamp_cargo(cargo)
        self.assertEqual(
            tomllib.loads(result)["package"]["version"], "0.26.2+langfuse.4.95.0.20261209"
        )

    def test_is_idempotent(self):
        cargo = MODULE.stamp_cargo(MODULE.record(CARGO, "4.94.0", "20261207"))
        self.assertEqual(MODULE.stamp_cargo(cargo), cargo)

    def test_changelog_entry_and_link_follow_the_stamped_version(self):
        result = MODULE.stamp_changelog(CHANGELOG, "0.27.0+langfuse.4.94.0")
        self.assertIn(
            "## [0.27.0+langfuse.4.94.0](https://github.com/genai-rs/langfuse-client-base"
            "/compare/v0.26.1...v0.27.0+langfuse.4.94.0) - 2026-12-08",
            result,
        )
        # Older entries are untouched, and re-stamping is a no-op.
        self.assertIn("compare/v0.26.0...v0.26.1) - 2026-11-19", result)
        self.assertEqual(MODULE.stamp_changelog(result, "0.27.0+langfuse.4.94.0"), result)

    def test_changelog_restamp_replaces_old_metadata(self):
        once = MODULE.stamp_changelog(CHANGELOG, "0.27.0+langfuse.4.94.0")
        twice = MODULE.stamp_changelog(once, "0.27.0+langfuse.4.95.0")
        self.assertIn("## [0.27.0+langfuse.4.95.0](", twice)
        self.assertIn("...v0.27.0+langfuse.4.95.0)", twice)
        self.assertNotIn("4.94.0", twice)



class ReleasePrTextTests(unittest.TestCase):
    BODY = (
        "## langfuse-client-base 0.27.0+langfuse.4.94.0.20261207 → 0.27.1+langfuse.4.94.0.20261207\n"
        "[since v0.27.0+langfuse.4.94.0.20261207](https://x/compare/v0.27.0+langfuse.4.94.0.20261207...HEAD)\n"
        "## [0.27.1+langfuse.4.94.0.20261207](https://x/compare/v0.27.0+langfuse.4.94.0.20261207"
        "...v0.27.1+langfuse.4.94.0.20261207) - 2026-12-09\n"
    )

    def test_old_metadata_is_replaced_in_title_and_body(self):
        new = "0.27.1+langfuse.4.95.0.20261209"
        title, body = MODULE.release_pr_text(
            "chore: release version 0.27.1+langfuse.4.94.0.20261207", self.BODY, new
        )
        self.assertEqual(title, f"chore: release version {new}")
        self.assertIn(f"→ {new}\n", body)
        self.assertIn(f"## [{new}](", body)
        self.assertIn(f"...v{new})", body)
        # The previous release keeps its own metadata.
        self.assertEqual(body.count("0.27.0+langfuse.4.94.0.20261207"), 4)

    def test_plain_version_gets_metadata_but_not_inside_other_versions(self):
        new = "0.27.0+langfuse.4.94.0.20261207"
        body = "0.26.1 → 0.27.0\n[0.27.0](https://x/compare/v0.26.1...v0.27.0)\n10.27.0 0.27.0.1 0.27.0+x\n"
        title, result = MODULE.release_pr_text("chore: release version 0.27.0", body, new)
        self.assertEqual(title, f"chore: release version {new}")
        self.assertIn(f"0.26.1 → {new}\n", result)
        self.assertIn(f"...v{new})", result)
        self.assertIn("10.27.0 0.27.0.1 0.27.0+x", result)

    def test_unchanged_when_already_stamped_or_another_version(self):
        stamped = "chore: release version 0.27.0+langfuse.4.94.0.20261207"
        self.assertEqual(
            MODULE.release_pr_text(stamped, "b", "0.27.0+langfuse.4.94.0.20261207"), (stamped, "b")
        )
        other = "chore: release version 0.28.0"
        self.assertEqual(MODULE.release_pr_text(other, "b", "0.27.0+langfuse.4.94.0.20261207"), (other, "b"))
        self.assertEqual(MODULE.release_pr_text("chore: deps", "b", "0.27.0+x"), ("chore: deps", "b"))

    def test_workflow_updates_the_release_pr_text(self):
        workflow = (ROOT / ".github/workflows/release-version-metadata.yml").read_text()
        self.assertIn("langfuse_version.py pr-text", workflow)
        self.assertIn("permission-pull-requests: write", workflow)


if __name__ == "__main__":
    unittest.main()
