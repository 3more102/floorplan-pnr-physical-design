"""Run the plan generator against isolated placement fixtures."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class MacroPlacementTests(unittest.TestCase):
    def generate(self, plan):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            script = work / "tools" / "generate_macro_placement.py"
            script.parent.mkdir()
            shutil.copyfile(ROOT / "tools" / script.name, script)
            config = work / "config" / "macro_plan.example.json"
            config.parent.mkdir()
            config.write_text(json.dumps(plan))
            output = work / "scripts" / "openroad" / "macro_placement.generated.tcl"
            output.parent.mkdir(parents=True)
            subprocess.run([sys.executable, str(script)], check=True, capture_output=True)
            return output.read_text().splitlines()

    def test_preserves_micron_coordinates_at_millimeter_offset(self):
        x, y = 1234.567891, 2345.678123
        lines = self.generate({
            "enabled": True,
            "macros": [{"instance": "u_sram", "x": x, "y": y, "orientation": "MY"}],
        })
        placement = next(line for line in lines if line.startswith("place_macro "))
        location = placement.split("-location {", 1)[1].split("}", 1)[0]
        self.assertEqual(tuple(map(float, location.split())), (x, y))
        self.assertTrue(placement.endswith("-orientation MY"))

    def test_preserves_both_halo_layouts(self):
        base = [123.456789, 0.0123456789]
        halos = [[15.1234567, 16.3456789], [1.0, 2.0, 3.1234567, 4.9876543]]
        lines = self.generate({
            "enabled": True, "base_halo": base, "block_channels": False,
            "macros": [{"instance": f"sram{idx}", "x": 0, "y": 0, "halo": values}
                       for idx, values in enumerate(halos)],
        })
        self.assertEqual([float(v) for v in lines[2].split()[1:]], base)
        actual = [list(map(float, line.split("-halo {", 1)[1][:-1].split()))
                  for line in lines if line.startswith("set_macro_halo ")]
        self.assertEqual(actual, halos)
        self.assertNotIn("block_macro_channels", lines)

    def test_disabled_plan_remains_non_operational(self):
        lines = self.generate({"enabled": False, "macros": [{"x": 999.0}]})
        self.assertTrue(any("no hard-macro placement applied" in line for line in lines))
        self.assertFalse(any(line.startswith(("place_macro ", "set_macro_", "block_macro_"))
                             for line in lines))


if __name__ == "__main__":
    unittest.main()
