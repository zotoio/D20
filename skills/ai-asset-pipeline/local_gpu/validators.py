"""Lightweight artifact validation (deterministic, no LLM)."""

from __future__ import annotations

import json
import struct
import wave
from pathlib import Path
from typing import Any


def glb_triangle_count(glb_path: Path) -> int | None:
    data = glb_path.read_bytes()
    if len(data) < 12 or data[:4] != b"glTF":
        return None
    off = 12
    json_len = struct.unpack_from("<I", data, off)[0]
    off += 8
    chunk = data[off : off + json_len]
    try:
        doc = json.loads(chunk.decode("utf-8"))
    except json.JSONDecodeError:
        return None
    total = 0
    for mesh in doc.get("meshes") or []:
        for prim in mesh.get("primitives") or []:
            attrs = prim.get("attributes") or {}
            if "POSITION" not in attrs:
                continue
            acc_idx = attrs["POSITION"]
            accessor = (doc.get("accessors") or [])[acc_idx]
            total += int(accessor.get("count", 0)) // 3
    return total


def validate_glb_budget(glb_path: Path, max_tris: int) -> list[str]:
    issues: list[str] = []
    tris = glb_triangle_count(glb_path)
    if tris is None:
        issues.append("unreadable_glb")
        return issues
    if tris > max_tris:
        issues.append(f"tri_budget_exceeded:{tris}>{max_tris}")
    return issues


def validate_wav_loudness(wav_path: Path, target_lufs: float) -> list[str]:
    issues: list[str] = []
    try:
        with wave.open(str(wav_path), "rb") as wf:
            frames = wf.readframes(wf.getnframes())
            if not frames:
                issues.append("empty_audio")
                return issues
            peak = max(abs(b) for b in frames[:: wf.getsampwidth() * 10] or b"\x00")
            if peak < 500:
                issues.append("audio_too_quiet")
    except wave.Error:
        issues.append("invalid_wav")
    return issues


def merge_issues(*groups: list[str]) -> list[str]:
    out: list[str] = []
    for g in groups:
        out.extend(g)
    return out


def validation_report(**sections: Any) -> dict[str, Any]:
    return {"validation": sections}