"""Smoke tests for local-GPU OSV scan helper."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCAN = ROOT / "skills" / "ai-asset-pipeline" / "scripts" / "scan_local_gpu_deps.py"
SKILL = ROOT / "skills" / "ai-asset-pipeline"
sys.path.insert(0, str(SKILL))

import importlib.util

_spec = importlib.util.spec_from_file_location("scan_local_gpu_deps", SCAN)
assert _spec and _spec.loader
scan_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scan_mod)


class LocalGpuSecurityScanTests(unittest.TestCase):
    def test_scan_script_runs(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(SCAN),
                "--out",
                "/tmp/d20-osv-scan-test.json",
                "--skip-pip-resolve",
            ],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
            timeout=180,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        report = json.loads(Path("/tmp/d20-osv-scan-test.json").read_text(encoding="utf-8"))
        self.assertIn("summary", report)
        self.assertIn("distinct_vulnerabilities", report["installed"])
        self.assertIn("osv_vuln_records", report["installed"])
        self.assertGreater(report["installed"]["package_rows"], 10)

    def test_minimum_version_not_scanned_as_installed(self) -> None:
        text = "numpy>=1.26.0\nrequests==2.32.0\n"
        parsed = scan_mod.parse_requirements_text(text)
        self.assertEqual(parsed[0][2], ">=")
        upstream_rows = [
            (n, v, op)
            for n, v, op in parsed
            if op == "=="
        ]
        self.assertEqual(len(upstream_rows), 1)
        self.assertEqual(upstream_rows[0][0], "requests")

    def test_vulnerability_canonical_id_prefers_cve(self) -> None:
        vuln = {
            "id": "GHSA-xxxx-yyyy-zzzz",
            "aliases": ["CVE-2026-12345", "PYSEC-2026-1"],
        }
        self.assertEqual(scan_mod.vulnerability_canonical_id(vuln), "CVE-2026-12345")


if __name__ == "__main__":
    unittest.main()