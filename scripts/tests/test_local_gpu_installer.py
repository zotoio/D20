"""Regression tests for the local-GPU installer (venv reuse, companions, isolation)."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills/ai-asset-pipeline"
sys.path.insert(0, str(SKILL))

from local_gpu.install import core  # noqa: E402
from local_gpu.install.python_runtime import create_venv  # noqa: E402
from local_gpu.model_catalog import (  # noqa: E402
    load_pins,
    trellis2_companion_legacy_path,
    trellis2_companion_runtime_path,
)


def _fake_python(path: Path, version_xy: str) -> Path:
    """Minimal interpreter stub (no ensurepip / python3-venv required)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "#!/bin/sh\n"
        'if [ "$1" = "-c" ]; then\n'
        '  case "$2" in\n'
        f'    *version_info*) echo "{version_xy}"; exit 0 ;;\n'
        f'    *sys.executable*) echo "{path}"; exit 0 ;;\n'
        "  esac\n"
        "  exit 0\n"
        "fi\n"
        "exit 0\n",
        encoding="utf-8",
    )
    path.chmod(0o755)
    return path


def _fake_venv(venv: Path, version_xy: str) -> Path:
    return _fake_python(venv / "bin" / "python", version_xy)


class VenvReuseTests(unittest.TestCase):
    def test_existing_venv_same_xy_different_path_is_reused(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            venv = root / "venvs" / "_bootstrap"
            py_out = _fake_venv(venv, "3.11")
            alt = _fake_python(root / "alt-python", "3.11")

            # Old buggy behaviour compared sys.executable paths and would raise here.
            reused = create_venv(str(alt), venv)
            self.assertEqual(reused, py_out)
            self.assertTrue(py_out.is_file())

    def test_ogs_install_force_reuses_mismatched_venv_without_delete(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            venv = root / "venvs" / "tool"
            _fake_venv(venv, "3.11")
            marker = venv / "KEEP_ME"
            marker.write_text("stay", encoding="utf-8")
            fake = _fake_python(root / "fake-py", "2.0")
            os.environ["OGS_INSTALL_FORCE"] = "1"
            try:
                reused = create_venv(str(fake), venv)
                self.assertEqual(reused, venv / "bin" / "python")
                self.assertTrue(marker.is_file(), "OGS_INSTALL_FORCE must not delete the venv")
            finally:
                os.environ.pop("OGS_INSTALL_FORCE", None)

    def test_version_mismatch_without_force_raises(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            venv = root / "venvs" / "tool"
            _fake_venv(venv, "3.11")
            fake = _fake_python(root / "fake-py", "2.0")
            os.environ.pop("OGS_INSTALL_FORCE", None)
            with self.assertRaises(RuntimeError) as ctx:
                create_venv(str(fake), venv)
            self.assertIn("OGS_INSTALL_FORCE=1", str(ctx.exception))
            self.assertIn("never removes", str(ctx.exception))


class CompanionPathTests(unittest.TestCase):
    def setUp(self) -> None:
        self.pins = load_pins(SKILL)

    def tearDown(self) -> None:
        os.environ.pop("OGS_LOCAL_GPU_ROOT", None)

    def test_runtime_path_matches_pipeline_json_layout(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["OGS_LOCAL_GPU_ROOT"] = tmp
            rel = "ckpts/ss_dec_conv3d_16l8_fp16.json"
            runtime = trellis2_companion_runtime_path(self.pins, rel)
            legacy = trellis2_companion_legacy_path(self.pins, rel)
            self.assertTrue(str(runtime).endswith("microsoft/TRELLIS-image-large/ckpts/ss_dec_conv3d_16l8_fp16.json"))
            self.assertTrue(str(legacy).endswith("TRELLIS.2-4B/ckpts/ss_dec_conv3d_16l8_fp16.json"))
            self.assertNotEqual(runtime, legacy)

    def test_install_companion_links_legacy_into_runtime(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["OGS_LOCAL_GPU_ROOT"] = tmp
            pins = self.pins
            for rel in pins["models"]["trellis2"]["companion"]["hf_paths"]:
                legacy = trellis2_companion_legacy_path(pins, rel)
                legacy.parent.mkdir(parents=True, exist_ok=True)
                legacy.write_bytes(b"decoder:" + rel.encode())

            warnings = core._install_trellis_companion(Path(sys.executable), pins, Path(tmp))
            for rel in pins["models"]["trellis2"]["companion"]["hf_paths"]:
                runtime = trellis2_companion_runtime_path(pins, rel)
                legacy = trellis2_companion_legacy_path(pins, rel)
                self.assertTrue(runtime.is_file())
                self.assertTrue(legacy.is_file(), "legacy companion must not be deleted")
                self.assertEqual(runtime.read_bytes(), legacy.read_bytes())
            self.assertTrue(any("linked existing companion" in w for w in warnings))

    def test_diagnose_checks_runtime_companion_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["OGS_LOCAL_GPU_ROOT"] = tmp
            root = Path(tmp)
            _fake_venv(root / "venvs" / "trellis2", "3.10")
            _fake_venv(root / "venvs" / "_bootstrap", "3.11")
            hf = root / "venvs" / "_bootstrap" / "bin" / "hf"
            hf.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
            hf.chmod(0o755)

            for rel in self.pins["models"]["trellis2"]["companion"]["hf_paths"]:
                legacy = trellis2_companion_legacy_path(self.pins, rel)
                legacy.parent.mkdir(parents=True, exist_ok=True)
                legacy.write_bytes(b"x")

            with mock.patch.object(core, "model_access_report", return_value=[]):
                report = core.diagnose(root, self.pins)
            self.assertIn("trellis2_companion", report)
            for _rel, row in report["trellis2_companion"].items():
                self.assertFalse(row["runtime_present"])
                self.assertTrue(row["legacy_present"])
            self.assertTrue(
                any("runtime probe expects" in w or "legacy path only" in w for w in report["warnings"])
            )


class NvidiaDepPinTests(unittest.TestCase):
    def test_nvdiffrec_is_jeffreyxiang_renderutils_fork(self) -> None:
        pins = load_pins(SKILL)
        dep = pins["nvidia_deps"]["nvdiffrec"]
        self.assertIn("JeffreyXiang/nvdiffrec", dep["repo"])
        self.assertEqual(dep["commit"], "b296927cc7fd01c2ac1087c8065c4d7248f72da4")
        self.assertIn("NVlabs/nvdiffrast", pins["nvidia_deps"]["nvdiffrast"]["repo"])


class InstallIsolationTests(unittest.TestCase):
    def test_one_tool_failure_continues_others(self) -> None:
        pins = load_pins(SKILL)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            os.environ["OGS_LOCAL_GPU_ROOT"] = tmp

            def fake_bootstrap(r, p):
                return Path(sys.executable)

            def fake_install(tool, pins_, root_, hf_py):
                if tool == "skintokens":
                    raise RuntimeError("flash-attn boom")
                return {"tool": tool, "ok": True, "warnings": [], "head": "abc", "venv_python": str(hf_py)}

            with mock.patch.object(core, "ensure_hf_bootstrap", fake_bootstrap), mock.patch.object(
                core, "install_tool", fake_install
            ):
                result = core.install_tools(["skintokens", "kimodo", "qwen3_tts"], pins, root)

            self.assertFalse(result["ok"])
            self.assertEqual([f["tool"] for f in result["failed"]], ["skintokens"])
            self.assertIn("kimodo", result["tools"])
            self.assertIn("qwen3_tts", result["tools"])
            self.assertNotIn("skintokens", result["tools"])
            self.assertTrue((root / "install-manifest.json").is_file())

    def test_setup_script_exit_code_follows_ok(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SKILL / "scripts/setup_local_gpu.py"), "--dry-run"],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)


class GatedDiagnoseTests(unittest.TestCase):
    def test_gated_access_failure_is_warning_not_issue(self) -> None:
        pins = load_pins(SKILL)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            os.environ["OGS_LOCAL_GPU_ROOT"] = tmp
            _fake_venv(root / "venvs" / "_bootstrap", "3.11")
            hf = root / "venvs" / "_bootstrap" / "bin" / "hf"
            hf.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
            hf.chmod(0o755)

            gated_rows = [
                {
                    "hf_repo": "facebook/dinov3-vitl16-pretrain-lvd1689m",
                    "ok": False,
                    "action": "Gated: accept license",
                    "error": "GatedRepoError",
                }
            ]
            with mock.patch.object(core, "model_access_report", return_value=gated_rows):
                report = core.diagnose(root, pins)
            self.assertTrue(any("Gated" in w for w in report["warnings"]))
            self.assertFalse(any("dinov3" in i.lower() or "Gated" in i for i in report["issues"]))


class PipNoIsolationContractTests(unittest.TestCase):
    def test_trellis_extensions_use_no_build_isolation_for_nvidia(self) -> None:
        src = (SKILL / "local_gpu/install/core.py").read_text(encoding="utf-8")
        self.assertIn("def _pip_no_isolation", src)
        self.assertIn("_pip_no_isolation(py, str(dest))", src)
        self.assertIn('for dep_name in ("nvdiffrast", "nvdiffrec")', src)
        self.assertNotIn('_pip_git(py, dep["repo"], dep["commit"])', src)


if __name__ == "__main__":
    unittest.main()
