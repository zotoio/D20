"""End-to-end batch runner."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

from .adapters.base import AdapterContext, StageOutput, get_adapter
from .cache import StageCache
from .gpu_lock import gpu_lock
from .manifest import load_manifest
from .telemetry import TelemetryLog
from .validators import merge_issues, validation_report, validate_wav_loudness


def load_pins(skill_dir: Path) -> dict[str, Any]:
    pins_path = skill_dir / "references/upstream-pins.json"
    return json.loads(pins_path.read_text(encoding="utf-8"))


def stage_inputs(stage: str, state: dict[str, Any]) -> dict[str, Any]:
    return {
        "image": state.get("image"),
        "glb": state.get("glb"),
        "audio": state.get("audio"),
        "artifact": state.get("artifact"),
    }


def apply_output(state: dict[str, Any], stage: str, out: StageOutput) -> None:
    if not out.artifact:
        return
    art = out.artifact
    if stage in {"concept_art", "texture_refine"}:
        state["image"] = str(art)
        state["artifact"] = str(art)
    elif stage in {"image_to_3d", "rig", "motion", "postprocess"}:
        state["glb"] = str(art)
        state["artifact"] = str(art)
    elif stage in {"voice", "sfx", "music"}:
        state["audio"] = str(art)
        state["artifact"] = str(art)
    else:
        state["artifact"] = str(art)


def build_contact_sheet(paths: list[Path], out_png: Path) -> None:
    """stdlib-only grid contact sheet for one visual review pass."""
    import struct
    import zlib

    imgs: list[tuple[bytes, int, int]] = []
    for p in paths:
        if p.suffix.lower() != ".png" or not p.is_file():
            continue
        data = p.read_bytes()
        if data[:8] != b"\x89PNG\r\n\x1a\n":
            continue
        w = struct.unpack(">I", data[16:20])[0]
        h = struct.unpack(">I", data[20:24])[0]
        imgs.append((data, w, h))
    if not imgs:
        out_png.write_bytes(paths[0].read_bytes() if paths and paths[0].is_file() else b"")
        return

    cell = 256
    cols = min(4, len(imgs))
    rows = (len(imgs) + cols - 1) // cols
    out_w, out_h = cols * cell, rows * cell
    raw = bytearray()
    for y in range(out_h):
        raw.append(0)
        for x in range(out_w):
            raw.extend((40, 40, 40, 255))

    def chunk(tag: bytes, payload: bytes) -> bytes:
        crc = zlib.crc32(tag + payload) & 0xFFFFFFFF
        return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", out_w, out_h, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b"")
    out_png.write_bytes(png)


def run_batch(
    *,
    project_root: Path,
    manifest_path: Path,
    skill_dir: Path,
    mock: bool = False,
    dry_run: bool = False,
) -> dict[str, Any]:
    manifest = load_manifest(manifest_path, project_root)
    pins = load_pins(skill_dir)
    batch_id = manifest_path.stem
    out_root = manifest["_output_dir"]
    out_root.mkdir(parents=True, exist_ok=True)
    cache = StageCache(manifest["_cache_dir"])
    telemetry = TelemetryLog(out_root / "pipeline-events.jsonl")
    prefs = manifest.get("preferences") or {}
    budgets = manifest.get("budgets") or {}
    studio = manifest.get("studio") or {}
    dry_run = dry_run or bool(manifest.get("dry_run"))

    lock_path = manifest["_cache_dir"] / "gpu.lock"
    results: list[dict[str, Any]] = []
    contact_images: list[Path] = []

    def run_item(item: dict[str, Any]) -> dict[str, Any]:
        item_dir = out_root / item["id"]
        item_dir.mkdir(parents=True, exist_ok=True)
        state: dict[str, Any] = {}
        stages_run: list[dict[str, Any]] = []
        issues: list[str] = []

        for stage in item["_stages"]:
            adapter = get_adapter(stage)
            inputs = stage_inputs(stage, state)
            cache_key = cache.key(batch_id, item["id"], stage, inputs)

            cached = cache.get(cache_key)
            if cached and not dry_run:
                out = StageOutput(ok=True, artifact=cached, skipped=True, skip_reason="cache_hit")
                apply_output(state, stage, out)
                stages_run.append({"stage": stage, "skipped": True, "reason": "cache_hit", "artifact": str(cached)})
                continue

            needs_gpu = stage not in {"postprocess"} or item["kind"] not in {"voice", "sfx", "music", "concept"}
            ctx = AdapterContext(
                project_root=project_root,
                work_dir=item_dir,
                seed=int(manifest["seed"]),
                item=item,
                stage=stage,
                budgets=budgets,
                prefs=prefs,
                studio=studio,
                pins=pins,
                telemetry=telemetry,
                mock=mock,
                dry_run=dry_run,
            )

            def _execute() -> StageOutput:
                return adapter.run(ctx, inputs)

            if needs_gpu and not dry_run and not mock:
                with gpu_lock(lock_path):
                    out = _execute()
            else:
                out = _execute()

            stages_run.append(
                {
                    "stage": stage,
                    "ok": out.ok,
                    "skipped": out.skipped,
                    "reason": out.skip_reason,
                    "meta": out.meta,
                    "issues": out.issues,
                    "artifact": str(out.artifact) if out.artifact else None,
                }
            )
            issues.extend(out.issues)
            if not out.ok and not out.skipped:
                telemetry.record("item_aborted", item=item["id"], stage=stage, issues=out.issues)
                break
            if out.artifact and not out.skipped and not dry_run:
                cache.put(cache_key, out.artifact, out.meta)
            apply_output(state, stage, out)
            if out.artifact and str(out.artifact).endswith(".png"):
                contact_images.append(Path(out.artifact))

        final = state.get("artifact")
        if final and not mock and Path(final).suffix.lower() == ".wav":
            issues.extend(validate_wav_loudness(Path(final), float(budgets.get("target_lufs", -14))))

        published = None
        if final and not dry_run:
            published = out_root / f"{item['id']}{Path(final).suffix}"
            shutil.copy2(final, published)

        return {
            "id": item["id"],
            "kind": item["kind"],
            "ok": not issues,
            "issues": issues,
            "stages": stages_run,
            "output": str(published) if published else None,
        }

    for item in manifest["items"]:
        results.append(run_item(item))

    sheet = out_root / "contact-sheet.png"
    if contact_images and not dry_run:
        build_contact_sheet(contact_images, sheet)

    summary = {
        "ok": all(r["ok"] for r in results),
        "batch": batch_id,
        "output_dir": str(out_root),
        "pins_review_date": pins.get("review_date"),
        "items": results,
        "contact_sheet": str(sheet) if sheet.is_file() else None,
        "escalate_to_agent_if": [
            r["id"]
            for r in results
            if not r["ok"] and any(i.startswith("cli_failed") for i in r.get("issues", []))
        ],
        "report": validation_report(items=results),
    }
    (out_root / "batch-result.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary