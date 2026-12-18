import csv
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools/qor_compare.py"
FIELDS = ["run_id", "wns_ns", "tns_ns", "area_um2", "drc_count"]


class CompareQoR(unittest.TestCase):
    def run_compare(self, rows):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "runs.csv"
            with path.open("w", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["status", *FIELDS])
                writer.writerows(rows)
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(path)],
                capture_output=True, text=True, check=True,
            )

    def test_reports_only_finite_measurements_and_ranks_valid_runs(self):
        result = self.run_compare([
            ("PASS", "inf_wns", "inf", "0", "20", "0"),
            ("PASS", "nan_drc", "1", "0", "20", "nan"),
            ("PASS", "missing_area", "1", "0", "", "0"),
            ("PASS", "broken_tns", "1", "not measured", "20", "0"),
            ("NOT_RUN", "not_run", "9", "0", "20", "0"),
            ("PASS", "negative_wns", "-0.1", "-2", "10", "0"),
            ("DONE", "more_drc", "0", "0", "10", "2"),
            ("COMPLETE", "larger_area", "0", "0", "30", "1"),
            ("PASS", "smaller_area", "0", "0", "10", "1"),
        ])
        ranking = list(csv.DictReader(io.StringIO(result.stdout)))
        self.assertEqual([row["run_id"] for row in ranking], [
            "smaller_area", "larger_area", "more_drc", "negative_wns",
        ])
        self.assertIn("Skipped 4", result.stderr)

    def test_preserves_run_id_with_comma_as_one_csv_field(self):
        result = self.run_compare([("PASS", "floorplan,a", "0", "0", "20", "0")])
        self.assertEqual(list(csv.DictReader(io.StringIO(result.stdout))), [{
            "run_id": "floorplan,a", "wns_ns": "0", "tns_ns": "0",
            "area_um2": "20", "drc_count": "0",
        }])


if __name__ == "__main__":
    unittest.main()
