import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "validate_mmmc.py"


class MmmcReadinessTests(unittest.TestCase):
    def check_manifest(self, data, files=(), env=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "tools").mkdir()
            (root / "config").mkdir()
            dest = root / "tools" / SCRIPT.name
            shutil.copyfile(SCRIPT, dest)
            (root / "config/mmmc_scenarios.example.json").write_text(json.dumps(data))
            for file in files:
                (root / file).write_text("file availability fixture only\n")
            variables = dict(os.environ)
            for var, file in (env or {}).items():
                variables[var] = str(root / file)
            return subprocess.run(
                [sys.executable, "-B", str(dest)], cwd=root, env=variables,
                text=True, capture_output=True, check=False,
            )

    def test_liberty_env_named_sdc_does_not_mask_missing_constraints(self):
        result = self.check_manifest({"scenarios": [{
            "name": "setup", "sdc": "missing.sdc",
            "liberty_env": "sdc", "rcx_rules_env": "RCX_FIXTURE",
        }]}, files=("corner.lib", "corner.rules"),
            env={"sdc": "corner.lib", "RCX_FIXTURE": "corner.rules"})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("TEMPLATE  setup", result.stdout)
        self.assertIn("MISS sdc", result.stdout)
        self.assertIn("PASS liberty_env (sdc)", result.stdout)

    def test_each_role_is_reported_even_when_an_env_name_is_shared(self):
        result = self.check_manifest({"scenarios": [{
            "name": "hold", "sdc": "valid.sdc",
            "liberty_env": "MMMC_SHARED", "rcx_rules_env": "MMMC_SHARED",
        }]}, files=("valid.sdc", "existing.data"), env={"MMMC_SHARED": "existing.data"})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("READY  hold", result.stdout)
        self.assertIn("PASS liberty_env (MMMC_SHARED)", result.stdout)
        self.assertIn("PASS rcx_rules_env (MMMC_SHARED)", result.stdout)

    def test_empty_or_invalid_configuration_fails_clearly(self):
        for data in ({}, {"scenarios": []}, {"scenarios": ["bad"]},
                     {"scenarios": [{"name": "x", "sdc": ["not a path"]}]}):
            with self.subTest(data=data):
                result = self.check_manifest(data)
                self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                self.assertIn("MMMC configuration error", result.stderr)


if __name__ == "__main__":
    unittest.main()
