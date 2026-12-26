import json
import os
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills/ai-asset-pipeline"
sys_path = str(SKILL)
import sys

sys.path.insert(0, sys_path)

from local_gpu.model_catalog import (  # noqa: E402
    comfy_asset_path,
    expected_comfy_assets,
    expected_model_dir,
    load_pins,
    runtime_lookup_paths,
)
from local_gpu.upstream.paths import comfy_models_dir, install_root  # noqa: E402


class InstallLayoutTests(unittest.TestCase):
    def setUp(self) -> None:
        self.pins = load_pins(SKILL)

    def test_install_root_resolution_plugin_data(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "plugin-data"
            data.mkdir()
            os.environ["PLUGIN_DATA"] = str(data)
            os.environ.pop("OGS_LOCAL_GPU_ROOT", None)
            self.assertEqual(install_root(), (data / "ogs-local-gpu").resolve())

    def test_comfy_assets_match_catalog(self) -> None:
        for pack in ("z_image_turbo", "flux2_klein"):
            spec = self.pins["models"][pack]
            for asset in spec["assets"]:
                path = comfy_asset_path(asset)
                self.assertEqual(path.parent, comfy_models_dir(asset["comfy_folder"]))
                self.assertEqual(path.name, asset["local_name"])
                self.assertTrue(asset["hf_path"].endswith(path.name))

    def test_dry_run_plan_lists_comfy_files(self) -> None:
        from local_gpu.install.core import plan_steps

        with tempfile.TemporaryDirectory() as tmp:
            steps = plan_steps(["comfyui"], self.pins, Path(tmp))
            comfy_steps = [s for s in steps if s.get("action") == "comfy_assets"]
            self.assertEqual(len(comfy_steps), 2)
            by_pack = {s["pack"]: s for s in comfy_steps}
            z_paths = {Path(p).name for p in by_pack["z_image_turbo"]["files"]}
            self.assertIn("z_image_turbo_bf16.safetensors", z_paths)
            self.assertIn("qwen_3_4b.safetensors", z_paths)
            self.assertIn("ae.safetensors", z_paths)

    def test_runtime_lookups_under_install_root(self) -> None:
        os.environ["OGS_LOCAL_GPU_ROOT"] = "/tmp/ogs-test-root"
        lookups = runtime_lookup_paths(self.pins)
        root = Path("/tmp/ogs-test-root")
        self.assertEqual(lookups["install_root"], root.resolve())
        self.assertEqual(lookups["comfyui_output"], root / "src" / "comfyui" / "output")
        self.assertEqual(lookups["trellis2_weights"], expected_model_dir(self.pins, "trellis2"))

    def test_hf_revisions_are_commit_shas(self) -> None:
        for key, spec in (self.pins.get("models") or {}).items():
            rev = spec.get("revision")
            if not rev or key == "hunyuan3d_21":
                continue
            self.assertRegex(rev, r"^[0-9a-f]{40}$", msg=f"{key} revision must be HF commit sha, got {rev!r}")


if __name__ == "__main__":
    unittest.main()