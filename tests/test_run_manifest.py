"""Check reproducibility metadata with real version subprocesses."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "create_run_manifest.py"


class RunManifestTests(unittest.TestCase):
    def write_manifest(self, programs):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ("bin", "results", "tools"):
                (root / name).mkdir()
            script = root / "tools" / SCRIPT.name
            shutil.copyfile(SCRIPT, script)
            for tool, body in programs.items():
                binary = root / "bin" / tool
                binary.write_text("#!/bin/sh\n" + body)
                binary.chmod(0o755)
            env = {**os.environ, "PATH": str(root / "bin")}
            subprocess.run([sys.executable, str(script)], check=True,
                           capture_output=True, text=True, env=env)
            return json.loads((root / "results" / "run_manifest.json").read_text())["tools"]

    def test_failed_flag_cannot_hide_supported_version_option(self):
        tools = self.write_manifest({"yosys":
            'case "$1" in\n'
            '  --version) echo "Yosys 0.52"; exit 0;;\n'
            '  *) echo "Error parsing options" >&2; exit 1;;\n'
            'esac\n'
        })
        self.assertEqual(tools["yosys"], "Yosys 0.52")

    def test_installed_tool_with_no_working_flag_is_unresolved(self):
        tools = self.write_manifest({"openroad": 'echo "Unsupported version flag"; exit 2\n'})
        self.assertEqual(tools["openroad"], "available-version-unresolved")
        self.assertIsNone(tools["icc2_shell"])

    def test_successful_version_on_standard_error_is_preserved(self):
        tools = self.write_manifest({"icc2_shell": 'echo "ICC2 example" >&2; exit 0\n'})
        self.assertEqual(tools["icc2_shell"], "ICC2 example")


if __name__ == "__main__":
    unittest.main()
