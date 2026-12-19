import importlib.util
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "prepare_compatible_spec", ROOT / "scripts/prepare_compatible_spec.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class CompatibleSpecTests(unittest.TestCase):
    def setUp(self):
        self.upstream = yaml.safe_load((ROOT / "openapi.yml").read_text())
        self.compatibility = json.loads(MODULE.COMPATIBILITY_FILE.read_text())
        self.result = MODULE.prepare_spec(self.upstream, self.compatibility)

    def test_legacy_operations_keep_their_published_module_and_function(self):
        for path, methods in self.compatibility["paths"].items():
            for method, legacy in methods.items():
                with self.subTest(path=path, method=method):
                    actual = self.result["paths"][path][method]
                    self.assertEqual(actual["operationId"], legacy["operationId"])
                    self.assertEqual(actual["tags"], legacy["tags"])

    def test_every_local_reference_resolves(self):
        def visit(value):
            if isinstance(value, dict):
                # A schema's `properties` map may contain a field literally
                # named "$ref" (e.g. SCIM's ScimGroupMember), whose value is a
                # schema dict, not a reference string.
                ref = value.get("$ref")
                if isinstance(ref, str) and ref.startswith("#/"):
                    target = self.result
                    for part in ref[2:].split("/"):
                        target = target[part.replace("~1", "/").replace("~0", "~")]
                for child in value.values():
                    visit(child)
            elif isinstance(value, list):
                for child in value:
                    visit(child)
        visit(self.result)

    def test_upstream_endpoints_and_model_additions_are_preserved(self):
        path = "/api/public/llm-connections"
        self.assertEqual(self.result["paths"][path], self.upstream["paths"][path])
        self.assertEqual(
            self.result["components"]["schemas"]["CreateScoreRequest"],
            self.upstream["components"]["schemas"]["CreateScoreRequest"],
        )

    def test_current_wire_changes_on_renamed_operations_are_preserved(self):
        path = "/api/public/v3/scores"
        self.upstream["paths"][path]["get"]["description"] = "New upstream docs"
        result = MODULE.prepare_spec(self.upstream, self.compatibility)
        self.assertEqual(result["paths"][path]["get"]["description"], "New upstream docs")

    def test_single_score_request_and_response_variants_survive(self):
        schemas = self.result["components"]["schemas"]
        self.assertIn({"$ref": "#/components/schemas/CreateScoreRequest"},
                      schemas["CreateScoresRequest"]["oneOf"])
        self.assertIn({"$ref": "#/components/schemas/CreateScoreResponse"},
                      schemas["CreateScoresResponse"]["oneOf"])

    def test_const_keyword_is_dropped_but_properties_named_const_are_kept(self):
        self.upstream["components"]["schemas"]["Thing"] = {
            "type": "object",
            "properties": {
                "type": {"type": "string", "const": "thing"},
                "const": {"type": "integer", "const": 1},
            },
            "oneOf": [{"const": "a"}, {"type": "string"}],
        }
        result = MODULE.prepare_spec(self.upstream, self.compatibility)
        thing = result["components"]["schemas"]["Thing"]
        self.assertEqual(thing["properties"]["type"], {"type": "string"})
        self.assertEqual(thing["properties"]["const"], {"type": "integer"})
        self.assertEqual(thing["oneOf"], [{}, {"type": "string"}])
        self.assertEqual(MODULE.strip_const(result), 0)

    def test_preparation_is_idempotent_and_does_not_mutate_input(self):
        original = json.dumps(self.upstream)
        self.assertEqual(MODULE.prepare_spec(self.result, self.compatibility), self.result)
        self.assertEqual(json.dumps(self.upstream), original)

    # Hermetic inputs for the generation script: the repository's Cargo.toml
    # records whatever Langfuse version the last generation saw (and in CI the
    # nightly has just re-recorded it from Langfuse Cloud before this suite
    # runs again), so the test uses its own manifest and a health version that
    # no real Langfuse release reports.
    MOCK_LANGFUSE_VERSION = "0.0.1"
    UNRECORDED_CARGO = '[package]\nname = "langfuse-client-base"\nversion = "0.1.0"\n'

    def run_unchanged_download(self, cargo_text):
        """Run the generation script on an unchanged download, stopping at
        the generator, and return the resulting Cargo.toml."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(ROOT / "scripts", root / "scripts")
            shutil.copyfile(ROOT / "openapi.yml", root / "openapi.yml")
            (root / "Cargo.toml").write_text(cargo_text)
            mock_bin = root / "bin"
            mock_bin.mkdir()
            # Stop at the generator invocation: no generated files or Cargo
            # are needed to demonstrate that unchanged input is composed.
            for name, source in {
                # Serves the unchanged spec, and a health response for the
                # Langfuse version recording.
                "curl": (
                    '#!/bin/sh\n'
                    'while [ $# -gt 0 ]; do\n'
                    '  case "$1" in -o) out="$2"; shift ;; -*) ;; *) url="$1" ;; esac\n'
                    '  shift\n'
                    'done\n'
                    'case "$url" in\n'
                    '  */api/public/health)\n'
                    '    printf \'{"status":"OK","version":"%s"}\\n\' "$MOCK_LANGFUSE_VERSION" > "$out" ;;\n'
                    '  *) cp "$UNCHANGED_SPEC" "$out" ;;\n'
                    'esac\n'
                ),
                "docker": '#!/bin/sh\nexit 42\n',
                "python3": f'#!/bin/sh\nexec {shlex.quote(sys.executable)} "$@"\n',
            }.items():
                executable = mock_bin / name
                executable.write_text(source)
                executable.chmod(0o755)
            result = subprocess.run(
                ["bash", str(root / "scripts/generate-openapi-client.sh")],
                env={**os.environ, "UPDATE_SPEC": "true",
                     "UNCHANGED_SPEC": str(root / "openapi.yml"),
                     "MOCK_LANGFUSE_VERSION": self.MOCK_LANGFUSE_VERSION,
                     "PATH": str(mock_bin) + os.pathsep + os.environ["PATH"]},
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 42, result.stdout + result.stderr)
            composed = json.loads(
                (root / ".openapi-generator/compatible.json").read_text()
            )
            self.assertIn("/api/public/ingestion", composed["paths"])
            return tomllib.loads((root / "Cargo.toml").read_text())

    def test_unchanged_download_still_reaches_generator(self):
        cargo = self.run_unchanged_download(self.UNRECORDED_CARGO)
        # Nothing was recorded yet, so even an unchanged spec records it.
        self.assertEqual(
            cargo["package"]["metadata"]["langfuse"]["version"],
            self.MOCK_LANGFUSE_VERSION,
        )

    def test_unchanged_download_keeps_the_recorded_langfuse_version(self):
        cargo = self.run_unchanged_download(
            self.UNRECORDED_CARGO
            + '\n[package.metadata.langfuse]\nversion = "1.2.3"\nspec-date = "20260101"\n'
        )
        # The spec did not change, so Langfuse Cloud's newer deploy is not
        # recorded over the version the spec came from.
        self.assertEqual(
            cargo["package"]["metadata"]["langfuse"],
            {"version": "1.2.3", "spec-date": "20260101"},
        )

if __name__ == "__main__":
    unittest.main()
