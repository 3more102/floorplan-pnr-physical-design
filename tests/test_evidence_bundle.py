import hashlib
import json
from pathlib import Path
import runpy
import shutil
import tempfile
import unittest
from unittest.mock import patch
import zipfile


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "build_evidence_bundle.py"
MEMBER = "reports/route.rpt"
MANIFEST = "results/backend_evidence_manifest.json"


class BundleIntegrityTests(unittest.TestCase):
    def run_bundler(self, root):
        tools = root / "tools"
        tools.mkdir(exist_ok=True)
        script = tools / SCRIPT.name
        shutil.copyfile(SCRIPT, script)
        runpy.run_path(str(script), run_name="__main__")

    def assert_bundle_matches(self, root, expected):
        with zipfile.ZipFile(root / "results/backend_evidence_bundle.zip") as bundle:
            raw_manifest = bundle.read(MANIFEST)
            data = json.loads(raw_manifest)
            self.assertEqual(raw_manifest, (root / MANIFEST).read_bytes())
            self.assertEqual(data["file_count"], len(expected))
            self.assertEqual(set(bundle.namelist()), {MANIFEST, *expected})
            self.assertEqual(bundle.testzip(), None)
            for entry in data["files"]:
                payload = bundle.read(entry["path"])
                self.assertEqual(payload, expected[entry["path"]])
                self.assertEqual(entry["bytes"], len(payload))
                self.assertEqual(entry["sha256"], hashlib.sha256(payload).hexdigest())

    def test_hashes_follow_bytes_read_while_report_is_growing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / MEMBER
            report.parent.mkdir()
            (root / "results").mkdir()
            initial = b"log line\n" * 120000  # Multiple copy chunks.
            appended = b"route completed\n"
            report.write_bytes(initial)
            original_open = zipfile.ZipFile.open

            def member_open(archive, name, mode="r", *args, **kwargs):
                filename = name.filename if isinstance(name, zipfile.ZipInfo) else name
                if filename == MEMBER and mode == "w":
                    with report.open("ab") as stream:
                        stream.write(appended)
                return original_open(archive, name, mode, *args, **kwargs)

            with patch.object(zipfile.ZipFile, "open", member_open):
                self.run_bundler(root)
            self.assert_bundle_matches(root, {MEMBER: initial + appended})

    def test_static_and_empty_files_remain_reproducible(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "reports").mkdir()
            (root / "results").mkdir()
            expected = {"README.md": b"# Design\n", "reports/empty.rpt": b""}
            for name, payload in expected.items():
                (root / name).write_bytes(payload)
            for _ in range(2):
                self.run_bundler(root)
                self.assert_bundle_matches(root, expected)


if __name__ == "__main__":
    unittest.main()
