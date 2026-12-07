import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "api_commit_type", ROOT / "scripts/api_commit_type.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def report(**fields):
    base = {
        "source_files_added": [],
        "source_files_removed": [],
        "source_files_modified": [],
        "model_exports_added": [],
        "model_exports_removed": [],
        "public_functions_added_or_signature_changed": [],
        "public_functions_removed_or_signature_changed": [],
        "public_model_field_changes": [],
        "public_enum_variant_changes": [],
        "public_derive_changes": [],
        "serde_field_attribute_changes": [],
        "public_enum_variant_payload_changes": [],
        "public_trait_impl_changes": [],
    }
    base.update(fields)
    base["counts"] = {
        key: len(value)
        for key, value in base.items()
        if isinstance(value, list) and not key.startswith("source_files")
    }
    return base


class CommitTypeTests(unittest.TestCase):
    def test_no_source_change_is_chore(self):
        self.assertEqual(MODULE.commit_type(report()), "chore")

    def test_additions_are_feat(self):
        cases = {
            "model": report(model_exports_added=["NewModel"]),
            "function": report(
                public_functions_added_or_signature_changed=[
                    {"file": "apis/x.rs", "name": "list", "signature": "pub fn list()"}
                ]
            ),
            "optional field": report(
                public_model_field_changes=[
                    {"model": "Trace", "field": "tags", "registry": None,
                     "current": "Option<Vec<String>>"}
                ]
            ),
            "enum variant": report(
                public_enum_variant_changes=[
                    {"enum": "Level", "added": ["Trace"], "removed": []}
                ]
            ),
            "trait impl": report(
                public_trait_impl_changes=[
                    {"type": "Trace", "added": ["impl From<X> for Trace"], "removed": []}
                ]
            ),
            "derive added": report(
                public_derive_changes=[
                    {"type": "Trace", "registry": ["Clone"], "current": ["Clone", "Default"]}
                ]
            ),
            "serde attribute": report(
                serde_field_attribute_changes=[
                    {"model": "Trace", "field": "id", "registry": "a", "current": "b"}
                ]
            ),
            "docs-only source change": report(source_files_modified=["models/trace.rs"]),
        }
        for name, case in cases.items():
            with self.subTest(name):
                self.assertEqual(MODULE.commit_type(case), "feat")

    def test_removals_and_changes_are_breaking(self):
        cases = {
            "model removed": report(model_exports_removed=["OldModel"]),
            "function removed or changed": report(
                public_functions_removed_or_signature_changed=[
                    {"file": "models/trace.rs", "name": "new", "signature": "pub fn new(id: String)"}
                ]
            ),
            "field removed": report(
                public_model_field_changes=[
                    {"model": "Trace", "field": "id", "registry": "String", "current": None}
                ]
            ),
            "field type changed": report(
                public_model_field_changes=[
                    {"model": "Trace", "field": "id", "registry": "Option<String>",
                     "current": "String"}
                ]
            ),
            "enum variant removed": report(
                public_enum_variant_changes=[
                    {"enum": "Level", "added": [], "removed": ["Debug"]}
                ]
            ),
            "variant payload changed": report(
                public_enum_variant_payload_changes=[
                    {"enum": "Body", "variant": "Text", "registry": "(String)",
                     "current": "(Box<String>)"}
                ]
            ),
            "trait impl removed": report(
                public_trait_impl_changes=[
                    {"type": "Trace", "added": [], "removed": ["impl From<X> for Trace"]}
                ]
            ),
            "derive removed": report(
                public_derive_changes=[
                    {"type": "Trace", "registry": ["Clone", "Default"], "current": ["Clone"]}
                ]
            ),
            "type removed with its derives": report(
                public_derive_changes=[
                    {"type": "Trace", "registry": ["Clone"], "current": None}
                ]
            ),
        }
        for name, case in cases.items():
            with self.subTest(name):
                self.assertEqual(MODULE.commit_type(case), "feat!")
                self.assertTrue(MODULE.breaking_reasons(case))

    def test_breaking_wins_over_additions(self):
        case = report(
            model_exports_added=["NewModel"], model_exports_removed=["OldModel"]
        )
        self.assertEqual(MODULE.commit_type(case), "feat!")


if __name__ == "__main__":
    unittest.main()
