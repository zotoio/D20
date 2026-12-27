"""Kimodo runtime access checks (no license bypass; clear errors before generation)."""

from __future__ import annotations

import os
from pathlib import Path

from .paths import hf_home, model_tree

# Upstream LLM2Vec local encoder pulls these Hugging Face repos (Meta Llama base is gated).
KIMODO_TEXT_ENCODER_REPOS: tuple[tuple[str, str], ...] = (
    ("meta-llama/Meta-Llama-3-8B-Instruct", "https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct"),
    (
        "McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp",
        "https://huggingface.co/McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp",
    ),
    (
        "McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised",
        "https://huggingface.co/McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised",
    ),
)

META_LLAMA_REPO = "meta-llama/Meta-Llama-3-8B-Instruct"


def _hub_tree(repo_id: str) -> Path:
    return hf_home() / "hub" / f"models--{repo_id.replace('/', '--')}"


def _local_snapshot_complete(repo_id: str) -> bool:
    safe = repo_id.replace("/", "--")
    direct = model_tree("hf_hub", safe)
    if (direct / "config.json").is_file():
        return True
    tree = _hub_tree(repo_id)
    if not tree.is_dir():
        return False
    snapshots = tree / "snapshots"
    if not snapshots.is_dir():
        return False
    for child in snapshots.iterdir():
        if (child / "config.json").is_file():
            return True
    return False


def kimodo_text_encoder_mode() -> str:
    return (os.environ.get("TEXT_ENCODER_MODE") or "auto").strip().lower()


def kimodo_api_encoder_configured() -> bool:
    mode = kimodo_text_encoder_mode()
    if mode == "api":
        return True
    url = os.environ.get("TEXT_ENCODER_URL", "").strip()
    return mode == "auto" and bool(url)


def kimodo_preflight_errors() -> list[str]:
    """Fatal blockers for ``ogs_tool.py kimodo motion`` (inference env — no HF secrets)."""
    if kimodo_api_encoder_configured():
        return []
    if kimodo_text_encoder_mode() == "api":
        return []

    missing = [repo for repo, _url in KIMODO_TEXT_ENCODER_REPOS if not _local_snapshot_complete(repo)]
    if not missing:
        return []

    if missing:
        lines = [
            "Kimodo local text encoder (LLM2Vec) needs Hugging Face access to Meta Llama 3 weights.",
            f"Missing or incomplete local snapshots: {', '.join(missing)}.",
            "Accept the Meta Llama 3 license on Hugging Face for the account tied to your login token, "
            f"then re-run the installer: skills/ai-asset-pipeline/scripts/setup_local_gpu.py --install kimodo",
            "Alternatively run Kimodo's text encoder as an API service and set TEXT_ENCODER_MODE=api "
            "(see skills/characters-and-animation/references/unirig-and-kimodo.md).",
        ]
        accept = next(url for repo, url in KIMODO_TEXT_ENCODER_REPOS if repo == META_LLAMA_REPO)
        lines.insert(2, f"Meta Llama gate (human action required): {accept}")
        return lines
    return []