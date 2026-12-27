"""Regression tests for TRELLIS.2 / Stable Audio 3 / HF auth runtime fixes."""

from __future__ import annotations

import os
import struct
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills/ai-asset-pipeline"
sys.path.insert(0, str(SKILL))

from local_gpu.install.hf_auth import augment_hf_env, resolve_hf_token_path  # noqa: E402
from local_gpu.upstream.stable_audio_util import stable_audio_sample_rate  # noqa: E402
from local_gpu.upstream.trellis2_runtime import (  # noqa: E402
    ensure_trellis2_import_path,
    trellis2_src_dir,
)
from local_gpu.validators import validate_wav_loudness  # noqa: E402


class HfAuthTests(unittest.TestCase):
    def tearDown(self) -> None:
        os.environ.pop("OGS_LOCAL_GPU_ROOT", None)
        os.environ.pop("HF_TOKEN", None)
        os.environ.pop("HF_TOKEN_PATH", None)

    def test_augment_hf_env_points_at_login_token_without_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            token = Path(tmp) / "token"
            token.write_text("hf_fake_token_for_test", encoding="utf-8")
            os.environ["HF_TOKEN_PATH"] = str(token)
            os.environ["OGS_LOCAL_GPU_ROOT"] = str(Path(tmp) / "ogs")
            env = augment_hf_env()
            self.assertEqual(env["HF_TOKEN_PATH"], str(token))
            self.assertNotIn("HF_TOKEN", env)
            hf_home = Path(env["HF_HOME"])
            self.assertTrue(str(hf_home).endswith("models/hf_home"))
            self.assertFalse((hf_home / "token").exists())

    def test_default_token_path_discovery(self) -> None:
        with mock.patch(
            "local_gpu.install.hf_auth.default_hf_token_paths",
            return_value=(Path("/nope"), Path("/also-nope")),
        ):
            self.assertIsNone(resolve_hf_token_path())


class StableAudioUtilTests(unittest.TestCase):
    def test_sample_rate_from_inner_model(self) -> None:
        class Inner:
            sample_rate = 44100

        class Wrapper:
            model = Inner()

        self.assertEqual(stable_audio_sample_rate(Wrapper()), 44100)
        self.assertEqual(stable_audio_sample_rate(Wrapper(), {"sample_rate": 48000}), 44100)
        self.assertEqual(stable_audio_sample_rate(Inner(), None), 44100)

    def test_pcm16_wav_passes_validator(self) -> None:
        try:
            import torch  # noqa: F401
        except ImportError:
            self.skipTest("torch not installed")
        from local_gpu.upstream.stable_audio_util import audio_tensor_for_save, write_pcm16_wav

        import torch

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sfx.wav"
            tensor = audio_tensor_for_save(torch.zeros(1, 1600))
            tensor[0, ::2] = 0.5
            write_pcm16_wav(path, tensor, 16000)
            with wave.open(str(path), "rb") as wf:
                self.assertEqual(wf.getsampwidth(), 2)
            self.assertEqual(validate_wav_loudness(path, -14.0), [])

    def test_float32_wav_would_fail_validator(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.wav"
            with wave.open(str(path), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(4)
                wf.setframerate(16000)
                wf.writeframes(struct.pack("<f", 0.5) * 400)
            self.assertIn("invalid_wav", validate_wav_loudness(path, -14.0))


class Trellis2RuntimeTests(unittest.TestCase):
    def tearDown(self) -> None:
        os.environ.pop("OGS_LOCAL_GPU_ROOT", None)

    def test_src_dir_under_install_root(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "src" / "trellis2"
            src.mkdir(parents=True)
            os.environ["OGS_LOCAL_GPU_ROOT"] = str(root)
            self.assertEqual(trellis2_src_dir(), src)
            ensure_trellis2_import_path()
            self.assertIn(str(src.resolve()), [str(Path(p).resolve()) for p in sys.path])


class PostprocessBudgetTests(unittest.TestCase):
    def test_triangle_budget_decimate_ratio(self) -> None:
        total_faces = 99460
        max_tris = 30000
        ratio = max(0.05, min(1.0, max_tris / total_faces))
        self.assertAlmostEqual(ratio, 30000 / 99460, places=5)
        self.assertGreater(ratio, 0.29)
        # Legacy quad-style math would have used max_tris/2 and left ~50k tris.
        legacy = max(0.05, min(1.0, (max_tris / 2) / total_faces))
        self.assertGreater(ratio, legacy)


if __name__ == "__main__":
    unittest.main()