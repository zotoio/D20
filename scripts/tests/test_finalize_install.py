"""finalize_tool_install pin verification (offline)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills" / "ai-asset-pipeline"
sys.path.insert(0, str(SKILL))

from local_gpu.install import core  # noqa: E402


class FinalizeInstallTests(unittest.TestCase):
    def test_expected_pinned_versions_merge_stack_and_constraints(self) -> None:
        pins = {
            "kimodo_python_stack": {"torch": "2.14.1", "torchvision": "0.29.1"},
        }
        expected = core._expected_pinned_versions("kimodo", pins)
        self.assertEqual(expected["torch"], "2.14.1")
        self.assertIn("transformers", expected)

    def test_finalize_runs_pip_check(self) -> None:
        py = Path("/fake/venv/bin/python")
        with mock.patch.object(core, "apply_install_constraints"), mock.patch.object(
            core, "pytorch_stack", return_value={}
        ), mock.patch.object(core, "_expected_pinned_versions", return_value={}), mock.patch.object(
            core, "_pip_show_version", return_value=None
        ), mock.patch("subprocess.run") as run:
            run.return_value = mock.Mock(returncode=0, stdout="", stderr="")
            warnings = core.finalize_tool_install(py, "kimodo", {}, root=Path("/tmp/root"))
        run.assert_called()
        self.assertTrue(any("pip" in str(c.args[0]) for c in run.call_args_list))


if __name__ == "__main__":
    unittest.main()