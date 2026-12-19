"""Tests for the CTS report-summary CLI using representative report_cts output."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "cts_summary.py"


class CTSSummaryTests(unittest.TestCase):
    def run_summary(self, report=None, early=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "tools").mkdir()
            (root / "reports").mkdir()
            shutil.copyfile(SCRIPT, root / "tools" / SCRIPT.name)
            for name, content in (("09", report), ("04", early)):
                if content is not None:
                    (root / "reports" / f"or_{name}_cts_summary.rpt").write_text(content)
            subprocess.run([sys.executable, str(root / "tools" / SCRIPT.name)],
                           check=True, capture_output=True, text=True)
            return json.loads((root / "results" / "cts_summary.json").read_text())

    def test_incomplete_row_does_not_consume_next_log_message_id(self):
        summary = self.run_summary(
            "Total number of Clock Roots:\n"
            "[INFO CTS-0004] Total number of Buffers Inserted: 35.\n"
        )
        self.assertEqual(summary["status"], "MEASURED")
        self.assertIsNone(summary["clock_roots"])
        self.assertEqual(summary["buffers_inserted"], 35)

    def test_per_clock_sink_line_does_not_replace_aggregate(self):
        summary = self.run_summary(
            "[INFO CTS-0099] Sinks 17\n"
            "[INFO CTS-0003] Total number of Clock Roots: 1.\n"
            "[INFO CTS-0004] Total number of Buffers Inserted: 35.\n"
            "[INFO CTS-0005] Total number of Clock Subnets: 35.\n"
            "[INFO CTS-0006] Total number of Sinks: 301.\n"
        )
        self.assertEqual([summary[k] for k in ("clock_roots", "buffers_inserted",
                                             "clock_subnets", "sinks")], [1, 35, 35, 301])

    def test_negative_decimal_and_trailing_text_are_unmeasured(self):
        summary = self.run_summary(
            "Total number of Clock Roots: -3.\n"
            "Total number of Buffers Inserted: 2.5\n"
            "Total number of Clock Subnets: 4 items\n"
            "[INFO CTS-0099] Sinks 17\n"
        )
        self.assertEqual(summary["status"], "PARSE_EMPTY")
        self.assertTrue(all(summary[k] is None for k in
                            ("clock_roots", "buffers_inserted", "clock_subnets", "sinks")))

    def test_conflicting_totals_are_unmeasured_but_identical_zeros_survive(self):
        summary = self.run_summary(
            "Total number of Sinks: 0.\nTotal number of Sinks: 0.\n"
            "Total number of Clock Roots: 1.\nTotal number of Clock Roots: 2.\n"
        )
        self.assertEqual(summary["status"], "MEASURED")
        self.assertIsNone(summary["clock_roots"])
        self.assertEqual(summary["sinks"], 0)

    def test_selects_one_source_and_preserves_zero_and_missing_states(self):
        self.assertEqual(self.run_summary()["status"], "NOT_RUN")
        early = self.run_summary("", "Total number of Sinks: 0.\n")
        self.assertTrue(early["report"].endswith("or_04_cts_summary.rpt"))
        self.assertEqual(early["sinks"], 0)
        latest = self.run_summary("Total number of Clock Roots: 2.\n",
                                  "Total number of Sinks: 301.\n")
        self.assertTrue(latest["report"].endswith("or_09_cts_summary.rpt"))
        self.assertEqual(latest["clock_roots"], 2)
        self.assertIsNone(latest["sinks"])


if __name__ == "__main__":
    unittest.main()
