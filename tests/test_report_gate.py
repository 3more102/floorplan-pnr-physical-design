import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "report_gate.py"


class TimingGate(unittest.TestCase):
    def run_gate(self, report, wns, tns):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            for dirname in ("tools", "reports", "config"):
                (root / dirname).mkdir()
            shutil.copy2(SCRIPT, root / "tools")
            (root / "reports/run.rpt").write_text(report, encoding="ascii")
            (root / "config/targets.json").write_text(
                json.dumps(dict(min_wns_ns=wns, min_tns_ns=tns)), encoding="ascii")
            return subprocess.run([sys.executable, str(root / "tools/report_gate.py"),
                                   "--strict", "--targets", "config/targets.json"],
                                  capture_output=True, text=True, check=False)

    def test_negative_exponents_do_not_change_gate_decision(self):
        result = self.run_gate("WNS -2.5e-3\nTNS -4e-2\n", -.01, -.05)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("PASS WNS: -0.0025", result.stdout)
        self.assertIn("PASS TNS: -0.04", result.stdout)

    def test_small_positive_slack_does_not_pass_a_larger_threshold(self):
        result = self.run_gate("Worst slack 9.0E-4 ns\nTotal negative slack +0\n", .01, 0)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("FAIL WNS: 0.0009", result.stdout)
        self.assertIn("PASS TNS: 0.0", result.stdout)

    def test_complete_decimal_and_malformed_tokens(self):
        for value in ("-0.2", "-.2", "-2.e-1", "-0.20"):
            with self.subTest(value=value):
                result = self.run_gate(f"WNS {value}\nTNS 0\n", -.3, 0)
                self.assertEqual(result.returncode, 0, result.stdout)
                self.assertIn("PASS WNS: -0.2", result.stdout)
        for value in ("0e", "0.2abc", "1e999", "nan"):
            with self.subTest(value=value):
                result = self.run_gate(f"WNS {value}\nTNS 0\n", 0, 0)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("FAIL WNS: metric not found", result.stdout)
