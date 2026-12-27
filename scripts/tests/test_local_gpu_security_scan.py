"""Smoke tests for local-GPU OSV scan helper."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCAN = ROOT / "skills" / "ai-asset-pipeline" / "scripts" / "scan_local_gpu_deps.py"


class LocalGpuSecurityScanTests(unittest.TestCase):
    def test_scan_script_runs(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SCAN), "--out", "/tmp/d20-osv-scan-test.json"],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
            timeout=120,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        report = json.loads(Path("/tmp/d20-osv-scan-test.json").read_text(encoding="utf-8"))
        self.assertIn("osv", report)
        self.assertGreater(report["osv"]["package_queries"], 10)


if __name__ == "__main__":
    unittest.main()