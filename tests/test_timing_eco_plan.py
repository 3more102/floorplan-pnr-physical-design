"""Exercise the timing-triage to ECO-plan file handoff."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


TOOLS = Path(__file__).resolve().parents[1] / "tools"


class TimingEcoPlanTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for folder in ("tools", "reports", "results"):
            (self.root / folder).mkdir()
        for script in ("timing_triage.py", "timing_eco_plan.py"):
            shutil.copyfile(TOOLS / script, self.root / "tools" / script)

    def run_tool(self, name):
        subprocess.run([sys.executable, str(self.root / "tools" / name)],
                       check=True, capture_output=True, text=True)

    def plan(self):
        self.run_tool("timing_eco_plan.py")
        return (self.root / "results" / "TIMING_ECO_PLAN.md").read_text()

    def test_uses_nested_sections_from_actual_triage_producer(self):
        for kind, slack, verdict in (("setup", -0.125, "VIOLATED"), ("hold", 0.25, "MET")):
            path = self.root / "reports" / f"or_09_{kind}_paths.rpt"
            path.write_text("Startpoint: launch\nEndpoint: capture\n"
                            f"slack ({verdict}) {slack}\n")
        self.run_tool("timing_triage.py")
        report = self.plan()
        self.assertIn("Status: **EVIDENCE_AVAILABLE**", report)
        self.assertIn("Worst parsed setup slack: `-0.1250 report time units`", report)
        self.assertIn("Worst parsed hold slack: `0.2500 report time units`", report)

    def test_missing_setup_does_not_borrow_hold(self):
        path = self.root / "reports" / "or_09_hold_paths.rpt"
        path.write_text("Startpoint: launch\nEndpoint: capture\nslack (VIOLATED) -0.5\n")
        self.run_tool("timing_triage.py")
        report = self.plan()
        self.assertIn("Worst parsed hold slack: `-0.5000 report time units`", report)
        self.assertNotIn("Worst parsed setup slack", report)

    def test_empty_triage_stays_not_run(self):
        self.run_tool("timing_triage.py")
        self.assertIn("Status: **NOT_RUN**", self.plan())

    def test_legacy_explicit_fields_still_work(self):
        src = self.root / "results" / "timing_triage.json"
        src.write_text(json.dumps({"prior": {"setup_wns_ns": -0.75, "hold_wns_ns": 0.0}}))
        report = self.plan()
        self.assertIn("Measured setup WNS: `-0.7500 ns`", report)
        self.assertIn("Measured hold WNS: `0.0000 ns`", report)


if __name__ == "__main__":
    unittest.main()
