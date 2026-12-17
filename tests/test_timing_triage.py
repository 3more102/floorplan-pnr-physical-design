"""End-to-end report triage fixtures through the normal command."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools/timing_triage.py"


class TimingTriageTests(unittest.TestCase):
    def run_triage(self, text=None, name="or_09_setup_paths.rpt"):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "tools").mkdir()
            (root / "reports").mkdir()
            shutil.copyfile(SCRIPT, root / "tools/timing_triage.py")
            if text is not None:
                (root / "reports" / name).write_text(text, encoding="utf-8")
            subprocess.run([sys.executable, "tools/timing_triage.py"], cwd=root,
                           check=True, capture_output=True, text=True)
            return json.loads((root / "results/timing_triage.json").read_text(encoding="utf-8"))

    def test_opensta_numeric_column_precedes_slack_label(self):
        result = self.run_triage("""
Startpoint: launch_a (input port)
Endpoint: capture_a (output port)
Path Group: VCLK
Path Type: max
      0.2500   slack (MET)
Startpoint: launch_b (input port)
Endpoint: capture_b (output port)
Path Group: VCLK
Path Type: max
     -0.1250   slack (VIOLATED)
""")["setup"]
        self.assertEqual(result["status"], "MEASURED")
        self.assertEqual(result["worst_slack"], -0.125)
        self.assertEqual(result["negative_slack_count_in_report"], 1)
        self.assertEqual(result["parsed_path_count"], 2)
        self.assertEqual(result["paths"][0], {"startpoint": "launch_b (input port)",
                                              "endpoint": "capture_b (output port)",
                                              "slack": -0.125})

    def test_incomplete_blocks_cannot_steal_another_paths_slack(self):
        result = self.run_triage("""
Startpoint: partial_launch
Endpoint: partial_capture
Path Type: min
Startpoint: valid_launch
Endpoint: valid_capture
Path Type: min
slack (VIOLATED) -2.5e-2
Startpoint: no_endpoint
slack (VIOLATED) -2
""", "or_09_hold_paths.rpt")["hold"]
        self.assertEqual(result["paths"], [{"startpoint": "valid_launch",
                                           "endpoint": "valid_capture", "slack": -0.025}])
        self.assertEqual(result["incomplete_path_count"], 2)
        self.assertEqual(result["worst_slack"], -0.025)
        self.assertEqual(result["negative_slack_count_in_report"], 1)

    def test_unattributed_summary_slack_is_not_a_measured_path(self):
        result = self.run_triage("slack (VIOLATED) -10.0\n")["setup"]
        self.assertEqual(result["status"], "PARSE_EMPTY")
        self.assertIsNone(result["worst_slack"])
        self.assertEqual(result["paths"], [])

    def test_missing_report_remains_not_run(self):
        result = self.run_triage()
        self.assertEqual(result["setup"]["status"], "NOT_RUN")
        self.assertEqual(result["hold"]["status"], "NOT_RUN")


if __name__ == "__main__":
    unittest.main()
