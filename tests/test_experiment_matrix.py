import csv
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = (("floorplan_matrix", 45), ("cts_matrix", 48))


class ExperimentMatrixTests(unittest.TestCase):
    def test_fresh_matrix_contains_all_unmeasured_cases(self):
        for name, count in SCRIPTS:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                root, script, output = self.fixture(tmp, name)
                result = self.run_script(root, script)
                self.assertEqual(result.returncode, 0, result.stderr)
                with output.open(newline="") as stream:
                    rows = list(csv.DictReader(stream))
                self.assertEqual(len(rows), count)
                self.assertTrue(all(row["status"] == "NOT_RUN" for row in rows))

    def test_regeneration_preserves_existing_measurements(self):
        for name, _ in SCRIPTS:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                root, script, output = self.fixture(tmp, name)
                data = b"status,setup_wns_ns\r\nCOMPLETE,-0.115\r\n"
                output.parent.mkdir()
                output.write_bytes(data)
                result = self.run_script(root, script)
                self.assertEqual(output.read_bytes(), data)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Refusing to overwrite existing experiment CSV", result.stderr)

    @staticmethod
    def fixture(tmp, name):
        root = Path(tmp)
        script = root / "experiments" / f"{name}.py"
        output = root / "results" / f"{name}.csv"
        script.parent.mkdir()
        shutil.copyfile(ROOT / "experiments" / script.name, script)
        return root, script, output

    @staticmethod
    def run_script(root, script):
        return subprocess.run([sys.executable, "-B", str(script)], cwd=root,
                              capture_output=True, text=True, check=False)


if __name__ == "__main__":
    unittest.main()
